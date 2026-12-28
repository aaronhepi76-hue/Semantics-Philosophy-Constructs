"""Optional check against Before the next question. Only reads archived data.

The new schedules in pause.py use no archive at all. This additional comparison
runs each printed ordinary history through the previously published reconstruction.
The receiver sees a job at its opening and only what its own contacts reach.
"""
import gzip
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pause import busy_stream, exchanges, main_stream, panel, run, written
from reconstruct import Comparison, ContactBank, PLACES
from timing import Deferred
from closure import AtRelease
from current import groups

DIGEST = 'e46c4691ab667c49b9751fcfe388ce5de7c04847fe6356e3b48893af1fc1de38'
PARTS = {
    'episode': 'steps', 'different': 'record', 'twins': 'h',
    'choices': 'earlier scene idle next', 'ask': 'history scene idle next',
    'matched': 'history gap job', 'disagreement': 'initial trial gap job',
    'aftereffect': 'prior trial free job', 'first': 'earlier trial',
}
FILES = {'disagreement': 'same-disagreement', 'aftereffect': 'afterpulse'}


def logs(archive, name):
    entry = 'Before-the-next-question/records/' + FILES.get(name, name) + '.jsonl.gz'
    with archive.open(entry) as raw, gzip.GzipFile(fileobj=raw) as records:
        for line in records:
            yield json.loads(line)


def sessions(archive):
    for index in ('replay', 'more-checks'):
        grouped = defaultdict(list)
        for n, info in enumerate(logs(archive, index)):
            assert n == info['index']
            grouped[info['set']].append(info)
        for tag, items in grouped.items():
            for info, row in zip(items, logs(archive, tag), strict=True):
                log = [s for key in PARTS.get(tag, 'record').split() for s in row[key]]
                tape = [(s['job'], s['incoming']) for s in log]
                as_bytes = json.dumps(tape, separators=(',', ':'), sort_keys=True).encode()
                assert hashlib.sha256(as_bytes).hexdigest() == info['tape']
                yield info, log, tape


class Openings(Comparison):
    # One series allows a zero at the reserved opening place. The older
    # reconstruction used only a one. Let this place also be a possible donor.
    def prepare(self, job):
        if job is not None:
            assert self.target is None and len(self.rows) < 16
            self.target, starter = job
            self.current = {9: starter}
            self.tried = set()
        return super().prepare(None)

    def grounds(self, goal):
        votes, donors = super().grounds(goal)
        known = [r for r in self.rows if goal in r]
        if known and all(r[goal] == r[9] for r in known):
            votes.append([1, 9, -1, -1, self.current[9]])
        return votes, donors


def play(view, route, tape, *, kind=ContactBank):
    worker = Openings((0, 1, 2, 3, 4))
    worker.rows = [{j: (m >> i) & 1 for j, m in enumerate(view)} for i in range(8)]
    bank = kind(12, 3, 6, 'request' if route == 'request' else 'sample')
    prior = [(0, 0) for _ in PLACES]
    for t, (job, display) in enumerate(tape):
        order = worker.prepare(job)
        event, _ = bank.prepare(t, order)
        current = {j: int(display[j]) for j in event['strokes'] if display[j] != '.'}
        _, reply = bank.receive(t, event, current)
        if route == 'active':
            bank.pending = tuple(item for links in bank.paths.values() for item in links)
        elif route in ('tag', 'shelf'):
            for j in PLACES:
                a, b = prior[j]
                value = 2 * current[j] - 1 if j in current else 0
                prior[j] = (b, value)
                if value and a + b + value == 0:
                    if route == 'shelf':
                        del bank.retained[j]
                    else:
                        bank.retained[j] = (t, current[j], ())
                        if j == event['request']:
                            bank.pending = ()
        else:
            assert route in ('sample', 'request', 'uncoupled')
        worker.register(order, reply)
        store = written(bank.retained[j][1] if j in bank.retained else None for j in PLACES)
        life = [6 - (t - bank.retained[j][0]) if j in bank.retained else 0 for j in PLACES]
        yield event, store, life, bank.weights, getattr(bank, "waiting", None)
    assert worker.target is None


def full_sessions(archive):
    result = Counter()
    settings = Counter()
    slow_results = defaultdict(Counter)
    first = {}
    releases = Counter()
    for info, log, tape in sessions(archive):
        route, tag = info['mode'], info['set']
        settings[tag + '/' + route] += 1
        result['histories'] += 1
        totals = Counter()
        run1 = play(info['view'], route, tape)
        free = play(info['view'], route, tape, kind=AtRelease) if route == 'sample' else None
        private_changes = set()
        for t, (step, (event, store, life, weights, _)) in enumerate(zip(log, run1, strict=True)):
            if free is not None:
                later, pocket, ages, applied, waiting = next(free)
                assert life == ages and store == pocket and weights == applied + waiting
                assert all(later[k] == v for k, v in event.items() if k not in ('force', 'proposals'))
                if event['request'] is None:
                    assert not waiting and event == later
                if waiting:
                    private_changes.add('unentered_gains')
                for field in ('force', 'proposals'):
                    if event[field] != later[field]:
                        private_changes.add(field)
                releases['steps'] += 1
            for key, value in event.items():
                assert step['event'][key] == value, (tag, route, t, key, info['index'])
            assert event == step['event'] and life == step['life'] and store == step['store']
            if 'links' in step:
                assert step['links'] == sorted([*k, v] for k, v in weights.items() if v)
                result['nonzero_link_vectors_checked'] += 1
            totals['steps'] += 1
            totals['queries'] += int(event['request'] is not None)
            totals['jobs'] += int(step['job'] is not None)
            totals['stamps'] += len(event['sampled'])
            totals['not_sent'] += len(panel(step['incoming'])) - len(event['sampled'])
        assert all(totals[k] == info[k] for k in ('jobs', 'steps', 'queries', 'stamps', 'not_sent'))
        result.update(totals)
        if route != 'sample':
            continue
        assert next(free, None) is None
        releases['histories'] += 1
        releases.update(sorted(private_changes))
        releases['ordinary_difference'] += 0
        counts = slow_results[tag]
        counts['histories'] += 1
        counts['steps'] += len(tape)
        changed = set()
        for t, (s, (event, store, life, _, _)) in enumerate(
                zip(log, play(info['view'], route, tape, kind=Deferred), strict=True)):
            before = s['event']
            for fields, label in [(('force',), 'force'), (('proposals',), 'proposals'),
                                  (('strokes',), 'positions'), (('sampled',), 'captures'),
                                  (('request',), 'requests'), (('heard',), 'replies'),
                                  (('move', 'rails', 'edge'), 'comparisons')]:
                if any(event[f] != before[f] for f in fields):
                    changed.add(label)
                    first.setdefault(tag + '/' + label, [info['index'], t])
            if life != s['life'] or store != s['store']:
                changed.add('stored')
        if changed - {'force', 'proposals'}:
            changed.add('ordinary_difference')
        counts.update(sorted(changed))
    total = sum(slow_results.values(), Counter())
    return dict(reproduction=result, by_design=settings, deferred_differences_by_history=total,
                by_series=slow_results, first_example_index_and_step=first,
                on_release_differences_by_history=releases)


def independent(archive):
    totals = Counter()
    for name in ('carried', 'next-book'):
        for row in logs(archive, name):
            if name == 'carried':
                tape = main_stream(row['dup'], row['pulse'], row['cover'], row['delay'])
                actual = run(5, tape, detail=True)
            else:
                tape = busy_stream(row['dup'], row['x'], row['delay'], [row['new']]*4, row['now'])
                actual = run(6, tape, detail=True)
            for a, b in zip(row['record'], actual, strict=True):
                assert all(a[k] == b[k] for k in a)
                totals[name + '_steps'] += 1
            totals[name] += 1
    for a, b in zip(logs(archive, 'one-path'), exchanges(), strict=True):
        assert a == b
        totals['exchanges'] += 1
    endings = {}
    for archived, actual in zip(logs(archive, 'unseen'), groups(), strict=True):
        key = actual['dup'], actual['captured'], actual['wait']
        assert key == (archived['dup'], archived['x'], archived['wait'])
        assert actual['gap'] == written(archived['exposed'])
        assert actual['equal_steps'] == archived['same_steps']
        assert (actual['heard'], actual['answer']) == (archived['heard'], archived['answer'])
        assert endings.setdefault(key, archived['end']) == archived['end']
        totals['unseen'] += 1
    assert totals['unseen'] == 972 and len(endings) == 12
    assert totals['carried'] == totals['next-book'] == 162 and totals['exchanges'] == 256
    return totals


def check(filename):
    if hashlib.sha256(Path(filename).read_bytes()).hexdigest() != DIGEST:
        sys.exit('Expected the original archive. No files opened inside it.')
    with ZipFile(filename) as archive:
        out = dict(source_sha256=DIGEST, separate_schedules=independent(archive),
                   logged_inputs=full_sessions(archive))
    return out


if __name__ == '__main__':
    if len(sys.argv) != 2 or not __debug__:
        sys.exit('python3 -ISB crosscheck.py path/to/Before-the-next-question.zip')
    print(json.dumps(check(sys.argv[1]), indent=2, sort_keys=True))

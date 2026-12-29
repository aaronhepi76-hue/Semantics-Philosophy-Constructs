"""Look for failed predictions at the actual relay and under different guards."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import sys
import json

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
from compare import measurement, settle, LEVELS
from relay import Relay, read, late

NAMES = 'LRABCD'
BASE_LINKS = ('LA', 'BR', 'RD', 'CL', 'AB', 'CD')
ROWS = (('upper', ()), ('lower', (4, 5)), ('neither', (4,)), ('both', (5,)))
RESULTS = {'upper': (0, 1, 'above'), 'lower': (1, 3, 'below'),
           'neither': (None, None, 'waiting'), 'both': (None, None, 'inhibited')}


def gates(links):
    return tuple(('gate', *[NAMES.index(c) for c in edge]) for edge in links)


def changed(indices):
    return tuple(e[::-1] if i in indices else e for i, e in enumerate(BASE_LINKS))


def feed(events, per_event=False):
    r = Relay()
    for event in events:
        r.receive(event)
        if per_event:
            settle(r)
    settle(r)
    return r


def observe(events):
    r = Relay()
    log = []
    for event in events:
        r.receive(event)
        entry = dict(input=event, transfers=[])
        while (hop := next(r.ready(), None)) is not None:
            sent, stored = r.transfer(hop)
            entry['transfers'].append(dict(move=hop, sent=sent, stored=stored))
        log.append(entry)
    return dict(deliveries=log, sample_2=measurement(r), later_3=measurement(r, 3))


def real_orders(n, layout):
    possible = defaultdict(set)
    for rises in permutations(range(n)):
        pos = {v: t for t, v in enumerate(rises)}
        bits = sum(1 << i for i, (a, b) in enumerate(layout) if pos[a] > pos[b])
        possible[bits].add(int(pos[0] > pos[1]))
    return possible


def all_small(n):
    # All partial layouts, no inferred path routine in the outside oracle.
    full = list(combinations(range(n), 2))
    complete = real_orders(n, full)
    counts = Counter()
    ignored = None
    for mask in range(1 << len(full)):
        possible = defaultdict(set)
        for order, source in complete.items():
            possible[order & mask].update(source)
        bits = mask
        while True:
            events = tuple(('gate', *((b, a) if bits >> i & 1 else (a, b)))
                           for i, (a, b) in enumerate(full) if mask >> i & 1)
            relay = feed(LEVELS + events)
            answer = relay.sample(2)
            assert answer == late(relay.gates, relay.source, 2)
            if bits in possible:
                origins = possible[bits]
                expected = {(0,): RESULTS['upper'], (1,): RESULTS['lower'],
                            (0, 1): RESULTS['neither']}[tuple(sorted(origins))]
                assert answer == expected, (n, events, expected, answer)
                counts['legal'] += 1
                counts[answer[2]] += 1
            else:
                counts['impossible'] += 1
                counts['injected_' + answer[2]] += 1
                if answer[0] is not None and ignored is None:
                    ignored = dict(gates=events, answer=answer)
            if bits == 0:
                break
            bits = (bits - 1) & mask
    assert counts['legal'] + counts['impossible'] == 3 ** len(full)
    return dict(places=n, counts=counts, example_unnoticed_conflict=ignored)


def inspect_six():
    possible = real_orders(6, [ev[1:] for ev in gates(BASE_LINKS)])
    classes = Counter()
    rival_misses = Counter()
    legal_words = []
    for i in range(64):
        flipped = tuple(j for j in range(6) if i >> j & 1)
        wires = changed(flipped)
        events = LEVELS + gates(wires)
        r = feed(events)
        answer = r.sample(2)
        assert answer == late(r.gates, r.source, 2)
        shortcut = read(1 if 'AB' in wires else None, 3 if 'DC' in wires else None, 2)
        if i in possible:
            legal_words.append((i, answer[0]))
            s = possible[i]
            assert (len(s) == 2 and answer[2] == 'waiting') or s == {answer[0]}
            if shortcut != answer:
                rival_misses[answer[2]] += 1
            classes[answer[2]] += 1
        else:
            assert answer[2] == 'inhibited'
            classes['injected'] += 1
    remote = Counter()
    for (a, u), (b, v) in combinations(legal_words, 2):
        if {u, v} == {0, 1} and (a ^ b) & 15 == 0:
            remote[(a ^ b).bit_count()] += 1
    assert remote and min(remote) == 2
    return dict(all_64=classes, shortcut_misses_on_legal=rival_misses,
                forced_opposite_pairs_fixed_outer={str(k): v for k, v in remote.items()})


def short_controls():
    cases = {}
    for label, flips, expected in [('break_upper', (1,), 'neither'),
                                    ('break_lower_of_cycle', (5, 3), 'upper'),
                                    ('break_upper_of_cycle', (5, 1), 'lower')]:
        w = changed(flips)
        shortcut = read(1 if 'AB' in w else None, 3 if 'DC' in w else None, 2)
        answer = feed(LEVELS + gates(w)).sample(2)
        assert answer == RESULTS[expected] != shortcut
        cases[label] = dict(wires=w, shortcut=shortcut, actual=answer)
    return cases


def all_deliveries():
    trials = {}
    for label, flips in ROWS:
        wires = changed(flips)
        events = LEVELS + gates(wires)
        directions = Counter()
        for word in permutations(events):
            r = feed(word, per_event=True)
            answer = r.sample(2)
            assert answer == RESULTS[label]
            directions[answer[2]] += 1
        readings = []
        for left, right in product((1, 3), repeat=2):
            r = feed((('level', 0, left), ('level', 1, right)) + gates(wires))
            m = measurement(r)
            assert m['line'] == RESULTS[label][0]
            if m['line'] is not None:
                v = (left, right)[m['line']]
                assert m['amount'] == v and m['report'] == ('above' if v == 1 else 'below')
            readings.append(dict(levels=[left, right], actual=m))
        trials[label] = dict(wires=wires, outcomes_over_reorders=directions,
                             with_other_levels=readings, ordinary_or_injected=observe(events))
    return trials


def injected_in_order():
    out = {}
    for first in (0, 1):
        events = LEVELS + gates(changed((5,)))
        r = Relay()
        for ev in events:
            r.receive(ev)
        log = [r.sample(2)]
        for origin in (first, 1 - first):
            while (move := next((m for m in r.ready() if m[0] == origin), None)) is not None:
                r.transfer(move)
            log.append(r.sample(2))
        assert [v[0] for v in log] == [None, first, None]
        assert log[0][2] == 'waiting' and log[-1][2] == 'inhibited'
        out[str(first)] = log
    return out


def same_inputs():
    # Feed only the exterior record, never the examiner's switch order.
    records = json.loads((BASE / 'outside.json').read_text())['matched_histories']
    table = {'L1': LEVELS[0], 'R3': LEVELS[1], 'LM': ('gate', 0, 2), 'MR': ('gate', 2, 1)}
    result = {}
    states = set()
    for name, item in records.items():
        *steps, test = item['delivered'].split()
        assert test == 'T2'
        r = feed(tuple(table[x] for x in steps), per_event=True)
        states.add(r.state())
        assert r.sample(2) == RESULTS['upper']
        result[name] = dict(delivered=item['delivered'], actual_rises=item['end_rises'],
                            actual_use=measurement(r))
    assert len(states) == 1 and len(records) == 4
    return result


def main():
    print(json.dumps(dict(terminal_numbers=NAMES, answer='origin line, amount, registration',
           all_small=[all_small(n) for n in range(2, 6)],
           six=inspect_six(), outer_changes=short_controls(), schedules=all_deliveries(),
           conflict_first_line=injected_in_order(), outside=same_inputs()),
           sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

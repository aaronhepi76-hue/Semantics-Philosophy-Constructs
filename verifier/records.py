"""Fixed, explicit translations from study records to the finite checker."""
import csv
import gzip
from hashlib import sha256
from io import StringIO
from itertools import product
from pathlib import Path

from kernel import need, key, parse
from read_batches import batches

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MOVES = 'experiments/private-inlets/evidence/movement.json'
INSTALL = 'verifier/evidence/installation.json'
ACTS = 'experiments/incomplete-inlets/evidence/acts.json'
JOBS = 'experiments/second-question/evidence/timed_comparison.json'
HEARD = 'experiments/enquiry-history/evidence/settling.json'
PULSES = 'experiments/occasions/evidence/messages.csv'
OLD = 'experiments/one-path/evidence/'
MOTION = 'experiments/what-changed/evidence/records/motion.jsonl.gz'
INPUTS = {MOVES, INSTALL, ACTS, JOBS, HEARD, PULSES, MOTION, OLD+'paths.csv',
          OLD+'before.json', OLD+'starts.csv', 'experiments/one-machine/evidence/host.py',
          'experiments/private-inlets/evidence/wider.py'}


class Sources:
    """Read once per invocation. Paths for the bundled suite are fixed here."""

    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.pins = parse((self.root/'verifier/sources.json').read_text(encoding='utf8'))
        need(type(self.pins) is dict and set(self.pins) == INPUTS, 'wrong list of study inputs')
        self.loaded = {}

    def raw(self, path):
        need(path in INPUTS, 'unlisted input')
        if path not in self.loaded:
            raw = (self.root/path).read_bytes()
            need(sha256(raw).hexdigest() == self.pins[path], 'changed study input ' + path)
            self.loaded[path] = raw
        return self.loaded[path]

    def obj(self, path):
        return parse(self.raw(path).decode('utf8'))

    def table(self, path):
        source = csv.reader(StringIO(self.raw(path).decode('utf8'), newline=''), strict=True)
        header = next(source, None)
        need(header and all(header) and len(set(header)) == len(header), 'invalid header '+path)
        return [dict(zip(header, values, strict=True)) for values in source]


def dataset(recipient, cut, scope, rows):
    return dict(recipient=recipient, cut=cut, scope=scope, rows=rows)


def row(i, src, view, **targets):
    # Default is an exact answer. A target with alternatives is supplied separately.
    return dict(id=str(i), source=src, view=view, answers={k: [v] for k, v in targets.items()})


def ordinary_or_hold(v):
    return 'held' if v is None else v


def installation(s, part):
    for name in ('one-machine/evidence/host.py', 'private-inlets/evidence/wider.py'):
        s.raw('experiments/'+name)
    new, old = s.obj(INSTALL), s.obj(MOVES)
    need(set(new) == {'first', 'second'}, 'need both captured installations')
    rows = []
    for name in ('first', 'second'):
        captured = new[name]
        events = [e for e in captured['events'] if e['part'] == part]
        arrivals = [e['incoming'] for e in events if e['incoming'] is not None]
        final = captured['views'][part]
        need(final[2] == [], 'unexpected pending arrival before release')
        steps = [[e['before'], e['symbol'], e['incoming'] if e['incoming'] is not None else 'none',
                  e['after']] for e in events]
        observed = dict(initial=captured['initial'][part], local_steps=steps, state=final)
        # In these installations no inspected part emits. Wiring is not a local reading.
        need(all(e['to'] is None and e['send'] is None for e in events), 'delivery metadata is private')
        r = row(name, f'{INSTALL}#{name} + {MOVES}#{name}.rail_receives', observed,
                entry=old[name]['rail_receives'][3])
        r['arrivals'] = arrivals
        rows.append(r)
    return dataset(part, 'after installation, before either release is offered',
                   'Two observed constructions from the ordinary packets. Local steps exclude other parts.',
                   rows)


def releases(s):
    old = s.obj(MOVES)
    rows = []
    for name in ('first', 'second'):
        events = [e for leg in ('first', 'last') for e in old[name]['use'][leg]['route']
                  if e['part'] == 'motor']
        arrivals = [e['incoming'] for e in events if e['incoming'] is not None]
        r = row(name, f'{MOVES}#{name}.use', dict(commands=arrivals),
                entry=old[name]['rail_receives'][3])
        r['arrivals'] = arrivals
        rows.append(r)
    return dataset('motor', 'the two releases only, through the return',
                   'The two ordinary cases. Issued destinations become inputs after release.',
                   rows)


def release_read(leg):
    """Which inlet actually took the next instruction after release?"""
    opened, took = leg['route'][:2]
    phase = leg['phase']
    need(opened['part'] == 'reference' and opened['incoming'] == ['release', phase],
         'missing release record')
    if took['part'] == 'motor' and took['incoming'] == ['hold', phase]:
        return 'held'
    need(took['part'].startswith('slot ') and took['incoming'] == ['read', phase],
         'missing slot or hold')
    return int(took['part'].removeprefix('slot '))


def transfers(s):
    rows = []
    for name, case in s.obj(MOVES).items():
        if name == 'prefixes':
            continue  # An earlier cut with no transfer.
        data = case['rail_receives']
        safe = [*data[:3], ordinary_or_hold(data[3])]
        view = dict(packet=safe, entry=safe[-1])
        # Derive use apart from delivery. A split between legs admits no single entry.
        used = [release_read(case['use'][p]) for p in ('first', 'last')]
        r = row(name, f'{MOVES}#{name}', view, physical=case['examiner']['physical_partner'],
                calculated=case['result'], offered=case['supplied_to_selection'],
                sent=ordinary_or_hold(case['sent'][3]), changed=(case['sent'][3] != data[3]),
                used=used[0] if used[0] == used[1] else ['different across legs', *used])
        rows.append(r)
    need(len(rows) == 23, 'expected all completed transfers')
    return dataset('the rail assembly', 'the received packet at setup',
                   'All 23 transfers, including 22 seven-position cases, the five-position less_context hold '
                   'and deliberate changes. '
                   'Later writes are outside this view.', rows)


def definite(s):
    d = transfers(s)
    d['rows'] = [r for r in d['rows'] if r['view']['entry'] != 'held']
    d['scope'] = ('The accepted references, including imposed changes. The actual partner is taken '
                  'from the source side. This conditional comparison does not estimate error rates.')
    return d


def four(s):
    rows = []
    study = s.obj(MOVES)
    for label in ('second', 'two_returns', 'selection', 'sealed'):
        case = study[label]
        calc, = case['result']
        sent, used = case['sent'][3], case['rail_receives'][3]
        view = dict(digit=case['arithmetic'][3]['external'], calculation=calc, sent=sent)
        rows.append(row(label, f'{MOVES}#{label}', view, history=label, mismatch=sent != used,
                        wrong=case['examiner']['physical_partner'] != used))
    return dataset('a proposed reader of three earlier values', 'after transmission to the rail',
                   'Exactly four histories ending in the same reference. The new reader is hypothetical.',
                   rows)


def local(s, role):
    cases = s.obj(ACTS)['interventions']['cases']
    rows = []
    for name in ('unchanged', 'exchange', 'reroute'):
        path = cases[name]['outward']['route']
        out, = [e['send'] for e in path if e['part'] == 'offset' and e['send']]
        taken, = [e['incoming'] for e in path if e['part'] == 'motor' and e['incoming']]
        need(out[0] == taken[0] == 'seek', 'unexpected outward instruction')
        raw = dict(issued=out, consumed=taken)
        visible = {'sender': ['issued'], 'receiver': ['consumed'], 'both': list(raw)}[role]
        r = row(name, f'{ACTS}#interventions.cases.{name}.outward.route',
                {k: raw[k] for k in visible}, mismatch=out != taken, sent=out, received=taken)
        if role == 'receiver':
            r['arrivals'] = [taken]
        rows.append(r)
    who = {'sender': 'offset output alone', 'receiver': 'motor input alone',
           'both': 'examiner comparing both ends'}[role]
    return dataset(who, 'the outward seek, before any return',
                   'Three two-slot cases. The examiner pairs the ends and defines a change by inequality. '
                   'A view of both ends settles this by construction. No queue or clock record.',
                   rows)


def ordered(s, question):
    label = {'settled': 'which pair differed', 'first': 'which pair was compared first'}[question]
    return dataset('the earlier Reader', 'at stopping, for ' + label,
                   'Actual PMY with P delayed, PMY fields, delay excluded from the reader table. '
                   'All thirteen batch orders. Arrival stops with the consumed prefix. '
                   'Answers are already checked against the prefix during extraction.',
                   batches(s.obj(HEARD), question))


def messages(s):
    cases = ('Continue', 'Block', 'Lost', 'Copy', 'Fresh', 'Erase', 'Substitute')
    allowed = set(product(cases, '01', '01', '01'))
    rows = []
    for i, r in enumerate(s.table(PULSES), 2):
        case = r['case']
        flags = r['F'], r['A'], r['B']
        need((case, *flags) in allowed, 'unexpected or duplicate message case')
        allowed.remove((case, *flags))
        sampled, delivered = r['read_at_8'], r['delivered_at_8']
        need(sampled in ('', '0', '1') and delivered in ('', '0', '1'), 'invalid signal')
        deliveries = list(map(int, r['all_deliveries'].split()))
        need(len(deliveries) == 2 + int(delivered != '') and
             all(v in (0, 1) for v in deliveries), 'unexpected arrivals')
        need(not delivered or deliveries[1] == int(delivered), 'inconsistent middle arrival')
        r = row(case+'-'+''.join(flags), f'{PULSES} line {i}', dict(deliveries=deliveries),
                middle_read=int(sampled) if sampled else 'no read',
                middle_arrival=int(delivered) if delivered else 'no arrival',
                read_happened=sampled != '')
        # The file reports the effective binary levels at the inlet. No clock is given to the view.
        r['arrivals'] = [['level', v] for v in deliveries]
        rows.append(r)
    need(not allowed, 'missing a second-reading case')
    return dataset('observer of the recorder input', 'after all twelve updates',
                   '56 compressed cases, recording delivered binary levels in order. '
                   'No sampling or timing label accompanies a level.', rows)


def jobs(s):
    rows = []
    for i, r in enumerate(s.obj(JOBS)['cases']):
        world = r['real_xyz']
        relation = [w[0] == w[1] for w in world[1:3]]
        need(len(relation) == 2 and relation[0] == relation[1], 'relation varied during the middle job')
        need(r['source_relation'] == ('equal' if relation[0] else 'opposite'), 'incorrect source label')
        need(len(r['input_messages']) == 9 and r['hear'] == r['input_messages'][4:6], 'unexpected input')
        item = row('job-'+str(i), f'{JOBS}#cases[{i}]', dict(opening=r['opening'],
                   inputs=r['input_messages']), simultaneous=relation[0],
                   forecast=r['last_answer'] if r['last_answer'] is not None else 'open')
        item['context'] = dict(middle_frames=world[1:3])
        rows.append(item)
    need(len(rows) == 32, 'missing a timing case')
    return dataset('reader of the worker inputs', 'through the last forecast',
                   '32 timed cases. The simultaneous relation concerns X and Y on both middle frames. '
                   'No record of actual sampling times or outside observations enters the view.', rows)


def intervals(s):
    prior = s.obj(OLD+'before.json')['three-CBCA']
    prefix = prior['later_stores'][1]
    need(prefix == [v['marks'][1] for v in prior['cycles']] and len(prefix) == 5,
         'prior strip is incomplete')
    ages = {}
    for idx, r in enumerate(s.table(OLD+'starts.csv')):
        need(idx == int(r['episode']), 'start labels out of order')
        # Deduce ages from arrival and both immediate registrations, before the pulse returns.
        start = [t for t, v in enumerate(r['immediate']) if v in '01']
        pulse = [t for t, v in enumerate(r['received']) if v == '1']
        need(len(start) == len(pulse) == 2 and start[-1] < pulse[0], 'timing outside the plan')
        ages[idx] = tuple(pulse[0] - t for t in start)
    need(len(ages) == 18, 'wrong number of opening cases')
    expected = set(product(ages, repeat=2))
    rows = []
    for line, r in enumerate(s.table(OLD+'paths.csv'), 2):
        t, u = int(r['T']), int(r['U'])
        need((t, u) in expected, 'unknown or duplicate path')
        expected.remove((t, u))
        need(ages[t] == (int(r['age_E']), int(r['age_L'])), 'wrong ages in path')
        if u != 1 or not all(5 <= a <= 7 for a in ages[t]):
            continue
        stamp = r['ages_left']
        need(len(stamp) == 9 and set(stamp) <= {'.', '*'}, 'no reported interval frame')
        # This is an investigator's demand. It was never asked of the original strip.
        z = row(f'T{t}', f'{OLD}paths.csv line {line}, starts.csv line {t+2} and before.json#three-CBCA',
                dict(strip=prefix+[stamp]))
        z['answers']['age'] = sorted(ages[t])
        rows.append(z)
    need(not expected, 'path file missing rows')
    return dataset('reader of the retained Intervals strip', 'after adding the T frame and before U',
                   'three-CBCA, both ages in 5 through 7, U fixed at 1 outside the view. '
                   'Either opening age is an acceptable answer to this proposed demand.', rows)


def lights(s, last=False):
    rows = []
    documents = gzip.decompress(s.raw(MOTION)).decode('utf8').splitlines()
    need(len(documents) == 6441, 'motion file coverage changed')
    encountered = set()
    for i, line in enumerate(documents, 1):
        if last and i != len(documents):
            continue
        record = parse(line)
        group = record['views']
        need(len(group) == 4 and key(group) not in encountered, 'missing or repeated display')
        encountered.add(key(group))
        reports = record['observations']
        need(reports and len({key(o) for o in reports}) == len(reports), 'missing or repeated report')
        common = [item[:2] for item in reports[0]]
        for j, items in enumerate(reports, 1):
            need(len(items) == 2 and [v[:2] for v in items] == common, 'changing final order')
            signs = [[site, count, sign] for site, count, sign, _ in items]
            visits = [[site, count, visit] for site, count, _, visit in items]
            view = dict(display=group, signs=signs, visits=visits, sites=common)
            rows.append(row(f'{i}.{j}', f'{MOTION} line {i} observations[{j-1}]', view))
    return dataset('examiner summarising possible reports', 'after the fourth display',
                   ('Line 6441 alone. ' if last else 'The complete 6441-input file. ') +
                   'Each row is one permitted joint report for two lights. The comparison preserves '
                   'the order and sites within each list. It ignores multiplicity of journeys.', rows)


def sorted_set(items):
    """Canonical order by value, retaining the order inside each item."""
    values = {key(x): x for x in items}
    return [values[v] for v in sorted(values)]


def joint_row(number, display, pairs):
    # Each side is a SET of complete ordered lists of site observations.
    # Remove pair order, duplicates and traversal count independently.
    signs = sorted_set(a for a,b in pairs)
    visits = sorted_set(b for a,b in pairs)
    joint = sorted_set(pairs)
    count = len(joint)
    free = count == len(signs)*len(visits)
    fields = dict(zip(('first','second','third','fourth'), display, strict=True))
    local = [sorted_set([*s[i], v[i][2]] for s,v in pairs) for i in range(2)]
    chosen = []
    if len(signs)>1 and len(visits)>1:
        i = next(i for i in range(2) if visits[0][i]!=visits[1][i])
        chosen = local[i]
    record = dict(signs=signs, visits=visits, count=count, free=free,
                  lower=local[0], upper=local[1], selected=chosen, **fields)
    return row(number, f'{MOTION} line {number}', record, joint=joint, harmless=free)


def relations(s):
    by_input = {}
    for x in lights(s)['rows']:
        v = x['view']
        line = int(x['id'].split('.')[0])
        display, pairs = by_input.setdefault(line, (v['display'], []))
        pairs.append([v['signs'],v['visits']])
    rows = [joint_row(i,display,pairs) for i,(display,pairs) in by_input.items()]
    return dataset('hypothetical reader of selected fields of the final report',
                   'after four displays, before any further observation',
                   'One row per complete input in the 6441-input archive. The sides are sets. '
                   'Neither assignment order nor multiplicity survives. Any extra fields named '
                   'in a claim are additional grants to that reader.', rows)


READERS = {
    'motor': lambda s: installation(s, 'motor'),
    'register': lambda s: installation(s, 'reference'),
    'releases': releases, 'transfers': transfers, 'definite': definite, 'four': four,
    'sender': lambda s: local(s, 'sender'),
    'receiver': lambda s: local(s, 'receiver'),
    'ends': lambda s: local(s, 'both'),
    'differing': lambda s: ordered(s, 'settled'),
    'initial': lambda s: ordered(s, 'first'),
    'messages': messages, 'jobs': jobs, 'intervals': intervals,
    'lights': lights, 'last': lambda s: lights(s, True), 'relations': relations,
}

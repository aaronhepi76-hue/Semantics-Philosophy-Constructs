"""Check joint possibilities, report collisions and bounds on messages."""
from collections import defaultdict, Counter
import gzip
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit('python3 -ISB relations.py BASE')

base = Path(sys.argv[1]) / "experiments"
bits = (0, 1)


def read(study, name):
    path = base / study / 'evidence' / name
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt', encoding='utf8') as stream:
        return [json.loads(line) for line in stream] if '.jsonl' in name else json.load(stream)


def relation(mask):
    return [(x, y) for x, y in product(bits, repeat=2) if (mask >> (2*x+y)) & 1]


def status(values):
    return {frozenset(): '!', frozenset({True}): '1',
            frozenset({False}): '0', frozenset(bits): '?'}[frozenset(values)]


def responses(mask, mode):
    # keep exactly the possible (x,y) for a common input. In U and U+
    # enumerate the actual source, forget it except under a named notice.
    arrival = defaultdict(set)
    for x, y in relation(mask):
        if mode in ['A', 'B']:
            arrival['none'].add((x,y))
        if mode in ['B', 'C', 'D']:
            arrival[x].add((x,y))
        if mode in ['U', 'U+']:
            for source, value in (('old', x), ('new', 0)):
                arrival['unassigned', value].add((x,y))
                if mode == 'U+' and source == 'old':
                    arrival['old', value].add((x,y))
    if mode == 'D':
        for x in bits:
            arrival.setdefault(x, set())
    tests = list(product(bits, repeat=2))
    return {a: ''.join(status(f[x] == g[y] for x,y in pairs)
                        for f,g in product(tests, repeat=2))
            for a, pairs in arrival.items()}


def bounds(family, mode):
    tables = {m: responses(m, mode) for m in family}
    # Every incompatible pair needs a separate label. Exhibit a mutually
    # incompatible subset, then combine all remaining vertices consistently.
    conflict = {m: set() for m in family}
    for m,n in combinations(family, 2):
        if any(tables[m][i] != tables[n][i] for i in tables[m].keys() & tables[n].keys()):
            conflict[m].add(n)
            conflict[n].add(m)
    # Search for a lower-bound witness. In this problem the witness
    # extends to a matching upper bound via explicit assignment.
    clique = next(group for size in range(len(family), 0, -1)
                  for group in combinations(family, size)
                  if all(n in conflict[m] for m,n in combinations(group, 2)))
    classes = [[m] for m in clique]
    for m in family:
        if m not in clique:
            next(row for row in classes if conflict[m].isdisjoint(row)).append(m)
    for row in classes:
        by_label = {}
        for m in row:
            for k,v in tables[m].items():
                assert by_label.setdefault(k,v) == v
    descriptions = {'A': 'No receipt', 'B': 'Optional named receipt',
                    'C': 'Required feasible receipt', 'D': 'Required receipt with impossibility',
                    'U': 'Unnamed receipt', 'U+': 'Optional source name'}
    print(f'  {descriptions[mode]} needs {len(classes)}. Different labels {clique}.',
          'Sharing', [row for row in classes if len(row)>1])
    return len(classes)


def series27():
    # Derive the five relations from both switch laws, all feasible
    # side readings. Build 15 relations independently as a control.
    switch = set()
    for shared in bits:
        groups = defaultdict(set)
        for x,y,u,v in product(bits, repeat=4):
            if not shared or u == v:
                groups[x*u,y*(1-v)].add(2*x+y)
        switch.update(sum(1 << k for k in pairs) for pairs in groups.values())
    families = (tuple(range(1,16)), tuple(sorted(switch)))
    for family in families:
        print('Connected, relation masks', family)
        for mode in ('A','B','C','D','U','U+'):
            bounds(family, mode)

    # Independent answer check for the archive. The four piece codes are
    # 00, 01, 10, 11. A setting is its four replies in this order.
    records = lambda name: read('connected','records/'+name)
    saved = records('27-saved.jsonl.gz')
    acts = records('27-acts.jsonl.gz')
    uses = records('27-uses.jsonl.gz')
    register = list(map(tuple, records('26-prior.json')['register']))
    assert register == list(product(bits, repeat=2))
    assert len(uses) == len(acts) == 3*len(saved) == 180
    assert len({(tuple(s['report']), s['mask']) for s in saved}) == 60
    tests = list(product(bits, repeat=4))
    for i, row in enumerate(acts):
        s = saved[row['index']]
        assert (row['index'],row['receipt']) == (i//3,(None,0,1)[i%3])
        a,b = s['report']
        assert s['saved']['exact'] == [[2*a+x,2*y+b] for x,y in relation(s['mask'])]
        for key, data in s['saved'].items():
            pairs = [(x,y) for x,y in data if row['receipt'] in (None, register[x][1])]
            assert len(row['acts'][key]) == len(pairs)
            assert all(len(t) == 16 for pair in row['acts'][key] for t in pair)
            assert uses[i][key] == ''.join(status(f[x] == g[y] for x,y in pairs)
                                          for f,g in product(tests, repeat=2))
    assert uses[18]['exact'] == uses[42]['exact']
    print('Series 27 all 4 reports, 15 masks, 3 receipts, 4 routes and 256 reply slots checked.')
    print('  report 00, masks 7/15, receipt 1, slots (5,3) exact and grouped',
          [(uses[i]['exact'][83], uses[i]['grouped'][83]) for i in (20,44)])
    print('  masks 13/15, named old 0, exact (5,3)', [uses[i]['exact'][83] for i in (37,43)])


series27()

def marks():
    original = read('regrouping', 'Records.jsonl')
    later = read('regrouping', 'Later.jsonl')
    groups = {}
    roots = set()
    for j, (old, new) in enumerate(zip(original, later, strict=True), 1):
        arrivals = tuple(map(tuple, old[0][1]))
        word = ''.join(k for k,t in arrivals)
        roots.add(arrivals)
        event = dict(new)
        message = event['late']
        assert message == old[-1][2]
        starts = [i for i in bits if word[3-3*i] == message]
        ends = sorted({int(word[i]==word[i+2]) for i in starts})
        expected = dict(groups=starts,returns=ends)
        assert event['triple'] == event['reference'] == expected
        if j in (135,277):
            print('Regrouping line', j, word, message, event['kept']['patterns_only'], expected)
        groups[arrivals,message] = len(starts),len(ends)
    print('  histories, timed inputs, timed and witness, status sizes',
          len(original), len(roots), len(groups), sorted(Counter(groups.values()).items()))


def figures():
    recorded = read('joint-reports','results.json')['binary_3']
    figures = list(product(bits, repeat=3))
    for size in range(5):
        by_reports = defaultdict(list)
        for scene in combinations_with_replacement(figures, size):
            key = tuple(tuple(sorted((r[i],r[j]) for r in scene))
                        for i,j in combinations(range(3), 2))
            by_reports[key].append(scene)
        count = sum(map(len, by_reports.values()))
        data = recorded[str(size)]['pairs']
        assert data['scenes'] == count and data['different_reports'] == len(by_reports)
        print('Joint reports size, scenes, reports', size, count, len(by_reports))
        for v in by_reports.values():
            if len(v)>1:
                print('  shared', [[''.join(map(str,row)) for row in s] for s in v])


def marker():
    saved = read('receipt-logic','cases.json')['histories']
    seen = set()
    linked, separate = defaultdict(set), defaultdict(set)
    # First and last flashes force the outer openings. Both possible
    # middle openings obey one change. Non-open lamp times are free.
    for m,a,b,c,t in product(bits, repeat=5):
        lamps = (f'1{a}', f'{b}0' if m else f'0{b}', f'{c}1')
        marker = (('first','second')[t], ('left','right')[m!=t])
        seen.add(((1,m+1,2), lamps, marker))
        linked[marker].add((m+1,lamps[1]))
        for side in ('left','right'):
            separate[marker[0],side].add((m+1,lamps[1]))
    assert len(saved)==len(seen)
    assert seen == {(tuple(r['left_times']),tuple(r['lamps']),tuple(r['marker'])) for r in saved}
    assert all(len(v)==4 for v in separate.values())
    for side in bits:
        for value in {k[side] for k in linked}:
            assert len(set().union(*(v for k,v in linked.items() if k[side]==value)))==4
    print('Receipt histories', len(saved), 'linked', [(k,sorted(v)) for k,v in linked.items()],
          'unlinked sizes', list(map(len,separate.values())))


def displays():
    rows = read('moving-lights','records/motion.jsonl.gz')
    # Start with every permitted occupied pair. Find all paths for a
    # given display by matching both views to each candidate at each step.
    def paths(r):
        old = [()]
        for t, view in enumerate(r['views']):
            nxt = []
            for x,y in product(range(6),repeat=2):
                if x == y or (t==0 and x>y):
                    continue
                field = [0]*6
                field[x],field[y] = (2,2) if t else (1,3)
                if [[field[j]+field[(j+1)%6] for j in range(i,i+6,2)]
                    for i in (0,-1)] != view:
                    continue
                for prev in old:
                    if not prev or all((a-b)%6 in [0,1,5] for a,b in zip(prev[-1],(x,y))):
                        nxt.append(prev+((x,y),))
            old=nxt
        return set(old)

    def state(path):
        return tuple(sorted((line[-1],len(line),7+2*i,tuple(sorted(set(line))))
                            for i,line in enumerate(zip(*path))))

    def report(path):
        return tuple(sorted((line[-1],3,'below' if i else 'above',
                             'again' if line[-1] in line[:-1] else 'new')
                            for i,line in enumerate(zip(*path))))

    by_rep, by_state = defaultdict(set), defaultdict(set)
    for j,row in enumerate(rows,1):
        possible = paths(row)
        assert possible == {tuple(map(tuple,p)) for p in row['possible']}
        memory = frozenset(map(state,possible))
        reports = frozenset(map(report,possible))
        assert reports == {tuple(map(tuple,z)) for z in row['observations']}
        by_rep[reports].add(memory)
        by_state[memory].add(reports)
        if j in (3,22):
            print('Moving lights line',j, 'paths',len(possible), 'state count',len(memory),
                  'place 0 appeared',any(0 in track[-1] for v in memory for track in v))
    print('  reports, several memories, memories, several reports', len(by_rep),
          sum(len(v)>1 for v in by_rep.values()),len(by_state),sum(len(v)>1 for v in by_state.values()))


def visits():
    m = read('second-use','records/matched.json')
    for n,c in enumerate(m['cases']):
        seq = m['found'][('first','second')[n]] + m['found']['after']
        pairs = []
        for flips in product(bits, repeat=len(seq)-1):
            path = [p[::-1] if swap else p for p,swap in zip(seq,(0,)+flips)]
            tracks = list(zip(*path))
            if any((a-b)%6 not in (0,1,5) for track in tracks for a,b in zip(track,track[1:])):
                continue
            repeat = [[int(t[j] in t[:j]) for j in (8,9)] for t in tracks]
            focus = path[7].index(2)
            assert repeat[1-focus]==[1,1] and tracks[focus][-2:]==(1,0)
            pairs.append(repeat[focus])
        assert sorted(pairs)==c['joined']['pairs']
        assert c['joined']['trace']==m['cases'][1-n]['crossed']['trace']
        assert c['joined']['pairs']==m['cases'][1-n]['crossed']['pairs']
        a,b = pairs
        opposite = sorted([[a[0],b[1]],[b[0],a[1]]])
        assert opposite==c['crossed']['pairs']
        print('Second use', n+1, 'joined', sorted(pairs), 'exchange', opposite,
              'restore', sorted([[opposite[0][0],opposite[1][1]],[opposite[1][0],opposite[0][1]]]))


marks()
figures()
marker()
displays()
visits()

def panel():
    rows = read('contact-survey','records/large-panels.json.gz')
    row = next(r for r in rows if r['id']==73)
    events = row['input']['events']
    pair = row['input']['gates']
    assert pair==[[7,16]]
    # Name one positive source per 1. All other addresses may be 0.
    # Turn off any unforced control. These changes preserve all zeros
    # and cannot add a forbidden pair. Repetition of a source is allowed.
    def ends(omit):
        want = [(i,j) for k,(i,j,v) in enumerate(events,1) if v==1 and k not in omit]
        zero = [(i,j) for k,(i,j,v) in enumerate(events,1) if v==0 and k not in omit]
        possible = set()
        for vals in product(*want):
            ones = set(vals)
            if any(a^1 in ones for a in ones) or any(i in ones and j in ones for i,j in zero):
                continue
            possible.add(0)
            on = {a//2 for a in ones if a%2}
            if not any(set(p)<=on for p in pair):
                possible.add(1)
                break
        return sorted(possible)
    full = ends(set())
    singles = {i:ends({i}) for i in range(1,len(events)+1)}
    keep = [k for k,v in singles.items() if v!=full]
    assert full==ends({12})==[0]
    assert all(singles[j]==[0,1] for j in keep)
    assert keep==read('contact-survey','records/one-list.json')['panel_73']['necessary_arrivals_counting_from_one']
    assert keep==[j for j in range(1,21) if j!=12]
    # Every set with another reading absent is a subset of one of the
    # 19 successful withdrawals, and can use its same witness.
    print('Contact panel 73 full and excluding 12',full,ends({12}), 'others',len(keep),
          'hence exactly 2 of', 2**len(events), 'exclude 1 by set inclusion')


def illusion():
    binding = read('illusion','records/binding.json')['identity_calibration']
    names = {r['earlier']:r['member'] for r in binding if r['earlier']==r['later']}
    assert len(names)==len(set(names.values()))==4
    for row in binding:
        first = row['order']=='AB'
        old,new = row['earlier'],row['later']
        used = old[0]+new[1] if first else new[0]+old[1]
        assert row['used']==used and names[used]==row['member']
        changed = names[format(int(used,2) ^ (1 if first else 2), '02b')]
        for route,versions in row['uses'].items():
            for intervention,word in versions.items():
                diff = intervention in ('before','private') or (route=='fresh' and intervention=='after')
                assert word == (changed if diff else names[used])
        if (old,new)==('01','10'):
            print('Illusion',row['order'],old,new,'uses',used,row['uses'])
    extra = read('illusion','records/extra.json')
    tally = Counter()
    levels=(1,2,4)
    assert {tuple(r[0]) for r in extra['trials']} == set(product(levels,repeat=3))
    for (s,l,r),local,other,restore in extra['trials']:
        assert local==restore
        for trial,z in ((local,l),(other,r)):
            assert trial['input']==[s*l,r,z]
            assert trial['marks']==[int(a*z==s*l) for a in levels]
        assert local['marks'][levels.index(s)]==1
        tally['correct' if other['marks'][levels.index(s)] else
              'wrong' if any(other['marks']) else 'empty'] += 1
    assert tally==extra['remote']
    print('  checked',len(binding),'identity cases. Light remote patch',dict(tally))


panel()
illusion()

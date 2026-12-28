"""Audit supplied records only. No import of the receiver, trial or examiner."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

base = Path(__file__).resolve().parent / 'records'
for line in (base / 'prepared.sha256').read_text().splitlines():
    expected, filename = line.split()
    assert sha256((base / filename).read_bytes()).hexdigest() == expected

def table(name):
    with (base / (name + '.csv')).open() as f:
        return list(csv.DictReader(f))

def events(channel):
    return [(n,bit) for n,bit in enumerate(channel) if bit != '.']

durations = defaultdict(list)
for r in table('calibration'):
    (t, bit), (end, pulse) = events(r['received'])
    assert bit == pulse == '1' and events(r['immediate']) == [(0, '0')]
    assert events(r['sent']) == [(t, '1')]
    durations[r['round'],r['reverse_order']].append((t, end-t))
rounds = ['same','reversed','independent']
permitted = {}
for k in rounds:
    pairs = durations[k,'0']
    assert durations[k,'1'] == pairs[::-1]
    assert all(sorted(column) == [4]*3 + [5]*3 + [6]*3 for column in zip(*pairs))
    permitted[k] = set(pairs)
assert permitted['same'] == {(4,4),(5,5),(6,6)}
assert permitted['reversed'] == {(4,6),(5,5),(6,4)}
assert permitted['independent'] == set(product([4,5,6],repeat=2))

source = {}
groups = defaultdict(Counter)
starts = set()
obs = {}
for s in table('signals'):
    n = s['episode']
    streams = tuple(s[c] for c in ('immediate','received','sent'))
    (start,e), (g,l) = events(streams[0])
    (t,y), (end,pulse) = events(streams[1])
    assert start == 0 and pulse == '1' and events(streams[2]) == [(t,'1')]
    assert {len(stream) for stream in streams} == {end+1}
    starts.add(tuple(stream[:t+1] for stream in streams))
    # External origin solely by changed delivery when one release is altered.
    changed = ''
    for i in 'EL':
        intervention = events(s['change_B_'+i])
        if intervention != events(streams[1]):
            assert intervention == [(t,str(1-int(y))), (end,'1')]
            changed += i
    assert changed in ('E','L')
    source[n] = changed
    groups[streams][changed] += 1
    obs[n] = (e,l,y,g,t,end-t)
assert len(source) == 1728 and len(groups) == 360 and len(starts) == 120
assert all(set(c.values()) == {4} for c in groups.values())
assert sum(len(c) == 2 for c in groups.values()) == 72
assert sum(c.total() - max(c.values()) for c in groups.values()) == 288
outside = table('outside')
assert len(outside) == len(source)
for r in outside:
    n = r['episode']
    e,l,y,g,t,p = obs[n]
    assert source[n] == r['source']
    assert (e,l,g,p) == (r['first'][0], r['second'][0], int(r['gap']), int(r['test']))
    assert (t,y) == (int(r['travel']),r['first'][1]) if source[n] == 'E' else (t,y) == (int(r['travel'])+g,r['second'][1])

def expression(left,right):
    return 'eq('+left+','+right+')'

totals = defaultdict(Counter)
collisions = Counter()
seen = set()
for r in table('prepared'):
    n,k = r['episode'],r['round']
    assert (n,k) not in seen
    seen.add((n,k))
    e,l,y,g,t,p = obs[n]
    # Identify actual operand use before consulting references.
    picks = ''.join(i for i in 'EL' if r['words'] != r['edit_'+i])
    assert (picks or '-') == r['links'] == r['other_body'] == r['opposite_order']
    assert r['words'] == r['restore_edits']
    assert r['words'] == (' '.join(expression({'E':e,'L':l}[i],y) for i in picks) or '-')
    assert r['swap_refs'] == (' '.join(expression({'E':l,'L':e}[i],y) for i in picks) or '-')
    for x in 'EL':
        alt = str(1-int(y)) if x == source[n] else y
        assert r['edit_B_'+x+'_links'] == r['links']
        assert r['edit_B_'+x+'_words'] == (' '.join(expression({'E':e,'L':l}[i], alt) for i in picks) or '-')
        assert r['edit_'+x] == (' '.join(expression(str(int({'E':e,'L':l}[i])^(x==i)),y) for i in picks) or '-')
    # Enumerate possible starts under each calibration. Ignore outside source labels.
    def candidates(pulse):
        return ''.join(i for i,time in [('E',0),('L',g)] if any(time+d==t and (pulse is None or pulse==test) for d,test in permitted[k]))
    assert candidates(None) == r['before']
    assert candidates(p) == picks
    assert (candidates(t if source[n]=='E' else t-g) or '-') == r['restore_duration']
    result = {'':'empty','EL':'open'}.get(picks, 'right' if picks == source[n] else 'wrong')
    totals[k][result] += 1
    if result=='wrong' and e==l:
        collisions[k] += 1
assert seen == set(product(source,rounds))
assert totals == json.loads((base/'results.json').read_text())['counts']
assert collisions == {'same':96, 'reversed':96}
print(len(seen), 'uses checked using input streams and edited records.')
print('Prefix and complete counts',len(starts),len(groups))
print('Groups by number of possible origins',dict(Counter(map(len,groups.values()))))
for k in rounds:
    forced = 0
    for streams, counts in groups.items():
        if len(counts) < 2: continue
        (_,a),(gap,b) = events(streams[0])
        (time,_),(stop,_) = events(streams[1])
        options = [time-start for start in (0,gap) if (time-start,stop-time) in permitted[k]]
        forced += len(options)==1
    assert forced == (0 if k=='independent' else 48)
    print(k,dict(totals[k]),'wrong with unchanged word',collisions[k], 'forced groups',forced)

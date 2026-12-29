"""Reconstruct reception, saved responses and joint answers from the published tables."""
from collections import defaultdict, Counter
import csv
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit('python3 -ISB reception.py BASE')
base = Path(sys.argv[1]) / 'experiments'

def read(study, name):
    path = base / study / 'evidence' / name
    with path.open(encoding='utf-8', newline='') as f:
        if name.endswith('.csv'):
            return list(csv.DictReader(f))
        if name.endswith('.jsonl'):
            return [json.loads(row) for row in f]
        return json.load(f)

def words(n, alphabet):
    return map(''.join, product(alphabet, repeat=n))

def lamp():
    regimes = [(1,0,0), (-1,0,0), (2,10,0), (1,0,1)]
    observed = [set(), set()]
    total = 0
    for s,o,d in regimes:
        for bits in product(range(2), repeat=2):
            for bg in product(range(3), repeat=2):
                signals = [(s*(2*b+a)+o+d, s*a+o) for b,a in zip(bits,bg)]
                diffs = [abs(x-y) for x,y in signals]
                for b,x in zip(bits,diffs):
                    observed[b].add(x)
                assert tuple(int(x>=2) for x in diffs) == bits
                assert (signals[0][1] == signals[1][1]) == (bg[0] == bg[1])
                total += 1
    saved = read('sensor-limits','Results.json')['regimes']
    assert total == saved['common_decoder_all_answers'] == 144
    assert saved['outside_scope_equal_readings'] == [[2,0],[2,0]]
    print('lamp histories', total, 'off/on differences', list(map(sorted, observed)))

def exposure():
    table = read('two-exposures','records/views.csv')
    for source in ('original','copy'):
        cases = []
        for w,v,slot,k in product(words(2,'01'),words(2,'01'),(0,1),(0,1)):
            used = slot if source == 'original' else 0
            replies = tuple(int(x[used])^k for x in [w,v])
            cases.append(((w,v),replies,slot))
        for name, select in [('letters_only', lambda x:x[0]),('replies_only', lambda x:x[1]),
                             ('both_contacts',lambda x:x[:2])]:
            groups = defaultdict(list)
            for case in cases:
                groups[select(case)].append(case[2])
            sizes = [len(vals) for vals in groups.values() if len(set(vals))==1]
            result = (len(cases),len(groups),len(sizes),sum(sizes))
            row, = [r for r in table if r['view']==name and r['source']==source]
            assert result == tuple(int(row[c]) for c in ('worlds','reports','unique_reports','unique_worlds'))
            print('two exposures',source,name,'settled',sum(sizes),'of',len(cases))
    data = read('two-exposures','records/comparisons.jsonl')
    for line, second in [(217,'ba'),(325,'bb')]:
        r=data[line-1]
        assert [r[k] for k in ('source','first','second','ending','key','route','edit')] == [
            'original','aa',second,'p','uv','time','intact']
        assert [e for e in r['events'] if e[0] in ('choose','reply')][:3] == [
            ['reply','u'],['reply','v'],['choose','ab']]

def occasions():
    table = read('occasions','messages.csv')
    assert len({(r['F'],r['A'],r['B'],r['case']) for r in table}) == 56
    for r in table:
        f,a,b = (r[k] for k in ('F','A','B'))
        case=r['case']
        read_middle=case in ('Fresh','Lost','Substitute')
        middle = a if case=='Fresh' else f if case in ('Copy','Substitute') else ''
        last = b if read_middle or case=='Erase' else max(a,b)
        assert r['read_at_8'] == (a if read_middle else '')
        assert r['delivered_at_8']==middle and r['all_deliveries'].split()==list(f+middle+last)
        if f==a==b=='0':
            assert r['rows_after_12']=='[]'
    print('occasions',len(table),'representative rows, middle read, delivery and end sequence')

def subjects():
    piece = read('subjects','reply.json')['piece_three']
    branches = piece['branches']
    assert piece['complete_state_equal_for_R_Q']
    assert all(v==branches['own'][k] for k,v in branches['from_Q'].items() if k!='from_setting')
    assert [(branches[c]['current_row'][1],branches[c]['next']['forecast']) for c in
            ('own','from_Q','from_P','absent')] == [(0,None),(0,None),(1,1),(None,1)]
    tests=read('subjects','use.json')['agreement']['comparisons']
    assert {(r['pending'],r['tried_address']) for r in tests}==set(product((1,2),repeat=2))
    for r in tests:
        pending = r['pending']
        for label, result in r['uses'].items():
            matching=label=='both' or label=={1:'R_only',2:'Q_only'}[pending]
            assert result['forecast']==(1 if matching else None)
            assert set(g[-1] for g in result['grounds'])==({1} if matching else {0,1})
    print('subjects',len(tests),'pending/tried combinations. Only withholding the matching agreement restores 1')

def sample():
    states=read('sampling','states.json')
    assert len(states)==8
    assert all(x['different_after']==list(range(28,43)) and x['worker_equal_throughout']
               and x['equal_after_48'] for x in states)
    four = read('sampling','followup.csv')
    assert len(four)==80
    for r in four:
        assert (r['BC_equal_after_43']=='False') == (r['L43']=='absent' and r['lifetime']=='7')
        assert (r['moved49']=='True') == (int(r['force49'])>=3)
    print('sampling traces',len(states),'summary pairs and',len(four),'follow-up rows')
    # Reconstruct the bank, including insertion order, from the displayed frames
    # and the reported request and support sequences. No forecast computation.
    bank = {}
    for row in read('sampling','steps.csv'):
        h,t = row['history'], int(row['step'])
        if t==0:
            bank[h]={}
            last, weights, store = {}, {}, {}
            support, due = '00', ()
        if row['support']!=support:
            for key in due:
                weights[key]=1+weights.get(key,0)
        support=row['support']
        store = {j:v for j,v in store.items() if t-v[0]<6}
        force = [sum(weights.get((i,j,t-at),0) for i,at in last.items()
                     if i!=j and t-at<=6) for j in range(9)]
        assert int(row['L_input'])==force[1] and int(row['D_to_L_4'])==weights.get((4,1,4),0)
        request = None if row['request']=='none' else int(row['request'])
        moves = [j for j,x in enumerate(force) if x>=3] if request is None else [request]
        assert row['moved']==(''.join(map(str,moves)) or '-')
        paths = {j:tuple((i,j,t-last[i]) for i in range(9)
                         if i not in moves and i in last and t-last[i]<=6) for j in moves}
        for j in moves:
            last[j]=t
            value = row['display'][j]
            if value!='.':
                store[j]=(t,value,paths[j])
        source,ans,due=store.get(request,('none','none',()))
        assert (str(source),ans)==(row['sampled_at'],row['reply'])
        assert int(row['L_remaining'])==(6-t+store[1][0] if 1 in store else 0)
        bank[h][t]=(tuple(weights.items()),tuple(store.items()),tuple(last.items()),tuple(paths.items()),support,due)
    B,C = bank['saved-fresh'], bank['fresh-saved']
    unequal=[t for t in B if B[t]!=C[t]]
    print('ordered bank reconstruction',sum(map(len,bank.values())),'steps. Mixed states differ after',unequal)
    print('mixed weights ordered at 43',B[43][0],C[43][0])
    assert unequal==list(range(28,43))

def zero():
    records=read('zero','replies.json')
    count=Counter()
    assert len({tuple(r['questions']) for r in records})==6
    assert len({tuple(sorted(r['questions'])) for r in records})==1
    for r in records:
        assert r['every_ordinary_end_state_matches']
        first,=[cue for cue,c in r['comparisons'].items()
                if c['before']['target_forecast']!=c['zero']['target_forecast']]
        count[first]+=1
        print('zero', ''.join(map(str,r['questions'])), 'recorded' if r['recorded'] else 'alternate',
              'first change',first)
    assert count=={'R':4,'Q':2}

def reading():
    data=read('reading-count','comparisons.json')
    terms=[]
    for r in data['trials'][::2]:
        a,b,c=r['course'][:3]
        assert [s[0]['ask'] for s in (a,b,c)]==[0,1,3] and b[1]==0
        terms.append((a[1],b[0]['forecast'],c[0]['forecast'],c[0]['predict']))
    assert terms==[(1,1,None,0),(0,None,None,1),(None,None,None,None)]
    t=data['interventions']
    assert [(t[k]['ask'],t[k]['forecast'],t[k]['predict']) for k in (
        'first','without_pieces','second','without_B_C','without_one_reason_for_C')] == [
            (1,1,1),(1,None,1),(3,None,0),(3,None,None),(3,None,0)]
    print('reading-count A, R at B, R at C, predicted C',terms)

# Each pair is written as two digits, latest agreement then unbroken agreement.
def terminal(b, filled):
    marks = b + ''.join(filled).replace('.','')
    return str(int(marks[-1]==b)) + str(int(len(set(marks))==1))

def direct(word,b):
    return frozenset(terminal(b,c) for c in product(*('.01' if v=='?' else v for v in word)))

def separate(pairs):
    return tuple(''.join(sorted({p[i] for p in pairs})) for i in (0,1))

def next_pairs(pairs,v,b):
    if v=='.':
        return pairs
    if v=='?':
        return pairs | next_pairs(pairs,'0',b) | next_pairs(pairs,'1',b)
    if v!=b:
        return frozenset(['00'])
    return frozenset('1'+p[1] for p in pairs)

def habit():
    full=read('habit','bounds.csv')
    assert len(full)==63
    for r in full:
        bits = '01' if r['available']=='later' else r['available'][-1]
        idx = {'latest':[0],'unbroken':[1],'both':[0,1]}[r['question']]
        profiles = {tuple(terminal(b,w)[i] for b in bits for i in idx)
                    for w in words(int(r['length']),'.01')}
        assert len(profiles)==int(r['necessary'])==int(r['constructed'])
    misses=read('habit','missed.csv')
    for r in misses:
        p=direct(r['visible'],r['original'])
        assert r['possibilities']==' '.join(sorted(p))
        assert tuple(r[x] for x in ('latest','unbroken'))==tuple('open' if v=='01' else v for v in separate(p))
    assert len(misses)==216
    print('habit complete bounds',len(full),'and one-miss joint rows',len(misses),'matched')
    for bits in ('01','0','1'):
        all_joint,all_separate=set(),set()
        next_by_marginal={}
        extra={}
        for n in range(5):
            groups=defaultdict(set)
            for word in words(n,'.01?'):
                brute=tuple(direct(word,b) for b in bits)
                state=tuple(frozenset(['11']) for b in bits)
                for letter in word:
                    prev=tuple(map(separate,state))
                    state=tuple(next_pairs(p,letter,b) for p,b in zip(state,bits))
                    after=tuple(map(separate,state))
                    assert next_by_marginal.setdefault((prev,letter),after)==after
                assert state==brute
                sep=tuple(map(separate,state))
                assert extra.setdefault((sep,word.count('?')==1),brute)==brute
                groups[sep].add(state)
                all_joint.add(state)
                all_separate.add(sep)
            if n==4:
                nj=sum(map(len,groups.values()))
                print('habit b profile',bits,'visible records',4**n,'joint',nj,'separate',len(groups),
                      'split separate profiles',sum(len(g)>1 for g in groups.values()),
                      'with one-miss flag no ambiguity')
                assert nj==len(all_joint) and len(groups)==len(all_separate)
                assert (nj,len(groups))==((14,11) if bits=='01' else (7,6))
    for word in ('...?','..??'):
        for b in '01':
            joint=direct(word,b)
            print(word,'b',b,'joint',sorted(joint),'separate',separate(joint),
                  'unbroken given last agrees',sorted({p[1] for p in joint if p[0]=='1'}))

for test in (lamp,exposure,occasions,subjects,sample,zero,reading,habit):
    test()

"""Checks on the deposits. No import of any of the new experiments.
Use --replay as well to run the procedures independently and compare output bytes.
"""
from pathlib import Path
import sys,hashlib,json,itertools,gzip,subprocess,math
from collections import defaultdict
root=Path(__file__).resolve().parent
earlier=root/'earlier'
sys.path.insert(0,str(earlier))
from selected import checked
if not __debug__:raise RuntimeError('Keep assertions enabled')
sha=lambda b:hashlib.sha256(b).hexdigest()
order='attempts clerk order calculation three earlier_use symbols connections timing hand names settling completion again together'.split()
saved={n:json.loads((root/(n+'.json')).read_text()) for n in order}
def integrity():
    notes={sha(p.read_bytes()) for p in root.glob('Before-*.txt')}
    assert len(notes)==15
    assert notes=={v for rec in saved.values() for v in (rec['plans'] if 'plans' in rec else [rec['plan']])}
    source=earlier/'filing'
    manifest=json.loads((source/'source.json').read_text())
    for file,h in manifest['files'].items():
        assert sha((source/file).read_bytes())==h,file
    assert sha((earlier/'past.json').read_bytes())=='c70dbaddc8fbd2bac507792a7d49b68d770c013391182b43efc3e78a89fb908c'
    rows=gzip.decompress((source/'paired.jsonl.gz').read_bytes()).splitlines(keepends=True)
    assert [sha(p) for p in rows]==manifest['paired.jsonl.gz']['original_row_hashes']
    for name in ('sense.py','replay/candidate.py','replay/alternative.py','replay/cross-replay.jsonl.gz'):
        checked(name)
    return [json.loads(p) for p in rows]
def attempts():
    x=saved['attempts']
    t=x['test']
    assert t['remaining_difference']==['tried']
    assert [p['work']['ask'] for p in t['first']]==[0,1,0,0]
    assert [p['work']['predict'] for p in t['first']]==[1,1,1,None]
    for i,item in enumerate(t['following_no_value']):
        assert item['ordinary']['ask']==1-i and item['exchanged']['ask']==i
    assert len(t['equal_sequence'])==len(t['same_assigned'])==9
    for run in t['equal_sequence']:
        assert bool(run['end_difference'])==(run['values'][0]!=run['values'][1])
    for run in t['same_assigned']:
        assert run['same_end'] and run['after']['rows'][-1][:2]==[run['A'],run['B']]
    assert len(x['earlier'])==6
    for cmp in x['earlier']:
        assert not cmp['changed_state'] and cmp['ordinary']['why']!=cmp['without_division']['why']
    o=saved['order']
    initial=list(zip(*[[m>>i&1 for i in range(8)] for m in o['public']]))
    assert sorted(initial)==sorted([(n,n,n,0,0,0,0,0,0,1-n) for n in range(2)]*4)
    for group in o['pairs']:
        assert group['all_end_states_equal']
        for r in group['runs']:
            one,two,three=r['history']
            at=int(r['suppress_A_for_opening'])
            assert [h['work']['ask'] for h in [one,two,three]]==[at,1-at,None]
            assert [one['received'],two['received']]==[group['values_at_A_B'][i] for i in [at,1-at]]
            for row,want in [(one,0),(two,int(one['received']==1))]:
                assert row['usual_prediction']==want and row['work']['predict']==(
                    None if r['omit_expectation'] else want)
    # Use the list-based earlier checker. Its forecast at the requested
    # place has no input giving the reason for the current question.
    sys.path.insert(0,str(earlier/'replay'))
    import alternative
    records=list(map(json.loads,gzip.decompress(checked('replay/cross-replay.jsonl.gz')).splitlines()))
    assert sum(alternative.inspect(s['record'],'derive') for s in records)==222
    ref=[]
    for c in records:
        for _,steps in c['record'][1]:
            ref.append([[t[0]['ask'],t[0]['predict'],t[1]] for t in steps if len(t)==2])
    assert sum(map(len,ref))==174
    assert ref==[x['recovered'] for x in o['archive']]
    for source in o['contacts']:
        a,b=[x['reports'] for x in source['streams']]
        def values(seq,j):return [u[2] if j<0 else int(u[0]==j) for u in seq]
        def distinct(t):
            return [i for i in range(9) if t(values(a,i))!=t(values(b,i))]
        for label,calc in [('pulses',tuple),('held',any),('last',lambda seq:seq[-1])]:
            r=source['differences'][label]
            assert distinct(calc)==r['distinct_contacts']
            assert r['returns_differ']==(calc(values(a,-1))!=calc(values(b,-1)))
def archives():
    x=saved['clerk']
    assert len(x['short_histories'])==sum(6**i for i in range(5))
    for seq,acts,first in x['short_histories']:
        yes=set()
        together=False
        for s in seq:
            if s[-1]=='+':yes.update(s[:-1])
            together|=len(s)==3
        assert first==('look0' if together and len(yes)==2 else 'dial')
    posted=x['posting']['later']
    assert {k for k,v in posted.items() if v['first']=='dial'}=={'only_P_posted','conditions_removed'}
    assert x['source_test']['unchanged'][-1]['out']['route']=='book'
    assert x['source_test']['forced_recalculation'][-1]['out']['route']=='fresh'
    for r in x['repertoire']:
        handles=set(r['earlier_handles'])
        expected='stop' if len(handles)!=1 else 'look'+str(next(iter(handles)))
        assert r['first']==expected
        if len(handles)==1:
            for ex in r['probes']:
                yes=ex['reply_if_called']
                stopped=yes and not r['marks_on_X'][next(iter(handles))]
                assert (ex['seen'][-1][0]=='stop')==stopped
    y=saved['calculation']['series']
    assert len(y)==16
    for r in y:
        assert all(d['match'] for d in r['prior'][:14])
        assert r['turn']['initial']=='blocked'
        if r['mode'] in ('no_access','neither','bypass_no_storage'):
            assert r['first_outward_change']==15 and r['turn']['first'][0]=='stop'
            assert not r['turn']['adopted']
        else:
            assert len(r['turn']['adopted'])==6 and r['turn']['adopted']==y[0]['turn']['adopted']
            assert r['first_outward_change'] is None
            assert len(r['last_papers'])==4 and all(v['match'] for v in r['last_papers'].values())
        if r['mode'] in ('v3_only','disconnected_v3'):
            assert dict(r['turn']['stock_after'])['decision']==[3]
            assert r['original_computations'][0]['decision']=='untried'

def hands(records):
    # Check each consequence supporting a new hand directly on the earlier paper.
    papers={n:d['days'][-1] for n,d in zip([1,9,17,25],records)}
    d=papers[17]
    signs={k:t['properties'] for k,t in zip('PXMY',d['dialog'][0][0]['orders'])}
    assert [signs[k][2] for k in 'PXMY']==[0,1,0,0]
    assert d['actual']==d['filing']==0
    assert d['law']==[[[],[2]],[[1],[4]],[[3],[4]]]
    def distinguishes(pair):
        return {i for i in (1,3) if signs[pair[0]][i]!=signs[pair[1]][i]}
    assert distinguishes('PM')=={3} and distinguishes('PY')=={1} and not distinguishes('PX')
    x=saved['three']['tests']
    assert len(x)==28
    assert len(set(tuple(t['order']) for t in x if t['source_row']==17 and t['treatment']=='first'))==6
    cases=defaultdict(list)
    for t in x:
        row=t['source_row']
        assert not t['current_contact_received']
        assert all(a['ordinary']==a['used'] for a in t['tests'])
        assert t['earlier_judgements_match']
        if row!=17:
            assert t['first']=={1:['look',[3]],9:['look',[1]],25:['issue',['dial',0]]}[row]
            continue
        expected=set()
        if t['treatment']=='cross':
            for pair in ('PY','PM'):
                if t['separate'] in ('both',pair):expected.update(distinguishes(pair))
            assert all(item['argument']==t['taken_from'] for item in t['tests'])
            assert all({u[0] for u in item['seen']}=={p for p in ('PY','PM') if t['separate'] in ('both',p)} for item in t['tests'])
            cases[t['separate']].append(t)
        if t['treatment'] in ['first','general_first']:
            seq=['PYM'[n] for n in t['order']]
            mate=next(s for s in seq if s!='P')
            expected=distinguishes('P'+mate)
        if t['treatment'] in ('all','general_all'):expected={1,3}
        assert len(t['exchanges'])==3
        for v in t['exchanges']:
            moves=set()
            for proposal in v['supported']:
                assert proposal['old_site']=='request' and proposal['argument']==0
                pairs=set(proposal['arguments'])
                assert len(pairs)==1
                pair=next(iter(pairs))
                assert len(pair)==2 and 'P' in pair
                mark,=distinguishes(pair)
                assert proposal['now']==[[[mark]],'written']
                moves.add(mark)
            assert moves==expected,(t['treatment'],moves,expected)
        if len(expected)==1:
            arm,=expected
            assert t['first']==['look',[arm]]
            order=t['completed']
            assert [e.get('in') for e in order]==[[[arm,0]],[True,[4]],[[4,0]],None]
            assert order[-1]['act']==['issue',['buy',1]]
        else:
            assert t['first']==['stop','opening'] and len(t['completed'])==1
    for keep,(a,b) in cases.items():
        assert {a['taken_from'],b['taken_from']}=={'PY','PM'}
        # Every logged subsequent attempt, including its source events,
        # is equal when access is held and the upstream result exchanged.
        assert a['exchanges']==b['exchanges'] and a['completed']==b['completed']
    for tests in saved['earlier_use']['trials'].values():
        assert len(tests)==24
        for r in tests:
            interrupted=2 in r['interrupted']
            assert (not r['request'])==interrupted
            assert r['earlier_proposal']==([[[]],'blocked'] if interrupted else [[],'undecided'])
    h=saved['hand']
    for t in h['signals']:
        mark=1 if t['order'][1]==1 else 3
        op=t['change']
        if op=='eligibility':mark=4-mark
        want=['stop','opening'] if op in ('neither','both') else ['look',[mark]]
        assert t['first']==want and t['signals']
        for pair,start,end in t['signals']:
            assert start[0]=='inspect'
            assert (start[1]!=end[1])==(op=='fields')
            assert (start[2]!=end[2])==(op in ('neither','both','eligibility'))
    for t in h['names']:
        assert t['whole_group']==['stop','opening'] and [u['physical'] for u in t['pairs']]==[1,3]
    for t in saved['names']['controls']:
        assert len(t['matched'])==19 and t['unaltered']==['stop','opening']
        letter='M' if t['offer']['M']<t['offer']['Y'] else 'Y'
        group='P'+letter+('M' if letter=='Y' else 'Y')
        for v in t['comparisons']:
            assert v['original']==group
            member=group[v['order'][1]]
            assert v['earlier']==[['P'+member,'inseparable']]
            assert {v['physical']}==distinguishes('P'+member)

def symbols():
    x=saved['symbols']
    identity={}
    for z in x['by_order']:
        k=z['order']
        for w,t in z['exercises'].items():
            row=dict(zip('PMY',w))
            # Independent description on three entries.
            joints=[k[:2],k[0]+k[2],k[1:]]
            answers=[int(row[a]==row[b]) for a,b in joints]
            n=3 if all(answers) else answers.index(0)+1
            assert len(t)==n and [v for a,v in t]==answers[:n]
            assert all(set(pair)==set(q) for (pair,_),q in zip(t,joints))
        assert z['hand']==(3 if z['used']=='PM' else 1)
        identity[k]=z
    assert len(identity)==6
    for method,want in [('final',1),('trace',3),('second',3),('sequence',6)]:
        assert len(x['by_information'][method])==want
    for w in identity['MYP']['exercises']:
        a,b=[identity[k]['exercises'][w] for k in ('MYP','YMP')]
        assert [t[1] for t in a]==[t[1] for t in b]
    assert identity['MYP']['hand']!=identity['YMP']['hand']
    for d in x['experiments']:
        table=d['table']
        # Is there any pair that requires two answers but has only one record?
        complete=all(u[0]==v[0] or u[1]!=v[1] for u,v in itertools.combinations(table,2))
        assert complete==d['uniformly_possible']
        for i,r in enumerate(d['recipients']):
            k,u,now=d['hidden_cases'][i]
            assert table[i][0]==identity[k]['first' if d['question']=='first' else 'used']
            consistent=list(range(len(table)))
            for read in r['received']:
                j=d['fields'].index(read['field'])
                assert read['received']==table[i][1][j]
                consistent=[q for q in consistent if table[q][1][j]==read['received']]
                assert consistent==read['after']
            assert r['issued']==(table[i][0] if complete else None)
            if d['case'] in ('together','reply first'):
                middle,echo=table[i][1]
                assert middle==u and r['issued']==('PM' if middle!=echo else 'PY')
                assert len(r['received'])==2 and r['received'][0]['action'] is None
    effective={s['case'] for s in x['experiments'] if s['uniformly_possible']}
    assert effective=={'together','reply first','known test','literal tests for first pair','ordinary pair on six orders'}

def pulse():
    r=saved['connections']
    d=r['alignment']
    assert not d['unknown_delay']
    for item in d['items']:
        assert item['coincidence']==int('M' in item['used'])
    for table in d['reader']:
        for k,out in zip(d['items'],table['replies'],strict=True):
            if table['fields'] in (['everP','everM','everY'],['P','truth']):
                assert out[1] is None
            else:assert out[1]==k['used']
    for material in r['exercises']:
        chosen=material['route'][1]
        for q in material['trials']:
            cut=set(q['interrupt'])
            if chosen=='E':failed={'2Y','2M'}<=cut
            elif chosen=='G':failed=False
            else:failed='2'+chosen in cut
            assert q['earlier_question']==int(not failed)
    tasks=r['questions']
    for case in tasks:
        valid=case['setting'] in ('single cuts','joint cut too')
        for item in case['tests']:
            assert item['issued']==(item['where'][0][1] if valid else None)
            if valid:
                assert item['request'][:2]==['2Y','2M']
                assert all(x.startswith('2') for x in item['request'])
    t=saved['timing']
    assert not t['delayed_M'] and len(t['either_delayed'])==2
    for row in t['fixed']:
        assert row['count_and_length'] and row['courses']==math.factorial(row['number'])
    for row in t['free']:
        n=row['number']
        m=(n-1)*(n-2)//2
        assert row['courses']==(n-1)*sum(math.perm(m,i) for i in range(m+1))
        assert row['counts_of_all']==row['count_and_length']==(n<=3)
    for n,total in t['exchange']:assert math.factorial(n)*2**(n-1)==total
    left,right=t['pair']
    assert left['counts']==right['counts']==[1]*4 and left['report']==right['report']==[1,0]
    assert left['opposite'] and not right['opposite']

def stopping():
    x=saved['settling']
    observed={tuple(c['world']):{i:state['periods'] for i,state in c['fields'].items()} for c in x['completed']}
    assert len(observed)==12
    def key(k,what,late):
        if what=='late':return 'late' if late else 'on time'
        if what=='first':return ''.join(i for i in 'PMY' if i in k[:2])
        return 'P'+next(i for i in k if i!='P')
    for (k,lag),report in observed.items():
        first=key(k,'first',lag);last=key(k,'settled',lag)
        for name in 'PMY':
            pulses=('1' if name in first else '0')+('1' if name in last and first!=last else '0')
            expected=('0'+pulses if lag and name=='P' else pulses+'0')
            assert report[name]==expected
    for e in x['experiments']:
        hypotheses=[tuple(w) for w in e['possibilities']]
        actions=[key(w[0],e['question'],w[1]) for w in hypotheses]
        for c in e['cases']:
            reality=observed[tuple(c['actual'])]
            for way in c['ways']:
                live=list(range(len(hypotheses)))
                asked=c['request']
                pending=list(asked)
                for i,(part,after) in enumerate(way['used']):
                    assert part==way['offered'][i]
                    for field in part:pending.remove(field)
                    live=[j for j in live if all(observed[hypotheses[j]][f]==reality[f] for f in part)]
                    possible={actions[j] for j in live}
                    assert live==after['remain'] and ''.join(pending)==after['pending']
                    assert after['state']==('contradiction' if not live else 'waiting' if len(possible)>1 else 'settled')
                    assert after['answer']==(next(iter(possible)) if len(possible)==1 else None)
                if not asked:assert way['end']['state']=='open'
                else:assert way['end']==way['used'][-1][1]
    def report(w,q,s='PMY',admit=False):
        exp,=[e for e in x['experiments'] if e['question']==q and e['fields']==s and e['delay_admitted']==admit]
        c,=[t for t in exp['cases'] if t['actual']==[w,True]]
        return c['request'],{' '.join(m['offered']):m['end']['answer'] or m['end']['state'] for m in c['ways']}
    demand,m=report('PMY','settled')
    assert demand=='PMY' and m['P M Y']=='PY' and m['Y M P']=='PM' and m['PMY']=='contradiction'
    assert report('PYM','first','PM')[1]['P M']=='MY'
    assert report('PYM','settled','PM')[1]['P M']=='contradiction'
    assert report('PYM','settled',admit=True)[0]=='MY' and report('PYM','late',admit=True)[0]=='PMY'
    assert x['missing']['no_delivery']['state']=='waiting' and x['missing']['delivered_silence']['state']=='contradiction'
    y=saved['completion']
    for q in y['effect']:
        assert q['after_P']['remain']==[3,5]
        assert (q['last']['state']=='contradiction')==(q['on_P']=='settled')==q['consulted_M']
    for chunk in y['complete']:
        assert len(chunk['records'])==512 and chunk['orders_of_delivery']==13
        for raw,fit,got in chunk['records']:
            candidates=set()
            for n in range(1,4):
                for tests in itertools.combinations(range(3),n):
                    terms={key(k,chunk['subject'],lag) for (k,lag),record in observed.items() if not lag and
                          all(record['PMY'[j]]==raw[j] for j in tests)}
                    if not terms:candidates.add('contradiction')
                    if len(terms)==1:candidates.update(terms)
            assert sorted(candidates)==got and fit==('contradiction' not in got)

def again():
    # No imports from the experiments. Decide activation directly by the
    # place of a mark in the order and how many comparisons are needed.
    names='PMY'
    orders=[''.join(p) for p in itertools.permutations(names)]
    words=[''.join(w) for w in itertools.product('01',repeat=3)]
    changed=['111','001','010']
    def ordinary(k,w):
        x,y,z=(w[names.index(ch)] for ch in k)
        v=('100','100','000') if x!=y else (('110','100','010') if x!=z else ('110','101','011'))
        return tuple(v[k.index(c)] for c in names)
    def choice(k):return 'P'+k.replace('P','')[0]
    def varying(t):
        out=[]
        for k in orders:
            mismatch=[c for c,x,y in zip(names,ordinary(k,'011'),t) if x!=y]
            if len(mismatch)==1:out.append([k,mismatch[0],choice(k)])
        return out
    def verify_rows(t,candidates):
        unique=set()
        for c in candidates:
            k=c['order'];j=names.index(c['contact'])
            assert [k,names[j],c['pair']] in varying(t)
            assert set(c['mapping'])=={ordinary(k,w)[j] for w in words}
            for w in words:
                x=list(ordinary(k,w));x[j]=c['mapping'][x[j]]
                assert c['reports'][w]==x and all(b in words for b in x)
            assert c['reports']['011']==list(t)
            unique.add((k,j,tuple(c['reports'][w][j] for w in words)))
        assert len(unique)==len(candidates)
    def count(t):
        return sum(8**(len({ordinary(k,w)[names.index(f)] for w in words})-1) for k,f,b in varying(t))
    record=saved['again']
    target=record['old']
    assert target==['010','100','000'] and record['initial']=='contradiction'
    ws=record['alternatives']
    assert len(ws)==count(target)==24
    verify_rows(target,ws)
    def vals(r,fields):return tuple(r['reports'][f[:3]][names.index(f[-1])] for f in fields)
    def fits(keys):
        groups=defaultdict(set)
        for row in ws:groups[vals(row,keys)].add(row['pair'])
        return all(len(g)==1 for g in groups.values())
    def least(fields):
        kept=[]
        for n in range(1,len(fields)+1):
            for subset in itertools.combinations(fields,n):
                if any(set(a)<=set(subset) for a in kept):continue
                if fits(subset):kept.append(subset)
        return {tuple(sorted(a)) for a in kept}
    all_keys=[w+'-'+f for w in changed for f in names]
    assert least(all_keys)==set(map(tuple,record['irreducible']))=={
        ('111-Y',),('010-P',),('001-P','111-P'),('001-Y','010-Y')}
    for m in record['openings']:
        requested=m['requests']
        assert set(requested)<=set(m['available'])
        assert fits(m['available'])==fits(requested)==(m['before']=='waiting')
        assert len(m['sessions'])==len(ws)
        for j,trial in enumerate(m['sessions']):
            assert trial['sent']==list(vals(ws[j],requested))
            expected=[i for i,w in enumerate(ws) if list(vals(w,requested))==trial['sent']]
            assert expected==trial['remained']
            assert trial['answer']==(ws[j]['pair'] if requested else None)
            assert trial['state']==('settled' if requested else 'open')
    for item in record['comparisons']:
        assert (item['state']=='waiting')==(item['contact']=='Y')
        for row,(match,act) in zip(ws,item['outcomes']):
            a,b=vals(row,[w+'-'+item['contact'] for w in item['compare']])
            assert match==(a==b) and act==(row['pair'] if item['asked'] else None)
    changes=record['limits']
    assert [z['order'] for z in changes['shared_new_orders']]==['MYP']
    for w,shared in changes['shared_new_orders'][0]['table'].items():
        assert shared[0]==shared[1]==list(ordinary('MYP',w))
        for k,i,m in changes['earlier']:
            assert shared[0][i] not in m
            y=list(ordinary(k,'011'));y[i]=m[y[i]]
            assert y==target
    for w,case in changes['changing_reports'].items():
        assert case['ordinary']==[list(ordinary(k,w)) for k in ['PMY','YMP']]
        a,b=case['ordinary'];x=case['shared']
        assert x[1:]==a[1:] and x[:2]==b[:2]
    cases=record['survey']['records']
    raw={ordinary(k,'011') for k in orders}
    expected={t for t in itertools.product(words,repeat=3) if t not in raw and varying(t)}
    assert len(raw)==4 and len(expected)==len(cases)==76 and {tuple(c['old']) for c in cases}==expected
    harder=set()
    for item in cases:
        t=tuple(item['old'])
        assert item['orders']==varying(t) and item['alternatives']==count(t)
        for what,j in [('pair',2),('contact',1)]:
            answers={p[j] for p in varying(t)}
            if len(answers)>1:harder.add(t)
            for info in item['questions'][what].values():
                assert info['state']==('waiting' if len(answers)>1 else 'settled')
                assert info['issued']==(next(iter(answers)) if len(answers)==1 else None)
    assert len(harder)==8
    other=saved['together']
    assert other['old']==['100']*3 and other['ordinary']=='contradiction'
    assert other['candidate_orders']==varying(other['old']) and count(other['old'])==256
    assert {tuple(k['old']) for k in other['unresolved']}==harder
    def separates(t,keys):
        # Do any two histories with different answers admit the same
        # reports? At each contact replace one unknown by each true local
        # shape. Equality at the same input has to survive across words.
        for a,b in itertools.combinations(varying(t),2):
            if a[2]==b[2]:continue
            possible=True
            for f in names:
                i=names.index(f)
                trials=['011']+[w for w,c in keys if c==f]
                for world,rival in [(a,b),(b,a)]:
                    changes={}
                    for w in trials:
                        raw=ordinary(world[0],w)[i]
                        need=ordinary(rival[0],w)[i]
                        if world[1]==f:
                            # In an ambiguous old triple the two exceptional
                            # lines are different. The rival is faithful here.
                            assert rival[1]!=f
                            if changes.setdefault(raw,need)!=need:possible=False
                        elif rival[1]!=f and raw!=need:possible=False
            if possible:return False
        return True
    for item in other['unresolved']:
        t=item['old']
        def check(info,keys):
            possible=separates(t,keys)
            assert possible==(info['opening']=='waiting')
            asked=[(f[:3],f[-1]) for f in info['asked']]
            assert set(asked)<=set(keys) and separates(t,asked)==possible
            assert bool(info['replies'])==possible
        for s,m in item['all_forms'].items():check(m,list(itertools.product(words,s)))
        for w,m in item['changes'].items():check(m,list(itertools.product([w],names)))
        assert item['single']==[w+'-'+f for w in changed for f in names if separates(t,[(w,f)])]
        assert any(m['asked'] for m in item['changes'].values())
        if t==other['old']:
            assert not item['single']
            assert {s for s,r in item['all_forms'].items() if r['asked']}=={'PM','PY','PMY'}
        else:assert item['single']
    for test in other['tests']:
        fixed=not test['place_can_change'] or test['same_trial']
        assert fixed==(test['opening']=='waiting')
        if test['signal']=='second':
            d={tuple(v):a for v,a in test['by_response']}
            pair='P'+test['contacts'][1]
            other_pair='PY' if pair=='PM' else 'PM'
            assert d['0','0']==([other_pair] if fixed else ['PM','PY'])
            assert d['0','1']==d['1','0']==[pair]
            assert (('1','1') not in d)==fixed
            if fixed:assert {tuple(v):[a] for v,a in test['replies']}==d
        if test['signal']=='joined' and fixed:
            assert len(test['asked'])==1 and len(test['replies'])==2
    assert set(c['contacts'] for c in other['shared'])=={'P','M','Y','MY'}
    for c in other['shared']:
        assert {choice(k) for k in c['orders']}=={'PM','PY'}
        for w,(u,v) in c['all_three'].items():
            for k,val in zip(c['orders'],(u,v)):
                raw=list(ordinary(k,w));i=names.index(k[-1]);raw[i]='10'+raw[i][2]
                assert val==raw
            assert all(u[names.index(f)]==v[names.index(f)] for f in c['contacts'])
    first=other['given_first']
    assert first['P']['P']['opening']=='waiting'
    assert all(first[c][f]['immediate']=='P'+c for c in 'MY' for f in names)


def replay():
    for name in order:
        got=subprocess.check_output([sys.executable,'-ISB',str(root/(name+'.py'))],cwd=root)
        wanted=(root/(name+'.json')).read_bytes()
        if got!=wanted:
            raise AssertionError((name,'different bytes','same data' if json.loads(got)==saved[name] else 'different data'))
        print(name,'reproduced',flush=True)
if __name__=='__main__':
    cases=integrity()
    attempts();archives();hands(cases);symbols();pulse();stopping();again()
    print('Source checks, prior designs, stored cases and independent consequences agree.',flush=True)
    if '--replay' in sys.argv:replay()

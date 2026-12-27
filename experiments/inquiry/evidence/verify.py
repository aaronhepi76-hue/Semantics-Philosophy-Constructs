"""Check the read-only records without importing recipient or apparatus.
Optionally repeat each named small computation and compare exact bytes."""
from pathlib import Path
import sys,json,itertools,hashlib,subprocess
if not __debug__:raise RuntimeError('Keep assertions enabled')
here=Path(__file__).resolve().parent
designs=dict(returns='the-first-return',scope='the-use',signs='using-the-sign',
             two='the-two-records',one_edit='changing-one-mark',agency='following-the-comparison',
             old_trials='the-old-second-step',interrupts='the-old-second-step',
             review='trusting-a-return',consequence='changing-the-question',
             limits='the-general-checks',first='the-first-position',
             later_use='an-unfinished-expression',three='three-records',
             pending='comparing-pending-records',delivery='the-separate-indication',
             original_scope='restoring-the-first-pair')
def load(k):
    return json.loads((here/(k+'.json')).read_bytes())
def positions(values):
    return ''.join('ABCD'[i] for i in values)
def proof():
    assert set(designs)=={p.stem for p in here.glob('*.json')}
    for k,d in designs.items():
        plan=(here/('Before-'+d+'.txt')).read_bytes()
        assert hashlib.sha256(plan).hexdigest()==load(k)['plan'],k
    print('16 design notes matched 17 records.')
def movement():
    for t in load('returns')['cases']+load('signs')['examples']:
        signed=t.get('reader')=='WithSigns'
        effect=t.get('trigger')
        who=t.get('p',t.get('issued'))
        bits=list(t.get('initial',t.get('signs')))
        initial=bits.copy()
        assert not t.get('wiring') and not t.get('coupling')
        # A single movement always turns its own place. In one apparatus
        # only one exposed sign spreads the movement to other places.
        moves=[];previous=list(range(len(bits)));returns=bits.copy()
        for j,r in enumerate(t['events'],len(bits)):
            b=r['before'];z=b['prepared'];i=b['motion']
            prev=previous[i]
            history=moves[max(0,prev+1-len(bits)):]
            assert z['place']==i and z['reading']==returns[prev]
            assert z['intervened']==history
            v=1-bits[i]
            for k in range(len(bits)):
                if k==i or (who[k]==who[i] and effect in (None,v)):bits[k]^=1
            assert v==r['reply']
            assert r['comparison']==dict(left=prev,right=j,moves=history,different=v!=returns[prev])
            previous[i]=j;returns.append(v)
            moves.append([i,v] if signed else i)
    assert load('scope')['controlled']['results']==[[[[14],[1],1],8192]]
    q=load('two')['point']
    assert len(q['point'])==64 and q['step17']['expectation']==q['returned']==0
    for vals,v,sources in q['point']:assert v==int(vals[0]==vals[1])
    assert [r['reply'] for r in q['prefix'][10:]]==[0,1,0,1,1,0]
    print('Independent checks of movements, actual returns and joint use.')
def check_turns(log,initial,fn):
    u=list(initial);seen=[]
    for j,row in enumerate(log,1):
        b=row['before'];i=b['turn'];f=b['prepared'];keys=f['fields']
        assert b['copy']==u and b['previous']==fn(u)
        assert all(s[0]==k and s[1]==initial[k] and s[2]==(initial[k]^u[k]) for s,k in zip(f['samples'],keys))
        assert sorted(keys)==b['held'][i]
        assert f['context']==[u[k] for k in keys]
        candidates=[(x,delta) for x,pos,v,delta in seen if i==pos and all(u[k]==v[k] for k in keys)]
        assert [x for x,d in candidates]==f['examples']
        results={d for x,d in candidates}
        assert f['expectation']==(next(iter(results)) if len(results)==1 else None)
        for op in b['steps']:
            if op[0]=='retain':
                when,ix=op[3]
                s,t=seen[when-1],seen[ix-1]
                assert s[1]==t[1]==op[1][0] and s[3]!=t[3]
                assert [k for k in range(len(u)) if s[2][k]!=t[2][k]]==[op[2]]
            elif op[0]=='try':
                index,left,right,path=op[1]
                assert index==seen[left-1][1]==seen[right-1][1]
                assert seen[left-1][-1]!=seen[right-1][-1]
                assert not any(w==op[2] and a==index for _,a,w,_ in seen)
                temp=u.copy()
                for k in op[3][:-1]:temp[k]^=1
                assert temp==op[2] and op[3][-1]==index
            else:raise AssertionError(op)
        x=u.copy();u[i]^=1
        val=fn(u);change=(val>fn(x))-(val<fn(x))
        assert row['reading']==val and row['effect']==change
        seen.append((j,i,x,change))
def totals():
    def meter(p,m):
        def look(v):
            active={p[i] for i in range(len(p)) if v[i]}
            quiet={p[i] for i in range(len(p)) if not v[i]}
            return {'any':len(active),'all':len(set(p)-quiet),'marks':sum(v),
                    'saturate':int(bool(active)),'disagree':len(active&quiet)}[m]
        return look
    facts=load('one_edit')
    for t in facts['examples']:check_turns(t['events'],t['initial'],meter(t['origin'],t['measure']))
    paths=[z['events'] for z in facts['examples'] if z['measure']=='any'][1:]
    assert paths[0][:11]==paths[1][:11]
    assert paths[0][11]['before']==paths[1][11]['before']
    assert [[x['reading'] for x in p[11:14]] for p in paths]==[[1,1,1],[2,1,2]]
    for p in paths:assert positions(v['before']['turn'] for v in p[11:14])=='BCC'
    a=load('agency');fixed=a['control']['ordinary']
    for spec in ([0,1,0,1],[0,1,1,0]):
        raw=[0]*4
        for k,ev in zip('AABBCCDDABCD'*2,fixed['events'],strict=True):
            i='ABCD'.index(k);raw[i]^=1
            assert ev['turn']==i and ev['reading']==meter(spec,'any')(raw)
        assert raw==[0]*4
    assert a['at_use'][0]['before']['prepared']['examples']==[6]
    for v in a['at_use'][0]['memory']:
        A,B,C,D=v['before']
        assert v['issued']['expectation']==(0 if A else 1-2*C)
    for t in facts['summaries']:
        assert all(set(f)<=set(k) for f,k in zip(t['held'],t['available']))
    print('Checked totals, proposals before replies, ordinary cycle and use at turn 29.')
def old():
    q=load('old_trials')
    for t in q['examples']:
        i=t['anchor'];j=next(k for k,(job,kind) in enumerate(t['layout']) if kind=='M' and job==int(t['swapped']))
        check_turns(t['events'],[0]*4,lambda v:0 if t['disabled'] else v[i]*v[j])
        reports=[int(t['orders'][trial][:2] in ('PM','MP') and t['orders'][trial][0]==kind) for trial,kind in t['layout']]
        assert reports==[r[1] for r in t['old_traces']]
        for step in t['steps']:
            req=step['use']['at']['request']
            if req!=None:assert step['use']['reply']==reports[req]
    x,y,z,bad,nothing,none=q['examples']
    assert x['events']==bad['events'] and x['did']!=bad['did']
    assert y['events']==z['events'] and y['final']['state']!=z['final']['state']
    assert [x['steps'][1]['before'],y['steps'][1]['before']]==[15,18]
    assert x['steps'][1]['use']['at']['state']=='stopped'
    assert y['steps'][1]['use']['at']['request']==z['steps'][1]['use']['at']['request']==1
    assert all(r['end']==r['actual'] for r in q['all'] if not r['swapped'])
    one,two,three,four,five=load('interrupts')['profiles']
    assert one['all_old']==five['all_old'] and one['slots']!=five['slots']
    assert one['bit']==four['bit']==five['bit']
    for w,r in one['bit']:assert r==w[2]*w[0]
    assert len(one['bit'])==16
    print('Checked the reopened comparisons, the misleading copy and all sixteen control settings.')
def criticism():
    q=load('review')
    def requests(row):return [x['judgement']['request'] for x in row['review']]
    r=q['cases']
    assert [requests(r[i]) for i in range(18,24)]==[[1,3,None],[3,1,None],[1,None],[None],[None],[None]]
    sheet=[]
    for other_m,other_p,matched in itertools.product((0,1),repeat=3):
        if matched and other_m and other_p:continue
        sheet.append(((0,other_m,0,other_p),bool(matched),not matched and bool(other_m)))
    assert len(sheet)==7
    for case in load('consequence')['cases']:
        record=case['record'];remaining=sheet.copy()
        actual=(0,case['B'],0,case['D'])
        true=case['layout'][0][0]==case['layout'][2][0]
        assert record['actual']==int(true or not case['B'])
        known={0:0,2:0}
        for step in record['log']:
            h=step['judgement']
            assert dict(h['marks'])==known
            good=lambda r:r[1] if case['claim']=='connection' else not r[2]
            assert set(h['possible'])=={0 if r[1] else 1 for r in remaining}
            values={r[2] for r in remaining}
            assert h['old']==('stopped' if values=={False} else 'continued' if values=={True} else 'open')
            if h['request'] is None:continue
            lab,pros=h['prospect']
            assert all(i not in known for i,x in pros) and h['request']==pros[0][0]
            if case['single']:assert len(pros)==1
            for_test=[r for r in remaining if all(r[0][i]==v for i,v in pros)]
            assert {good(r) for r in for_test}=={lab=='supports'}
            if case['objection_only']:assert lab=='opposes'
            j=h['request'];assert actual[j]==step['reply'];known[j]=step['reply']
            remaining=[r for r in remaining if r[0][j]==step['reply']]
        if record['reviewed']!=None:assert record['reviewed']==record['actual']
    lim=load('limits')
    assert sum(d['total'] for d in lim['partial'])==7380
    assert sum(d['partial'] for d in lim['complete'])==3276
    print('Checked the seven possible cases, requests, unavailability of answers and later consequences.')
def early_roles():
    def old_sign(o,kind):
        return int(o[0]==kind and o[2]=='Y')
    f=load('first')
    for c in f['cases']:
        oo=[c['orders'][t] for t,k in c['layout']]
        lead=[int(o[0]==k) for o,(_,k) in zip(oo,c['layout'])]
        assert lead==c['lead']
        for tr in c['conditions']:
            for step in tr['new']:
                idx=step['judgement']['request']
                if idx!=None:
                    k,task=tr['fields'][idx];o=oo[k]
                    assert step['reply']==dict(lead=lead[k],second=old_sign(o,'MMPP'[k]),
                                      participation=int('MMPP'[k] in o[:2]),visible_first=1,visible_last=0)[task]
    assert [c['conditions'][6]['new'][-1]['judgement']['state'] for c in f['cases']]==['required','withdraw','open','open']
    q=load('later_use')
    for t in q['matched']:
        b=t['steps'][0]['prepared']
        i=b['focus'];w=t['sheets'][b['live']]
        j=next(k for k,(trial,name) in enumerate(t['slots']) if name=='M' and trial==t['slots'][i][0])
        assert t['result']==w[i]*w[j]
        for r in t['steps']:
            if r['prepared']['forecast']!=None:assert r['prepared']['forecast']==t['result']
            candidates=set()
            for trial in r['possibilities']:
                word=trial['word']
                assert word==[w[i],w[trial['assignment'][i]],1]
                assert trial['expectation']==word[0]*word[1]
                candidates.add(trial['expectation'])
            assert (len(candidates)==1)==(r['prepared']['forecast']!=None)
    paths=q['apply']['further']
    for x in paths['actual']:
        a,b,c,d=x['values'];assert x['earlier']['forecast']==a*c==x['actual']
    assert all(x['earlier']['forecast']==None for x in paths['without read'])
    assert paths['actual']==paths['given passively']
    print('Checked the independent role indications and reuse on fresh expressions.')
def small():
    three=load('three')
    for row in three['prospects']:
        possible={(0,1,0)}
        if row['lead']!=1:possible.add((0,1,1))
        if row['n']==3:possible.add((0,1,2))
        if row['n']==1:possible.clear()
        assert {tuple(g) for g in row['fits']}==possible
    for x in three['use']:
        v=x['new'];b=x['before']
        assert b['as formed']['expectation']==v['C']*v['A']==x['actual']
        assert b['substitute']['expectation']==v['C']*v['B']
        assert b['interrupted']['expectation']==None
    pending=load('pending')
    assert sum(row['counts']['courses'] for row in pending['all'])==6234
    assert pending['first']['permitted']==[[0,0,0,1],[0,1,1,0]]
    assert [t['used']['expectation'] for t in pending['control']['after']]==[1,None,1]
    d=load('delivery')
    for seq,n,prior,_,results in d['orders']:
        early=seq.index('F')<seq.index('C')
        single=seq.index('C')<seq.index('F')<seq.index('D')
        if prior and early:assert set(results.values())=={'inconsistent'}
        else:
            assert results['AC']==('same' if n==2 and prior and single else 'open')
            assert results['AF']==('same' if n==2 else 'open')
    assert len(d['orders'])==480
    print('Checked the three records, the change of coverage, and anonymous arrival schedules.')
def shared():
    q=load('original_scope')
    # Shorthand here is P activity, M activity, P first, pair PM.
    kinds=[(1,0,1,1),(0,1,0,1),(0,0,1,0),(0,0,0,0)]
    for r in q['rows']:
        results=set()
        for a,b in itertools.product(kinds,repeat=2):
            if r['fixed'] and a[-1]!=b[-1]:continue
            if a[1]:continue
            if 'B' in r['delivered'] and not b[1]:continue
            for ix,src in enumerate([a,b]):
                if src[0]:continue
                if 'F' in r['delivered']:
                    if r['attach'] and not src[2]:continue
                    if not (a[2] or b[2]):continue
                results.add((not ix,bool(src[-1])))
        got={(v['mapping']['A']==v['mapping']['C'],v['continued']) for v in r['possible']}
        assert got==results
    assert all(e['answer']!=[True] for e in q['shared'])
    print('Checked the original restriction and the changed premise.')
def replay():
    for k in designs:
        r=subprocess.run([sys.executable,'-ISB',str(here/(k+'.py'))],cwd=here,check=True,stdout=subprocess.PIPE)
        saved=(here/(k+'.json')).read_bytes()
        if r.stdout!=saved:
            raise ValueError('Different bytes for '+k)
        print('Reproduced '+k+'.json  '+str(len(saved))+' bytes',flush=True)
if __name__=='__main__':
    for check in (proof,movement,totals,old,criticism,early_roles,small,shared):check()
    if '--replay' in sys.argv[1:]:replay()

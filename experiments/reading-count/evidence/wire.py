"""Test the two older responses, the surviving information, and what a timing fact can settle."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
import json,sys
if not __debug__:raise SystemExit('Enable assertions.')
base=Path(__file__).resolve().parent
source=base/'earlier/wire'
sys.path.insert(0, str(base))
from prior_inputs import check_inputs
check_inputs()
assert sha256((base/'Before-the-pulse.txt').read_bytes()).hexdigest()=='265ffeb46a8a4d0f52afa7f2f2aea9bfaf80141118987fb63c1d8025aa91ff40'
assert sha256((base/'Before-the-clock.txt').read_bytes()).hexdigest()=='bbc0d39f499644113f5fbff5fa16fd59558e175201ea37b9ad1a338c81620490'
traces=[json.loads(r) for r in (source/'one-wire.jsonl').read_bytes().splitlines()]
late=[json.loads(r) for r in (source/'timing.jsonl').read_bytes().splitlines()]
sys.path.insert(0,str(source))
from stream import Pickup
from sense import PulseFile
from apparatus import SETTINGS,wire
def seq(vals):return ''.join(str(int(v)) for v in vals)
def plain(v):return json.loads(json.dumps(v))
def run(xs):
    file=PulseFile(1)
    receptor=Pickup()
    raw=[]; out=[]; states=[]; levels=[]
    for x in xs:
        file.step(x)
        states.append(plain(vars(file)))
        levels.append(file.states[0])
        out.append(receptor.sample(x))
        raw.append(deepcopy(receptor))
    return dict(sampled=list(map(str,xs)),level=seq(levels),pulses=seq(out),
        ready=seq(c.ready for c in raw)),states,raw
def match(r,s):
    item,states,pickups=r
    for i,(a,b) in enumerate(zip(s["pickup"]["calls"],s["pulse"]["calls"],strict=True)):
        v=pickups[i]
        assert a['input']==b['input']==[item['sampled'][i]]
        assert a['returned']==int(item['pulses'][i])
        assert a['state']=={k:getattr(v,k) for k in v.__slots__}
        assert b['state']==states[i] and b['returned']==None
def ordinary():
    bank={}
    for r in traces:
        plan=r['plan']
        p=plan['phase']; name=plan['case']
        relevant=[[t,x] for t,_,x in wire(name,prime=plan['primed']) if t%4==p]
        assert relevant==plan['calls']
        v=run([F(x) for t,x in relevant])
        match(v,r)
        if plan['primed']:bank[p,name]=v
    assert len(bank)==4*len(SETTINGS)
    for p in range(4):
        for n,d in [('open with bright','open path'),('lost command','rest'),('rest with bright','rest')]:
            assert bank[p,n][0]==bank[p,d][0]
    return bank
cases={'rest':'rest','failed':'open path','dark':'fresh dark','bright':'fresh bright'}
def brief(z):return z['level'][3:]+'/'+z['pulses'][3:]
def conclusions(bank):
    records={}; combined=defaultdict(dict); contrasts={}
    for p in range(4):
        local=records[p]={n:bank[p,c][0] for n,c in cases.items()}
        groups=defaultdict(list)
        for n,d in local.items():groups[brief(d)].append(n)
        for k,g in groups.items():combined[k][p]=sorted(g)
        contrasts[p]={}
        for field in ('level','pulses','ready','joint','sampled'):
            def val(n):
                return local[n][field] if field!='joint' else brief(local[n])
            contrasts[p][field]=[[n,m] for n,m in combinations(cases,2) if val(n)==val(m)]
    conflicts={k:[list(v) for v in combinations(d,2) if d[v[0]]!=d[v[1]]]
               for k,d in combined.items()}
    def works(rows,code):
        return all(code[p]!=code[q] for p,q in rows)
    allpairs=sum(conflicts.values(),[])
    solutions={n:[seq(a) for a in product(range(n),repeat=4) if works(allpairs,a)]
               for n in (1,2,3)}
    options={k:[q for q,test in [('none','0000'),('last','0001'),('late_half','0011')]
                if works(v,test)] for k,v in conflicts.items()}
    return dict(runs=records,unseparated=contrasts,by_signature=combined,
          conflicting_offsets=conflicts,valid_fixed_codes=solutions,
          sufficient_questions_for_this_record=options)
def probe(bank):
    results=[]
    for p,pos in [(2,5),(3,4),(3,5)]:
        a,b=[bank[p,k] for k in ('fresh dark','open path')]
        z=F(a[0]['sampled'][-1])
        assert z==F(b[0]['sampled'][-1]) and z>=5
        out=dict(offset=p,time=-12+p+4*pos,states_to_date_agree=a[1][:pos+1]==b[1][:pos+1],
                pulses_to_date_agree=a[0]['pulses'][:pos+1]==b[0]['pulses'][:pos+1],trials={})
        for name,t,u in [('dark',a,b),('failed',b,a)]:
            contents={}
            for swap in (False,True):
                for test,inputs in [('ordinary',list(map(F,t[0]['sampled'][pos+1:]))),
                                ('rise_now',[z]),('wait',[F(4)]),('recover_then_rise',[F(3),z])]:
                    obj=deepcopy(t[2][pos])
                    if swap:obj.ready=u[2][pos].ready
                    before=obj.ready
                    response=seq(obj.sample(x) for x in inputs)
                    contents[('exchange_' if swap else '')+test]=dict(
                        start=before,inputs=list(map(str,inputs)),result=response,end=obj.ready)
                    if not swap and test=='ordinary':
                        assert response==t[0]['pulses'][pos+1:]
            out['trials'][name]=contents
        results.append(out)
    return results
def delay():
    result=[]
    for p in range(4):
        def info(r):
            sampled=[F(x) for t,_,x in r['physical_steps'] if t%4==p]
            v=run(sampled)
            match(v,r['observations'][p])
            return v[0]
        states=[info(r) for r in late]
        d={name:[] for name in ('sampled','level','pulses','ready','joint')}
        for i,s in enumerate(states[1:],1):
            assert i==late[i]['drive_time']
            for key in d:
                same=brief(s)==brief(states[0]) if key=='joint' else s[key]==states[0][key]
                if same:d[key].append(i)
        result.append(dict(offset=p,writes_indistinguishable_from_failure=d))
    return result
if __name__=='__main__':
    bank=ordinary()
    print(json.dumps(dict(interpretations=conclusions(bank),interruptions=probe(bank),
                          timing=delay()),sort_keys=True,indent=2))

"""Examiner-only checks. The recipient has no list of possible arrangements."""
from pathlib import Path
import sys,itertools
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from three import original,kinds,complete,groupings,possible_orders,pairs,told,opened,sha,dump
from comparing_pending import ComparePending
plan=sha('Before-comparing-pending-records.txt')
assert plan=='8be505c3bd709561f7851329be343411eda1073ec15962e65957884c2123c265'
def all_types(prior):
    lookup={}
    for x in itertools.product('PM',(0,1),(None,0,1)):
        v=tuple(sorted(possible_orders(x,prior)))
        if v:lookup.setdefault(v,x)
    return lookup
def verify(prior):
    types=all_types(prior)
    assert all(len(g)==1 or 'YPM' in g for g in types)
    checks=Counter()
    for multiplicity in range(1,len(types)+1):
        for subset in itertools.combinations(types,multiplicity):
            together=bool(set.intersection(*map(set,subset)))
            each=all(set(a)&set(b) for a,b in itertools.combinations(subset,2))
            assert together==each
            checks['subsets']+=1
    for size in range(1,5):
        for v in itertools.product(types,repeat=size):
            f=ComparePending(2)
            for k,poss in enumerate(v):f.admit(k,poss)
            result=f.current()
            fits=list(groupings([types[k] for k in v],2,prior))
            checks['courses']+=1
            assert result['problem']==(not fits)
            if not fits:continue
            joined=pairs(result['same'])
            different={tuple(sorted(p)) for p in result['apart']}
            for i,j in itertools.combinations(range(len(v)),2):
                assert ((i,j) in joined)==all(z[i]==z[j] for z in fits)
                assert ((i,j) in different)==all(z[i]!=z[j] for z in fits)
    return dict(prior=prior,counts=checks,types=tuple(types))
def missed():
    seq=(('P',0,None),('P',0,0),('P',0,0),('P',0,1))
    prior=told(opened(2),seq)
    f=ComparePending(2)
    trace=[]
    for i,k in enumerate(seq):
        f.admit(i,possible_orders(k,True));trace.append(f.current())
    assert pairs(trace[-1]['same'])=={(1,2)}
    return dict(given=seq,earlier=prior.current(),permitted=list(groupings(seq,2)),new=trace)
def interrupt():
    f=ComparePending(2)
    observations=[]
    for k in 'ABC':
        f.admit(k,possible_orders((kinds[k],original[k],None),True));observations.append(f.current())
    f.admit('C',possible_orders(('P',0,1),True))
    trials=[]
    for n in (2,3,2):
        f.bound=n
        now=f.current()
        late=complete(now['same'],kinds,{'A':1,'B':0,'C':1},'C')
        trials.append(dict(available=now,used=late))
    assert trials[0]==trials[2] and trials[0]['available']['edges']==trials[1]['available']['edges']
    assert [t['used']['expectation'] for t in trials]==[1,None,1]
    return dict(earlier=observations,after=trials)
def failure():
    # An isolated possibility X cannot share with any of the others.
    # Each pair of the other three fits, yet all three cannot share.
    records=[('X',),('a','b'),('b','c'),('a','c')]
    f=ComparePending(2)
    for k,v in enumerate(records):f.admit(k,v)
    result=f.current()
    assert not result['problem']
    for assignment in itertools.product(range(2),repeat=len(records)):
        assert any(not set.intersection(*(set(records[k]) for k,i in enumerate(assignment) if i==v)) for v in set(assignment))
    return dict(possibilities=records,receives=result,no_joint_fit=True)
def main():
    print(dump(dict(plan=plan,all=[verify(k) for k in (False,True)],failure=failure(),
                    first=missed(),control=interrupt())))
if __name__=='__main__':main()

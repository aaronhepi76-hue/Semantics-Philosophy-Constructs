"""Independent checks for the three-fragment study."""
import sys,itertools
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fragments import File,complete
from role import allowed,indications
from early import compare
from returns import dump,sha
plan=sha('Before-three-records.txt')
assert plan=='18c1758a3cd6ed2d36942093518ddab00e2e06a07968d9b176a1a08ae8a32988'
kinds={'A':'M','B':'M','C':'P'}
original={'A':0,'B':1,'C':0}
def opened(n,prior=True):
    f=File(prior)
    for _ in range(n):f.opening()
    return f
def episode(n=2,seq='ABC',lead=1,prior=True,change=None,extra=''):
    f=opened(n,prior)
    elapsed=[]
    old=dict(original)
    if change:old[change]^=1
    for k in seq:
        f.see(k,kinds[k],second=old[k])
        elapsed.append((k,old[k],f.current()))
    for j,k in enumerate(extra):
        f.see(k+str(j),kinds[k],second=old[k])
        elapsed.append((k+str(j),old[k],f.current()))
    if lead is not None and 'C' in seq:
        f.see('C','P',lead=lead)
        elapsed.append(('C first',lead,f.current()))
    return dict(n=n,order=seq,prior=prior,lead=lead,changed=change,added=extra,
                      steps=elapsed,issued=f.release())
def transfer():
    main=episode()
    original=main['issued']
    alternatives={'as formed':original,'interrupted':(('A',),('B',),('C',)),
        'without later sign':episode(lead=None)['issued'],'restore':original,
        'substitute':(('A',),('B','C')),'possible extra trial':episode(3)['issued']}
    cases=[]
    for bits in itertools.product((0,1),repeat=3):
        new=dict(zip('ABC',bits))
        before={k:complete(v,kinds,new,'C') for k,v in alternatives.items()}
        # On these materials A and C were issued by PYM.
        third=int(len(compare('PYM',(new['C'],new['A'],1)))==3)
        assert before['as formed']==before['restore'] and before['as formed']['expectation']==third
        cases.append(dict(new=new,before=before,actual=third))
    return cases
def possible_orders(facts,prior):
    kind,high,first=facts
    return {o for o in allowed(prior) if indications(o,kind)['second']==high and
            (first is None or indications(o,kind)['lead']==first)}
def groupings(seq,bound,prior=True):
    # Only the investigator assigns all positions, including possible
    # duplicate deliveries. Ignore permutations of the source names.
    legal=[possible_orders(x,prior) for x in seq]
    for ids in itertools.product(range(bound),repeat=len(seq)):
        if ids[0]!=0 or any(ids[i]>1+max(ids[:i]) for i in range(1,len(ids))):continue
        if all(set.intersection(*(legal[j] for j,v in enumerate(ids) if v==k)) for k in set(ids)):
            yield ids
def pairs(groups):
    return {tuple(sorted(p)) for group in groups for p in itertools.combinations(group,2)}
def told(f,seq):
    for i,(kind,h,l) in enumerate(seq):
        info=dict(second=h)
        if l is not None:info['lead']=l
        f.see(i,kind,**info)
    return f
def check():
    # Collapse fragments that give exactly the same local possibilities.
    results=[]
    for prior in (False,True):
        options={}
        for x in itertools.product('PM',(0,1),(None,0,1)):
            allowed_here=tuple(sorted(possible_orders(x,prior)))
            if allowed_here:options.setdefault(allowed_here,x)
        for n in (1,2,3):
            counts=Counter();lost=None
            for size in range(1,5):
                for seq in itertools.product(options.values(),repeat=size):
                    possible=list(groupings(seq,n,prior))
                    f=told(opened(n,prior),seq)
                    counts['courses']+=1
                    if not possible:
                        counts['inconsistent']+=1
                        if not f.inconsistent:counts['did not detect empty set']+=1
                        continue
                    assert not f.inconsistent
                    linked=pairs(f.release())
                    separate={tuple(sorted((x,y))) for a,b in itertools.combinations(f.groups,2) for x in a for y in b}
                    forced={(i,j) for i,j in itertools.combinations(range(size),2) if all(r[i]==r[j] for r in possible)}
                    excluded={(i,j) for i,j in itertools.combinations(range(size),2) if all(r[i]!=r[j] for r in possible)}
                    assert linked<=forced and separate<=excluded
                    if linked!=forced:
                        counts['missed a forced grouping']+=1
                        if lost is None:lost=dict(seq=seq,possibilities=possible,current=f.current(),forced=sorted(forced))
                    if separate!=excluded:counts['did not file every separation']+=1
            results.append(dict(prior=prior,bound=n,types=len(options),counts=counts,example=lost))
    return results
def scope():
    out=[]
    for prior,n,l in itertools.product((True,False),(1,2,3),(None,0,1)):
        seq=(('M',0,None),('M',1,None),('P',0,l))
        out.append(dict(prior=prior,n=n,lead=l,fits=list(groupings(seq,n,prior))))
    return out
def main():
    selected=[episode(n,''.join(seq),pos,prior) for seq in itertools.permutations('ABC')
          for n,pos,prior in itertools.product((1,2,3),(None,0,1),(True,False))]
    assert all(pairs(t['issued'])=={('A','C')} for t in selected if t['n']==2 and t['lead']==1)
    variants=[episode(change=k) for k in 'ABC']+[episode(extra=k) for k in ['A','B','C','ABC']]
    variants+=[episode(seq=k) for k in ['AB','BC','AC']]
    truth=[dict(original=('PYM','MPY'),sources=(0,1,0)),dict(original=('PYM','MPY','PYM'),sources=(0,1,2))]
    for t in truth:
        o=[t['original'][i] for i in t['sources']]
        proof=[indications(v,field) for v,field in zip(o,'MMP')]
        assert [p['second'] for p in proof]==[0,1,0] and proof[2]['lead']==1
        t['delivered']=episode()
        t['actual_same']=t['sources'][0]==t['sources'][2]
    print(dump(dict(plan=plan,main=episode(),orders=selected,changes=variants,truth=truth,
                prospects=scope(),use=transfer(),checks=check())))
if __name__=='__main__':main()

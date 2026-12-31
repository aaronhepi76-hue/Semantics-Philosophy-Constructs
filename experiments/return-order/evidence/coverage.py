"""Finite checks of visits, timings, opposite shifts and delivery interventions."""
from collections import Counter
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selection import phases,event,film,build,exact_count


def check():
    cases=Counter()
    rows=[]
    rounding=[]
    for n in list(range(16,26))+[26,31,32,36,37,38,53,64]:
        d=n+11
        times=list(range(1,2*d+1)) if n<=25 else sorted(set(
            (1,2,3,d-7,d-6,d-5,d-2,d-1,d,2*d,4*d+1)))
        counts=Counter()
        for k in times:
            results=[]
            for grid in (False,True):
                t=build(n,grid)
                p=phases(t,k,film(n)[0])
                if n<=25:
                    for side in (True,False):
                        number,drive,groups=event(t,k,side,verify=True)
                        counts.update(groups)
                        cases['cuts']+=1
                        cases['ordinary_continuation_cases']+=1
                else:
                    number,drive,groups=event(t,k,False,verify=k in (1,d))
                    counts.update(groups)
                    cases['cuts']+=int(k in (1,d))
                    cases['ordinary_continuation_cases']+=1
                if k>=d-1:
                    assert number+2==exact_count(t,k+d-2)
                results.append([[(x.bit_count(),r) for x,r in p],number])
            if results[0]!=results[1]:
                rounding.append([n,k,*results])
        rows.append(dict(n=n,delays=len(times),third_visit_counts=dict(counts)))
    for grid in (False,True):
        t=build(16,grid)
        for k in (1,12,24,26,27,235):
            a=[]
            for i in range(16):
                for sign in (-1,1):
                    for side in (False,True):
                        blocks,drive,groups=event(t,k,side,i,sign)
                        a.append((blocks,drive))
                        cases['oriented_cases_with_phase']+=1
            assert len(set(a))==1
    long=[]
    for n in (16,17,25,37):
        for grid in (False,True):
            t=build(n,grid)
            for k in (10000,10000+t.d-2,10**9,10**30):
                groups=phases(t,k,film(n)[0])
                blocks=sum(r for _,r in groups)
                assert blocks==exact_count(t,k)
                assert exact_count(t,k+n+9)==blocks+2
                if k<10**9:
                    assert event(t,k,True,verify=(n==16 and not grid))[0]==blocks
                    cases['long_direct_continuations']+=1
                long.append([n,grid,k,2*blocks])
    return dict(cases=dict(cases),rows=rows,rounding_differences=rounding,
                two_contact_time=long)


if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))

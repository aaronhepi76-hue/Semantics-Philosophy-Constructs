"""Separate a disturbance on one piece from one at one setting."""
from pathlib import Path
from hashlib import sha256
from itertools import permutations
from collections import Counter
import json,sys
HERE=Path(__file__).resolve().parent
if not __debug__: raise SystemExit("Run with assertions.")
assert sha256((HERE/"Before-the-two-groups.txt").read_bytes()).hexdigest()==(
    "57758a8aac03826e9727435db448b108083d907ad8f188e762dd23f9a0df530c")
sys.path.insert(0,str(HERE))
from later import run,world

def study():
    events=run("copied")[0]
    n=len(events)
    P=[None]+[e["piece"] for e in events]
    K=[None]+[e["setting"] for e in events]
    V=[None]+[e["value"] for e in events]
    assert (P[14],K[14],V[14])==(3,1,1)
    seq=range(1,n+1)
    form=list(zip(*world))
    # A bit marks a disagreement with a fixed underlying source at this arrival.
    hits=[[sum(1<<i for i in seq if K[i]==k and form[c][P[i]-1]!=V[i])
           for c in range(9)] for k in range(9)]
    count=Counter()
    sample={}
    for alloc in permutations(range(9)):
        err=0
        for k,c in enumerate(alloc):
            err|=hits[k][c]
        key=(form[alloc[1]][2],err)
        count[key]+=1
        sample.setdefault(key,alloc)
    assert sum(count.values())==362880
    durations=Counter()
    example={}
    for (bit,err),num in count.items():
        # A description remains admissible up to its first counterexample.
        bad=tuple(i for i in seq if (err>>i)&1)
        end=n+1
        second=bad[1] if len(bad)>1 else end
        third=bad[2] if len(bad)>2 else end
        ignore=bad[0] if bad else end
        pstop=next((i for i in bad[1:] if P[i]!=P[bad[0]]),end)
        kstop=next((i for i in bad[1:] if K[i]!=K[bad[0]]),end)
        def add(kind,start,stop,where):
            if start>=stop: return
            k=(kind,start,stop,where,bit)
            durations[k]+=num
            example.setdefault(k,(sample[bit,err],bad))
        add("piece",1,ignore,None)
        add("setting",1,ignore,None)
        add("one",1,ignore,None)
        if bad:
            add("piece",ignore,pstop,P[ignore])
            add("setting",ignore,kstop,K[ignore])
            add("one",ignore,second,ignore)
        add("two",1,third,None)
    witnesses={}
    rows=[]
    for t in seq:
        rec={"after":t}
        for mode in ("piece","setting","one","two"):
            slots=[k for k in durations if k[0]==mode and k[1]<=t<k[2]]
            assert slots
            d={}
            for v in [0,1]:
                q=[k for k in slots if k[4]==v]
                if not q: continue
                best=min(q,key=lambda k:(sum(i<=t for i in example[k][1]),example[k][0]))
                perm,bad=example[best]
                earlier=[i for i in bad if i<=t]
                name="".join(map(str,perm))
                witnesses[name]=dict(map=perm,mismatches=bad)
                d[str(v)]=dict(ways=sum(durations[k] for k in q),witness=name,
                     mismatches=earlier)
                if mode!="two":
                    d[str(v)].update(no_mismatch=any(k[3] is None for k in q),
                      possible_locations=sorted({k[3] for k in q if k[3] is not None}))
            rec[mode]=d
        rows.append(rec)
    first={m:next((r["after"] for r in rows if list(r[m])==["0"]),None)
           for m in ("piece","setting","one","two")}
    return dict(ordinary_R_on_piece_three_first_forced_low=first,rows=rows,
                witnesses=witnesses)
if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))

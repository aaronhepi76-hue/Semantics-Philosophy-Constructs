"""Count complete reduced states and replies. The state reduction is an examiner edit."""
from collections import defaultdict
from math import comb
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from histories import films,bits
from keep_links import reduce_state,outputs,decode
from triple import targets
from twelve import build


def check(n):
    t=build(n,True)
    kept=defaultdict(set)
    replies=set()
    representatives={}
    grouped={}
    seen=set()
    for a,b,steps in films(n,3):
        assert (a,b) not in seen
        seen.add((a,b))
        full=t.sequence(t.initial,t.prefix(a,b))[-1]
        first=reduce_state(t,full,False)
        assert decode(t,first)==(a,b)
        reduced=reduce_state(t,full,True)
        desired=(0,)+tuple(targets(n,steps,j) for j in range(n))
        if reduced not in representatives:
            assert tuple(outputs(t,full))==tuple(outputs(t,reduced))==desired
            representatives[reduced]=desired
        assert representatives[reduced]==desired
        kept[b].add(reduced)
        replies.add(desired)
        if n==7:
            grouped[a,b]=(reduced,desired,steps)
    assert len(kept)==comb(n,3)
    kinds=[0,0,0]
    for b,states in kept.items():
        adjacent=sum((b>>i & 1) and (b>>((i+1)%n) & 1) for i in range(n))
        assert len(states)==(1,3,6)[adjacent]
        kinds[adjacent]+=1
    assert kinds[1:]==[n*(n-4),n]
    assert sum(map(len,kept.values()))==len(representatives)==comb(n,3)+2*n*(n-4)+5*n
    assert len(replies)==2*n+1
    for j in range(n):
        assert len({tuple(r>>j & 1 for r in reply) for reply in replies})==4
    if n==7:
        x,y=grouped[bits((6,0,3)),19],grouped[bits((1,2,3)),19]
        assert x[0]==y[0] and x[1]==y[1]==(0,2,1,0,0,0,0,0)
        assert x[2][0]==x[2][1]==1 and y[2][0]==y[2][1]==-1
        p,q=grouped[67,7],grouped[14,7]
        assert p[0]!=q[0] and p[1]==q[1]
    return dict(n=n,films=len(seen),reduced_states=len(representatives),whole_replies=len(replies),
                one_recipient=4,classes_by_number_of_final_gaps=kinds)


if __name__ == '__main__':
    print(json.dumps([check(n) for n in range(7,14)],indent=2,sort_keys=True))

"""Compare the realised drives against a separate computation from prior pulse sets."""
from collections import Counter
import sys
from pathlib import Path
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from passage_reference import film_trace,marked_trace
from passage import film,build,prepare
from shift import through,cut


def verify(t,state,count,reference,totals):
    totals['series']+=1
    for (before,after,test),(activated,drives) in zip(
            through(t,state,3,count),reference,strict=True):
        assert activated==t.active(after)
        assert drives=={site:t.amount(before,site) for site in test}
        totals['compared_contacts']+=1
        totals['intermediate_drives']+=len(test)


def comparisons():
    totals=Counter()
    n=16
    for grid in (False,True):
        t=build(n,grid)
        for k,i,sign,blocks in [(1,1,1,24),(1,3,-1,24),(20,1,1,24),
                                (21,1,1,24),(25,0,-1,25),(26,1,1,15),
                                (27,1,1,27),(414,1,1,42)]:
            role,a,b=film(n,i,sign)
            states=film_trace(n,grid,a,b,k,blocks)
            verify(t,cut(t,a,b,k,False),blocks,states,totals)
    t=build(n,False)
    for m in [[],[1],[3],[1,3],[0,1]]:
        states=marked_trace(n,2,m,17)
        verify(t,prepare(t,2,m),17,states,totals)
    return dict(totals)


if __name__=='__main__':
    print(json.dumps(comparisons(),sort_keys=True))

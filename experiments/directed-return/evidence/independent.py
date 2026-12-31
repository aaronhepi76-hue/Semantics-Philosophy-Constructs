"""Compare every delivered pulse and every intermediate drive at the same visits."""
import sys
import json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fractions_check import trace
from selection import film,build,phases
from shift import cut,through


def check():
    series=0
    visits=0
    readings=0
    for grid in (False,True):
        for n,k,i,sign in ((16,0,1,1),(16,1,1,1),(16,1,3,-1),(16,21,1,-1),
                           (16,26,0,1),(16,27,15,-1),(17,33,7,1),(25,35,1,1)):
            t=build(n,grid)
            role,a,b=film(n,i,sign)
            blocks=sum(j for _,j in phases(t,k,role))
            for side in ((False,True) if k else (False,)):
                initial=cut(t,a,b,k,side)
                for r in ((2,3) if k else (2,)):
                    length=blocks+(r==2)
                    other=trace(n,grid,a,b,k,side,r,length)
                    series+=1
                    for (before,after,mid),(expected,drives) in zip(through(t,initial,r,length),other,strict=True):
                        assert t.active(after)==expected
                        assert {v:t.amount(before,v) for v in mid}==drives
                        visits+=1
                        readings+=len(mid)
    return dict(series=series,visits=visits,checked_drives=readings)


if __name__=='__main__':
    print(json.dumps(check(),sort_keys=True))

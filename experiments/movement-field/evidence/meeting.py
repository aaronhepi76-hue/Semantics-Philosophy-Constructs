"""Follow-up on the time of recovery, release redundancy and cue dependence."""
from pathlib import Path
import sys
import json
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ring import on, signal, change, sites, films, ordinary, State
from around import visits
from interrupt import resume
from physical import stages
from history import complete, observe


def check(n):
    H,B,C,L,Y=sites(n)
    names=('cleared','rest','use')
    seen={k:Counter() for k in names}
    opposed=0
    for film in films(n):
        a,b,c,d=film
        t=ordinary(n,film)
        for k in names:
            seen[k][t[k]]+=1
        if (d-c)%n == (b-a)%n:
            continue
        at=f'visit{len(visits(t))+1}'
        h=t|resume(n,t,at,miss=(at,H,d))
        assert set(on(h['read'])) == {c,d}
        for j in (c,d):
            p=resume(n,h,'relay',miss=('relay',j,C))
            assert all(h[k]==v for k,v in p.items())
        assert signal(State(1<<d,h['read'].loads),C) > signal(State(1<<c,h['read'].loads),C)>0
        p=resume(n,h,'cue',edit=('cue',(c,C,-1)))
        assert on(p['read']) == (d,)
        assert all(on(h[k])==on(v) for k,v in p.items() if k!='read')
        opposed+=1
    total=4*n*(n-3)
    assert len(seen['cleared'])==total
    for k in ('rest','use'):
        assert len(seen[k])==total-6*(n==6)
        assert max(seen[k].values())==1+(n==6)
    return dict(n=n,opposed_with_substitutable_deliveries=opposed,
                **{k:len(v) for k,v in seen.items()})


def reunion():
    for i in range(6):
        films=[tuple((v+i)%6 for v in f) for f in ((0,1,4,5),(2,1,4,3))]
        l,r=(ordinary(6,f) for f in films)
        tail=list(l)[list(l).index('visit4'):]
        assert l['cleared']!=r['cleared']
        assert all(l[f'visit{j}'].loads!=r[f'visit{j}'].loads for j in (1,2))
        assert l['visit3'].loads==r['visit3'].loads and l['visit3']!=r['visit3']
        assert all(l[k]==r[k] for k in tail)
        x,y=(list(stages(6,f)) for f in films)
        assert x[9][1]==y[9][1] and x[9]!=y[9] and x[10:]==y[10:]
    return dict(films=['0145','2143'],paths=[[1,2,3,4],[1,0,5,4]],
                rotations=6,table=3,state=4)


def cues():
    rows=[]
    for n in range(5,17):
        a,b=(complete(n,(0,1,1,2),s) for s in 'AB')
        assert ''.join(b)=='ABA-'
        assert ''.join(a)==('BABA' if n>=9 else 'BAB-')
        rows.append([n,''.join(a),''.join(b)])
    for r,d in [(53,0),(53,2),(54,0)]:
        word=(0,0)+(2,1)*r+(None,)*d
        assert observe(102,word,'A')==(3,'-')
    return dict(repeat_at_1_n_A_B=rows,cue_A_size102_first_loss=3)


if __name__=='__main__':
    print(json.dumps(dict(rows=[check(n) for n in range(5,13)],
                          merger=reunion(),cues=cues()),indent=2))

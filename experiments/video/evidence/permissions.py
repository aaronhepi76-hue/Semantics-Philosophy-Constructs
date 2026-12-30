"""Clarifications after review of a782f9d.

The earlier runs already found the competing down-left path with a changed X.
The first five-image counterexample and x-coordinate check have been seen by
hand and replayed. Freeze those corrections. As a further check enumerate
every support through size three on the unchanged movies and verify that
the q options on the positive probe are up, left, still and right under
three velocities. Check the need to store, or apply, earlier viability.
"""
from pathlib import Path
from itertools import combinations
import sys, json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import contact as c
import neighbor as n


def supports(x, cap):
    viable = []
    sites = c.sites(c.M)
    for size in range(1,cap+1):
        for h in combinations(c.V,size):
            maximal = tuple((v,sum(c.bit(s) for s in sites if
                               x & c.bit(c.step(s,v,-1)) and
                               c.Y & c.bit(c.step(s,v,1)))) for v in h)
            if (all(mask for v,mask in maximal)
                    and [c.image(maximal,t) for t in range(3)] == [x,c.M,c.Y]
                    and c.sample(maximal,c.z)):
                viable.append(maximal)
    return viable


def movement(x):
    paths = [(s,v) for s in c.sites(c.M) for v in c.V
             if c.bit(c.step(s,v)) & c.Y and c.step(s,v,2)==c.z]
    assert set(paths)=={(c.p,c.N),(c.p,c.D)}
    assert [(s,v) for s,v in paths if c.bit(c.step(s,v,-1)) & x] == [(c.p,c.N)]
    assert c.step(c.p,c.D,-1)==(1,3)
    a,b = supports(x,2), supports(x,3)
    expected,extra = (c.L,c.R) if x==c.P else (c.R,c.L)
    assert len(a)==1 and c.at(a[0],c.q)=={expected}
    assert all(c.N in c.at(h,c.p) for h in b)
    dirs = sorted({v for h in b for v in c.at(h,c.q)})
    assert set(dirs)=={c.L,c.R,c.U,(0,0)}
    plus = a[0]+((extra,c.bit(c.q)),)
    film = [c.image(a[0],t) for t in range(5)]
    assert [c.image(plus,t) for t in range(5)] == film
    assert c.at(plus,c.q)=={expected,extra}
    return dict(visible_rays_MY=paths, possible_given_X=[c.N],
                allowed_at_q_two=[expected], allowed_at_q_three=dirs,
                two=c.describe(a[0]), add_at_q=extra,
                identical_views=[f'{m:04x}' for m in film])


def viability():
    rows=[]
    h=(3,5)
    for x in [15,31]:
        local=n.resolve(n.prefix(x,x,x))
        sources=[n.contributions(s,part,1) for s,part in enumerate(local)]
        t=f=0
        for a,b,bad,r in sources:
            t|=a.get(h,0)
            f|=b.get(h,0)
        active=any(case.h==h for case in n.prepare(x,x,x).at[0])
        assert (t,f)==(15,15) and active==(x==15)
        assert sorted(sources[1][3][h])==[(3,0),(3,2)]
        assert any(h in src[2] for src in sources)==(not active)
        rows.append(dict(three_views=f"{x:04x}", provisional_T=t,
                         provisional_F=f, active=active, mark_paths=sources[1][3][h]))
    return rows


print(json.dumps(dict(starts={f'{x:04x}':movement(x) for x in (c.P,c.Q)},
                      viability=viability()),indent=2,sort_keys=True))

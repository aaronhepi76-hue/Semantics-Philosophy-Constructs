"""Compare no film, a changed film and a single suppressed visual arrival."""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hold import prefix, follow, induction, read
from histories import bits
from twelve import build


def visible(t, phases):
    return [[i for i,v in enumerate(t.V) if t.lit(z,v)] for z in phases]


def blank(n,rounded):
    t = build(n,rounded)
    imposed = t.visit(t.initial,('V0','V1'),())
    ss = follow(t,imposed,6)
    assert [t.visible(z) for z in ss] == [3]*5+[0]*2
    for j,z in enumerate(ss[:5],1):
        assert t.amount(z,'V0')==t.amount(z,'V1')==4-j+j*t.t
    assert read(t,ss[3]) and not read(t,ss[5])
    one=t.visit(t.initial,('V0',),())
    induction(t,one,0)
    assert read(t,follow(t,one,3)[3])
    assert not read(t,follow(t,t.visit(one,(),()),3)[3])
    return dict(n=n,rounded=rounded,forced_pair=visible(t,ss),single=visible(t,follow(t,one,4)))


def earlier(rounded):
    t=build(21,rounded)
    state = prefix(t,3,bits((20,2)))[-1]
    assert not state.pulses
    assert t.gain(state,'V20','V0')==F(1,4)
    imposed=t.visit(state,('V20','V0'),())
    ss=follow(t,imposed,9)
    for j,z in enumerate(ss[:4],1):
        for x,g in (('V20',4),('V0',5)):
            assert t.amount(z,x)==F(15,4)-j+F(g+j,32)
    assert visible(t,ss)==[[0,20]]*4+[[0],[1],[0,2],[1],[0,2],[1]]
    induction(t,ss[5],1)
    return dict(rounded=rounded,after_pair=visible(t,ss),
                fourth_drives=[str(t.amount(ss[3],j)) for j in ('V20','V0')])


def disturbed(n,rounded):
    t=build(n,rounded)
    x=prefix(t,bits((n-1,2)),3)[-1]
    assert t.visible(x)==3 and not read(t,follow(t,x,3)[3])
    one=t.visit(x,(),t.V,skip='V0')
    after=follow(t,one,3)
    assert visible(t,after)==[[1],[0,2],[1],[0,2]]
    induction(t,one,1)
    assert read(t,after[2])
    return dict(n=n,rounded=rounded,interrupted=visible(t,after))


if __name__ == '__main__':
    cases = [(n,r) for r in (False,True) for n in (7,8,15,16,19,21,37)]
    print(json.dumps(dict(no_film=[blank(*case) for case in cases],
                          altered=[disturbed(*case) for case in cases],
                          after_film=[earlier(r) for r in (False,True)]),
                     indent=2,sort_keys=True))

"""Change a single delivery or physical state on copies after the two pictures."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from network import State, Ring, bits, link, colour
from comparison import colours, possible
from census import films


def edit(t,z,changes):
    rows = list(map(list,z.loads))
    for a,b,amount in changes:
        i,j = t.index[a], t.index[b]
        delta = Q(amount) * t.unit
        assert delta.denominator==1 and i!=j
        rows[i][j] += int(delta)
        rows[j][i] += int(delta)
        assert rows[i][j]==rows[j][i]>=0
    return State(z.pulses,tuple(map(tuple,rows)))


def totals(z):
    return tuple(map(sum,z.loads))


def exchange(t,z,block,opened):
    # These two sites have never fired with t in this history.
    x,y = t.amount(State(1<<t.index["t"],z.loads),block), t.amount(State(1<<t.index["t"],z.loads),opened)
    assert x>0 and y==0
    spec = [(block,"t",x),(opened,"t",-x),(block,"L",-x),(opened,"L",x)]
    v = edit(t,z,spec)
    assert totals(v)==totals(z)
    assert edit(t,v,[(s,w,-d) for s,w,d in spec])==z
    assert t.amount(t.visit(v,("t",)),block)==y
    assert t.amount(t.visit(v,("t",)),opened)==x
    return v


def expected(steps,red):
    return ({link("D",e)+colour(e[0],red) for e in steps},
            {f"Y{e[1]}"+colour(e[0],red) for e in steps})


def check_tail(t,cut,red,steps):
    read,d,y = t.tail(cut)
    assert (t.enabled(d),t.enabled(y))==expected(steps,red)
    return sorted(t.enabled(y))


def remove_blocks(t,z,keep):
    # Until the last block, gains involving B are shared only with B sites or g.
    changes = []
    for j,b in enumerate(t.B):
        for a in ("g",) + t.B[:j]:
            g = t.weight(z,b,a)-t.weight(t.initial,b,a)
            if g:
                changes.append((b,a,-g))
                if keep:
                    changes += [(b,"L",g),(a,"L",g)]
    v = edit(t,z,changes)
    for b in t.B:
        i = t.index[b]
        if keep:
            assert totals(v)[i]==totals(z)[i]
        else:
            assert v.loads[i]==t.initial.loads[i]
    return v


def without(t,z,one,two):
    """Omit one summand only in two's drive. The others see ordinary inputs."""
    assert one in t.enabled(z)
    missing = State(z.pulses & ~(1 << t.index[one]),z.loads)
    active = tuple(b for b in t.B if t.amount(missing if b==two else z,b)>0)
    return t.visit(z,("g",)+active), t.amount(missing,two)


def block_contrast(t,ordinary,red):
    u = ordinary["force1"]
    assert t.enabled(u)=={"F1-0","F5-4","h"}
    restored = ordinary["block1"]
    assert restored==t.visit(u,("g",),t.B)
    missing,cost = without(t,u,"F1-0","B1-2")
    assert cost==0 and t.enabled(missing)==t.enabled(restored)-{"B1-2"}
    gained = edit(t,u,[("F1-0","B1-2",1)])
    compensated = edit(t,gained,[("B1-2","L",-1)])
    drives = [t.amount(x,"B1-2") for x in (u,gained,compensated)]
    assert drives==[1,Q(3,t.d),0]
    ordr = {(1,0),(3,2),(5,4)}
    extra = ordr | {(1,2)}
    check_tail(t,t.visit(gained,("g",),t.B),red,ordr)
    check_tail(t,t.visit(compensated,("g",),t.B),red,extra)
    y = check_tail(t,missing,red,extra)
    count = []
    for extra_signals in [("F1-0","F5-4"),()]:
        # Rerun the entire F and B visits from the state before them.
        f = t.visit(ordinary["initial"],("h","F3-2")+extra_signals)
        z = t.visit(f,("g",),t.B)
        assert z.pulses==restored.pulses
        check_tail(t,z,red,ordr)
        count.append(sorted(t.enabled(f)))
    return dict(no_first_end=y,drives=[str(i) for i in drives],term_omission=str(cost),
                alternative_activations=count)

def intervention():
    t = Ring(8)
    A = bits(1,3,5)
    records = []
    short = {}
    for X in (bits(0,2,4), bits(2,4,6)):
        left = X==21
        original = {(i,i+(-1 if left else 1)) for i in (1,3,5)}
        before,after = ((3,2),(1,2)) if left else ((1,2),(3,2))
        new = original - {before} | {after}
        for red in colours(A):
            state = dict(t.run(A,X,red))
            z = state["block1"]
            assert not ({"F3-2","F3-4"} & t.enabled(state["force1"]))
            output = check_tail(t,z,red,original)
            changed = exchange(t,z,link("B",after),link("B",before))
            turned = check_tail(t,changed,red,new)
            assert t.tail(t.visit(z))==t.tail(z)
            assert all(not s.pulses for s in t.tail(t.visit(z),clear=False))
            empty = remove_blocks(t,z,False)
            preserved = remove_blocks(t,z,True)
            check_tail(t,empty,red,{e for e in t.E if A >> e[0] & 1})
            check_tail(t,preserved,red,original)
            assert t.tail(preserved)[0].pulses==t.tail(z)[0].pulses
            early = dict(t.run(A,X,red,0))
            assert early["read"].pulses != state["read"].pulses
            earlier = sorted(t.enabled(early["receive"]))
            assert t.enabled(early["pass"])==expected(
                {e for e in t.E if A>>e[0] & X>>e[1] & 1},red)[0]
            late = dict(t.run(A,X,red,3))
            assert (t.enabled(late["force2"]) - t.enabled(late["force1"])
                    == {link("F",before if left else (3,4))})
            assert late["force2"].pulses==late["force3"].pulses
            assert z.pulses==late["block3"].pulses and z.loads!=late["block3"].loads
            assert late["receive"].pulses==state["receive"].pulses
            fixed = dict(t.run(A,X,red,law="fixed"))
            assert t.enabled(fixed["late"]).isdisjoint(t.S)
            assert not fixed["receive"].pulses
            records.append(dict(final=X,red=red,ordinary=output,swap_at_2=turned,
                                zero_rounds=earlier))
            if left:
                control = block_contrast(t,state,red)
                if red==8:
                    short = control
    return dict(changes=records, keep_red_at_3=short)


def full():
    t = Ring(8)
    A = bits(1,3,5,7)
    X = 255-A
    for red in colours(A):
        r = dict(t.run(A,X,red))
        allowed = {e for e in t.E if A >> e[0] & 1}
        check_tail(t,r["block1"],red,allowed)
        assert all(f"F{i}-{j}" not in t.enabled(r["force1"]) for i,j in t.E)
    full = dict(t.run(255,255,27,4))
    for r in range(1,5):
        assert full[f"force{r}"].loads==full[f"block{r}"].loads==full["initial"].loads
    return dict(colourings=16,one_ring=sorted(t.enabled(dict(t.run(A,X,2))["receive"])),
                all_bright_no_writes=4)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps(dict(controls=intervention(),cycle=full()),indent=2,sort_keys=True))

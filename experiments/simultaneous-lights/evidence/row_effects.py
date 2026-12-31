"""Retain either row increment via the silent site. Contrast two different removals."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hold import read
from pairs import run, build


def trace(t, a, b, rows=None):
    steps = t.prefix(a,b)+t.suffix(None)+[((),t.V)]*6
    state = t.initial
    history = [state]
    for k,(high,mid) in enumerate(steps,1):
        state = t.visit(state,high,mid)
        if k == 9 and rows is not None:
            assert t.active(state) == {'V0','V1'}
            edit = [('V0','V1',-1)]+[('V'+str(i),'L',1) for i in rows]
            state = t.change(state,edit)
        history.append(state)
    return history


def check(grid):
    t = build(16,grid)
    full = trace(t,3,6)
    other = trace(t,6,3)
    different = [i for i in range(1,35) if full[i].pulses != other[i].pulses]
    assert max(different)==12
    assert read(t,full[31]) and read(t,other[31])
    gains = [t.gain(record[28],'V0','V1') for record in (full,other)]
    assert gains == [F(7,3),F(5,6)]
    results = []
    for rows in ([],[0],[1],[0,1]):
        series = trace(t,3,6,rows)
        places = [sorted(t.active(series[i]).intersection(t.V)) for i in (14,15,28)]
        assert [t.visible(series[i]) for i in (14,15,28)] == (
            [7,2,2 if 1 in rows else 0] if 0 in rows else [6,6,6])
        if len(rows)==2:
            assert all(u.pulses==v.pulses for u,v in zip(full,series,strict=True))
        results.append(dict(kept=rows,visual_at_14_15_28=places))

    u = build(7,grid)
    ordinary = trace(u,3,3)
    assert not read(u,ordinary[31]) and not read(u,trace(u,3,6)[31])
    late = run(u,3,3,late=(9,))[0]
    gain = [u.gain(s,'V0','V1') for s in (ordinary[8],ordinary[27],late[26])]
    assert gain == [F(3,2),4,3]
    before = u.change(ordinary[27],[('V0','V1',gain[0]-gain[1])])
    assert u.gain(before,'V0','V1') == gain[0]
    restored = u.visit(before,(),u.V)
    assert u.visible(late[27])==3 and not u.visible(restored)
    amounts = [u.amount(s,'V0') for s in (late[26],before)]
    assert amounts == [F(1,36),-F(2,9)]
    return dict(grid=grid,earlier_pulses_differ=different,
                kept=results,exchange_strengths_above_baseline=list(map(str,gain)),
                drives_after_subtraction_then_after_restoration=list(map(str,amounts)))


if __name__=='__main__':
    print(json.dumps([check(False),check(True)],indent=2,sort_keys=True))

"""Fixed contacts. All labels for a shift stay outside the machine."""
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from twelve import build, State


def bits(indices):
    return sum(1<<i for i in set(indices))


def places(mask):
    return [i for i in range(mask.bit_length()) if mask>>i & 1]


def film(n, centre=1, sign=1):
    assert sign in (-1,1)
    o,i,u,x = ((centre+j*sign)%n for j in (-1,0,1,2))
    return (o,i,u,x),bits([o,i]),bits([i,u])


@lru_cache(maxsize=512)
def original(n,grid,first,second):
    t=build(n,grid)
    return t.sequence(t.initial,t.prefix(first,second)+t.suffix(None))[-1]


def cut(t,first,second,k,side,*,direct=False):
    """Take an actual prefix or combine repetitions of the previously proved change."""
    assert k>=int(side) and t.n>=16
    state=original(t.n,t.rounded,first,second)
    if direct:
        for _ in range(2*k-int(side)):
            state=t.visit(state,(),t.V)
        return state
    if k==0:
        return state
    pair=t.visit(state,(),t.V)
    a,b=sorted(t.active(pair))
    next_centre=t.visit(pair,(),t.V)
    assert next_centre==t.change(state,[(a,b,1)])
    return t.change(pair if side else next_centre,[(a,b,k-1)])


def repeat(t,length):
    """No size-dependent choice, pulse readout or stop signal."""
    assert length in (2,3)
    while True:
        yield 'a',()
        yield 'a',t.V
        if length==3:
            yield (),t.V


def through(t,state,length,blocks):
    seq=repeat(t,length)
    for _ in range(length*blocks):
        hi,mid=next(seq)
        before=state
        state=t.visit(before,hi,mid)
        yield before,state,mid


def blocks_to_event(t,state,length,limit):
    """An examiner may stop looking after the first single visual pulse on a joint visit."""
    seq=repeat(t,length)
    for _ in range(limit):
        reset=t.visit(state,*next(seq))
        middle=t.visit(reset,*next(seq))
        state=t.visit(middle,*next(seq)) if length==3 else middle
        yield reset,middle,state
        if t.visible(middle).bit_count()<=1:
            return
    raise AssertionError('no solitary or empty middle within the bound')


def clear(state):
    return State(0,state.loads)

"""Three periodic contacts. Only the examiner inspects a block boundary or applies an edit."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shift import build,cut,film,bits,places,blocks_to_event,repeat


def read(t,state,middle='a'):
    """Scaled entries to one helper. These are not part of the site update."""
    row=t.ix[middle]
    return tuple(F(sum(values)-t.d*values[row],t.scale) for values in state.loads[:t.n])


def single(t,a,b,k,side=False):
    state=cut(t,a,b,k,side)
    length=0
    for prev,mid,third in blocks_to_event(t,state,3,2*k+2*t.n):
        length+=1
    assert t.visible(mid).bit_count()==1
    return length,prev,mid,third


def flow(t,begin,count):
    state=begin
    rule=repeat(t,3)
    for _ in range(count):
        reset=t.visit(state,*next(rule))
        mid=t.visit(reset,*next(rule))
        state=t.visit(mid,*next(rule))
        yield reset,mid,state


def shape(t,line):
    return [places(t.visible(st)) for st in line[1:]]


def prepare(t,send,blocked):
    """Examiner supplies a prior asymmetry without either picture."""
    state=t.initial
    rule=repeat(t,2)
    for _ in range((t.n+10)//11):
        state=t.visit(state,*next(rule))
        state=t.visit(state,*next(rule))
    assert all(-1<x<=0 for x in read(t,state))
    for i in blocked:
        state=t.visit(state,(t.V[i],'a'),())
    return t.visit(state,(t.V[send],'p'),())


def direction(t,s,y,z,amount=F(143,189)):
    """Lower one charge to a and raise the other. Retain every row total."""
    edits=[(t.V[y],'a',-amount),(t.V[z],'a',amount),
           (t.V[y],'p',amount),(t.V[z],'p',-amount)]
    result=t.change(s,edits)
    assert list(map(sum,result.loads))==list(map(sum,s.loads))
    assert all(before[:t.n]==after[:t.n] for before,after in zip(
        s.loads[:t.n],result.loads[:t.n],strict=True))
    assert result.pulses==s.pulses
    return result


def pulses(series):
    return [[x.pulses for x in step] for step in series]


def advance(t,start,count):
    return [start]+list(flow(t,start[2],count-1))


def show(t,role):
    return tuple(t.V[i] for i in role)

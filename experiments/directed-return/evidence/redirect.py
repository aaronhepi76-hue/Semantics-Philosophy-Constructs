"""Keep the forward pulse and remove its backward partner. Move the two marks instead."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shift import State
from passage import build,flow,direction,advance,pulses,shape,read,places
from orders import test,stop


def altered(t,start,mode):
    reset,mid,third=start
    src=places(t.visible(mid))
    assert len(src)==1
    y=src[0]
    # Applied to increasing shifts in these trials.
    previous,next_place=(t.V[(y+k)%t.n] for k in (-1,1))
    current=t.V[y]
    assert t.active(third)=={previous,next_place}
    if mode=='remove_write':
        return State(third.pulses,mid.loads)
    if mode=='remove_pulses':
        return State(0,third.loads)
    if mode=='companion':
        return t.visit(mid,(),t.V,omit=('a',previous))
    if mode=='forward':
        return t.visit(mid,(),t.V,omit=(current,next_place))
    if mode in ('backward','other_partner'):
        return t.visit(mid,() if mode=='backward' else ('p',),t.V,omit=(current,previous))
    raise ValueError(mode)


def controls(t,k):
    size,num,series=test(t,k)
    counts=Counter()
    for block in range(size-1):
        start=series[block]
        y=places(t.visible(start[1]))[0]
        for mode in ('remove_write','remove_pulses','backward','forward','companion','other_partner'):
            changed=altered(t,start,mode)
            keep=mode in ('remove_pulses','companion','other_partner')
            if mode=='backward':
                assert t.active(changed)=={t.V[(y+1)%t.n]}
            if mode=='other_partner':
                assert t.active(changed)=={t.V[(y+1)%t.n],'p'}
            next_line=next(flow(t,changed,1))
            if keep:
                assert shape(t,next_line)==shape(t,series[block+1])
            else:
                stop(t,next_line)
            counts[mode]+=1
        assert t.visit(start[1],(),t.V)==start[2]
        assert next(flow(t,start[2],1))==tuple(series[block+1])
    return counts

def reversal():
    t=build(16)
    _,_,seq=test(t,21)
    r,m,s=seq[0]
    assert read(t,m)[:4]==(0,-21,-F(39,7),-F(4,7))
    assert read(t,s)[:4]==(0,-20,-F(39,7),F(3,7))
    early=direction(t,m,1,3)
    late=direction(t,s,1,3)
    assert t.visit(early,(),t.V)==late
    assert direction(t,late,1,3,-F(143,189))==s
    assert read(t,late)[1]==read(t,s)[3] and read(t,late)[3]==read(t,s)[1]
    reversed_seq=advance(t,(r,early,late),17)
    path=[places(t.visible(row[1])) for row in reversed_seq]
    assert path==[[(2-j)%16] for j in range(15)]+[[],[]]
    stop(t,reversed_seq[15])
    assert pulses(seq)[0]==pulses(reversed_seq)[0]
    return dict(earlier=shape(t,seq[0]),new=path,
                first_modified_entries=list(map(str,read(t,late)[:4])))


def aligned():
    t=build(16)
    series=[test(t,1,i,s)[2] for i,s in ((1,1),(3,-1))]
    assert pulses(series[0])[0]==pulses(series[1])[0]
    assert [places(t.visible(lines[1][1])) for lines in series]==[[3],[1]]
    assert [read(t,series[0][0][2])[j] for j in (1,3)]==[-20,F(3,7)]
    assert [read(t,series[1][0][2])[j] for j in (1,3)]==[F(3,7),-20]
    return [[shape(t,j) for j in s[:2]] for s in series]


def checks():
    total=Counter()
    for n in (16,17,20,25,37):
        for grid in (False,True):
            t=build(n,grid)
            for k in (1,t.d-7,t.d-6,t.d-2):
                total.update(controls(t,k))
    return dict(live_successors=dict(total),reversed=reversal(),same_onset=aligned())


if __name__=='__main__':
    print(json.dumps(checks(),indent=2,sort_keys=True))

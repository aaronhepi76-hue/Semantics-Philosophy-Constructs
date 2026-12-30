"""Compare the six equal-exposure orders, including resumption after an extra use."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter
from itertools import permutations
from bench import (F,State,actors,active,d,delta,emit,force,give,groups,intercept,
                   label,q,total,totals,transplant)
from many import (counts,destinations,ready,start,check,close,exercise,first_call)


def prepared(earlier,later):
    s=ready(4)
    sites=destinations(s)
    for group in (earlier,later):
        s,bits=check(s,group,sites)
        assert bits==tuple(i in group for i in sites)
    assert counts(s)==(0,)*4
    assert total(s,'A')==20
    return s


def location(s):
    z,_=start(s,destinations(s))
    v,p=first_call(z,'A')
    assert p==1
    return v


def read(s,write=False,mode='ordinary'):
    hi='C' if write else ''
    x=give(s,'B')
    if mode=='clear':
        x=give(s)
    y=intercept(x,hi,'A','B','A' if mode=='stop' else '')
    if mode=='low':
        y=give(x,hi)
    return y,[total(x,'A'),q(x,'A','B'),d(x,'A'),active(y,'A'),
              q(y,'A','C')-q(x,'A','C')]


def resume(s):
    z=s
    # First C opportunity of A was already exercised.
    for partner in 'CCS':
        z,p=first_call(z,'A',partner)
        assert p
    for i in 'BDE':
        z,bits=exercise(z,i)
        assert all(bits)
    return close(z)


def compare(s):
    sites=destinations(s)
    next_state,_=check(s,sites,sites)
    point=location(s)
    assert resume(point)==next_state
    together=q(s,'A','B')==F(19,4)
    expected=-2 if together else F(1,2)
    out={}
    for write in (False,True):
        z,observed=read(point,write)
        assert observed==[23,5 if together else F(9,2),expected,int(not together),int(write and not together)]
        for ctrl in ('clear','stop','low'):
            control,row=read(point,write,ctrl)
            assert not row[3] and control.loads==point.loads
            assert resume(control)==next_state
        updated=resume(z)
        a=F(0) if together or not write else F(1)
        assert counts(updated)==(a,0,0,0)
        if a:
            assert delta(next_state,updated)=={'AC':1}
            assert resume(transplant(z,point,['AC']))==next_state
        else:
            assert updated==next_state
        after,answers=check(updated,'',sites)
        later,none=check(after,'',sites)
        assert answers==(int(a),0,0,0) and not any(none)
        out['write' if write else 'read']=[observed,counts(updated),answers,none]
    return out


def exchange(a,b):
    # All four entries can move independently on diagnostic copies.
    x,y=map(location,(a,b))
    changes=delta(x,y)
    assert len(changes)==4
    sets=list(changes)
    answer={}
    for j in range(16):
        chosen=[edge for i,edge in enumerate(sets) if j>>i&1]
        w=transplant(x,y,chosen)
        assert (totals(w)==totals(x))==(j in (0,15))
        outcome,obs=read(w)
        answer[' '.join(chosen) or '-']=[obs[0],obs[2],obs[3]]
        if j in (0,15):
            target=x if j==0 else y
            assert obs==read(target)[1]
    return answer


def main():
    cases=['AB DE','AD BE','AE BD','DE AB','BE AD','BD AE']
    states={key:prepared(*key.split()) for key in cases}
    assert len(set(states.values()))==3
    assert len({totals(s) for s in states.values()})==1
    for key in cases:
        assert states[key]==states[' '.join(key.split()[::-1])]
    tests={key:compare(v) for key,v in states.items()}
    transfers={}
    for a,b in permutations(cases,2):
        if states[a]==states[b]:
            continue
        transfers[a+' to '+b]=exchange(states[a],states[b])
    assert len(transfers)==24
    x,y='AB DE','AD BE'
    assert [transfers[x+' to '+y][k][1] for k in ('AB','AD')]==[0,F(-3,2)]
    assert [transfers[y+' to '+x][k][1] for k in ('AB','AD')]==[F(-3,2),0]
    return dict(common_totals=totals(states[x]),order=actors(states[x]),
                following='current probe, counts at boundary, then two activity lists with no new receipt',
                probe=['total at A','AB','numerator at A on B','A','AC increase'],
                trials=tests,transplants=16*len(transfers),
                transplant_columns=['A total','numerator on B','A'],
                selected={k:transfers[k] for k in (x+' to '+y,y+' to '+x)})


if __name__=='__main__':
    emit(main())

"""Exact comparison of all t and actual continuation checks from the field.

Use the original preparation, positive waits and two orders. Compute every
cut of every affine contrast and check the resulting partition. Fixed-menu
comparisons are on fresh copies. The machine has no power to set the waits.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter
from itertools import product
from placement import (F,H,T,ONE,ORDER,projection,d,run,placed,contact,table,
                       gap,pulse_pattern,label,emit)

SITES = 'SABC'
GROUPS = tuple(''.join(s for s,i in zip(SITES,m) if i) for m in product((0,1),repeat=4))
FIX = F(420,719)
FIRST,SECOND = (F(50,109),F(100,211)),(F(200,421),F(100,193))
M1,M2 = F(1000,1279),F(500,643)
A,B = F(23,50),F(473,1000)


def inputs(t):
    tracks=[run('AB',seq) for seq in placed(t=t)]
    assert pulse_pattern(tracks[0])==pulse_pattern(tracks[1])
    states=[r[-1].state for r in tracks]
    assert all(label(s)=='AC' for s in states)
    assert (states[0]==states[1])==(t==T)
    assert all(tuple(d(s,i)>0 for i in 'ABCS')==(True,True,False,True)
               for s in states)
    return states


def line_tables():
    # Tables are affine since every gain is constant and t occurs once.
    base,top=inputs(T),inputs(ONE)
    assert base[0]==base[1]
    y=projection(base[0])
    lines=[]
    for end in top:
        slopes={k:(v-y[k])/(ONE-T) for k,v in projection(end).items()}
        lines.append({k:(m,y[k]-T*m) for k,m in slopes.items()})
    assert all(m for line in lines for m,_ in line.values())
    assert [k for k in y if lines[0][k][0]*lines[1][k][0]<0]==['BC']
    assert all(2*v%1 for v in y.values())
    return lines


def cuts(lines):
    cut={F(0),ONE}
    for line in lines:
        for m,a in line.values():
            lo,hi=sorted((a,a+m))
            for j in range(2*lo//1,2*hi//1+1):
                t=(j*H-a)/m
                if 0<t<=1:
                    cut.add(t)
    assert len(cut)==83
    return sorted(cut)


def cells(cut):
    for p,q in zip(cut,cut[1:]):
        yield p,(p+q)/2,q
        yield q,q,q


def eligible(t):
    return any(a<t<b for a,b in (FIRST,SECOND))


def same_unit(a,b):
    # Corresponding open half-units or the same joint tie.
    return (2*a//1, 2*a%1==0)==(2*b//1, 2*b%1==0)


def signs(X,Y):
    return all(same_unit(X[k],Y[k]) for k in X)


def expose(states,word,*,strict=False):
    observations=[]
    for s in states:
        for op in word:
            if isinstance(op,str):
                r=contact(s,op)
                s=r.after
            else:
                s=gap(s,op)
        assert len(r.values)==1
        key=next(iter(r.values))
        observations.append(r.values[key])
    a,b=observations
    if strict:
        assert a*b<0
    return (a>0)!=(b>0),observations


def split(states):
    left,right=[d(s,'S','C') for s in states]
    assert right>2 and left>0
    return min(ONE,4/(left+right))


def ordinary():
    lines=line_tables()
    points=cuts(lines)
    passes=[]
    examples=[]
    for p,t,q in cells(points):
        states=inputs(t)
        L,R=map(projection,states)
        for table_,line in zip((L,R),lines):
            assert all(table_[k]==m*t+a for k,(m,a) in line.items())
        assert signs(L,R)==eligible(t)
        if eligible(t):
            passes.append((p,q))
        c=split(states)
        separated,individual=expose(states,(c,'SC','?S'))
        assert separated==(t!=T)
        sep,one=expose(states,('BC',FIX,'SAB','?B'))
        assert sep==(t!=T)
        x0=F(121,420)
        assert one==[FIX*(x0-v['BC']) for v in (L,R)]
        if t!=T:
            assert one[0]*one[1]<0
        if t in FIRST+SECOND:
            examples.append(dict(t=t,adjusted=c,individual=individual,fixed=one))
    assert passes==[FIRST,SECOND]
    assert not expose(inputs(T),('BC',FIX,'SAB','?B'))[0]
    return dict(affine=lines,points=points,agree_without_new_gaps=passes,
                boundary_pulses=examples)


def endpoints():
    tests=(('SA','SA','SAB','AC','?S'),('SAB','SAB','SC','?B'),
           ('SAB','SAB','A','?B'),('CS','AB','?C'))
    out=[]
    for t,word in zip(FIRST+SECOND,tests):
        split_,values=expose(inputs(t),word)
        assert split_ and min(values)==0
        out.append(dict(t=t,contacts=word,reads=values))
    return out


def two_calls():
    # With the first response signs unchanged, every first pulse set
    # can be forced. Extra positive waits after that group preserve signs.
    base=[inputs(t) for t in (A,B)]
    checks=0
    hits=Counter()
    for group in GROUPS:
        cut={F(0),ONE}
        for pair in base:
            for s in pair:
                after=contact(s,group).after
                for site in SITES:
                    m=d(s,site,group)
                    const=d(after,site)-m
                    if m and 0 < -const/m < 1:
                        cut.add(-const/m)
        for _,factor,_ in cells(sorted(cut)):
            both=[]
            for q,pair in enumerate(base):
                responses=[]
                for s in pair:
                    first=contact(gap(s,factor),group).after
                    responses.append(contact(first,'?SABC').after.pulses)
                both.append(responses[0]!=responses[1])
                if both[-1]:
                    hits[q]+=1
            checks+=1
            assert not all(both)
    assert hits[0] and hits[1]
    # Two fixed tests, each on its own copy, do suffice there.
    out=[]
    first,last=FIRST
    cut={first,last}
    for c in (M1,M2):
        for line in line_tables():
            # ABC followed by ?B sees -(c*d_B(S)+1).
            m,a=line['BS']
            y=(-1/c-a)/m
            if first < y < last:
                cut.add(y)
    for left,t,right in cells(sorted(cut)):
        if t==last:
            continue
        states=inputs(t)
        results=[]
        for c in (M1,M2):
            sep,nums=expose(states,(c,'ABC','?B'))
            assert nums==[-(1+c*d(s,'B','S')) for s in states]
            results.append(sep)
        assert any(results)
        out.append((left,right,results))
    return dict(tested=(A,B),groups=len(GROUPS),checks=checks,
                separate_hits=[hits[i] for i in range(2)],
                common_hits=0,menu=(M1,M2),coverage=out)


def gap_size():
    x=F(121,420)
    base=inputs(T)[0]
    assert d(base,'B','C')==x
    def step(group):
        return d(contact(base,group).after,'B','C')-x
    def cue(group):
        return set(group)-{'B'} in ({'C'},{'S','A'})
    change={g:step(g) for g in GROUPS}
    valid={g:step(g) for g in GROUPS if cue(g)}
    assert set(change.values())=={-2,-H,0,1}
    assert set(valid.values())=={-2,0,1}
    # For a common test working arbitrarily near t0, d_B(C) or its
    # negative must tie there. Only this pair has opposite slopes.
    assert all(not (0 < -v/x <= 1) for v in valid.values())
    candidates=[]
    for g,u in change.items():
        for q,v in valid.items():
            assert x+u+v!=0 and not (0<-(u+v)/x<=1)
            c=-v/(x+u)
            if 0 < c <= 1:
                candidates.append((g,c,q))
    assert candidates==[('BC',FIX,'SAB')]
    out=[]
    for c in (FIX-F(1,10000),FIX,FIX+F(1,10000)):
        # Departure from the exact factor moves the final response
        # thresholds apart. The two copies now agree between them.
        points=sorted((2-1/c-line['BC'][1])/line['BC'][0] for line in line_tables())
        for t in (*points,T,(points[0]+T)/2,(points[1]+T)/2,
                  (points[0]+points[1])/2,F(1,4),F(3,4)):
            states=inputs(t)
            separated,values=expose(states,('BC',c,'SAB','?B'))
            assert values==[-1-c*(d(s,'B','C')-2) for s in states]
            if points[0] < t < points[1] or t==T:
                assert not separated
            if t < points[0] or t > points[1]:
                assert separated
        out.append(dict(c=c,critical=points))
    return dict(shifts=change,cues=valid,common_candidates=candidates,perturbation=out)


if __name__=='__main__':
    emit(dict(partition=ordinary(),endpoints=endpoints(),two=two_calls(),
              uniform=gap_size()))

"""Physical tests of threshold predictions for specified gap sequences."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from math import ceil
from itertools import combinations,product
from contacts import F, blank, entries, emit, names, run, send, build, gap
from field import step
from shifts import grid, signature, check, subsets, unit, contrast, single


HALF=F(1,2)
A=F(3,4)
B=F(2,3)
LISTS=((),(HALF,),(HALF,)*3,(B,),(A,),(B,A),(A,B),(B,B),(A,A),(F(3,5),B))
GRID=tuple(sorted({F(i,k) for k in (2,3,4,5,8) for i in range(2*k+1)}))


def shifts():
    out={}
    for n in range(3,7):
        checks=0
        s=build(n,[F(i*i+1,7) for i in range(n*(n-1)//2)])
        summary={}
        for i in names(n):
            for cue in subsets(n,i):
                a=len(cue)
                x=contrast(s,i,cue)
                lengths=[]
                for goal in (-1,1):
                    path=single(n,i,cue,goal)
                    dest=run(s,path)
                    assert contrast(dest,i,cue)==x+goal
                    assert contrast(send(dest,cue),i,cue)==x+goal
                    checks+=1
                    lengths.append(len(path))
                row=summary.setdefault(a,[str(unit(n,a)),0,0])
                row[1]=max(row[1],lengths[0])
                row[2]=max(row[2],lengths[1])
        out[n]={'verified_directed_units':checks,
                'by_cue_size_unit_and_maximum_lengths':summary}
    return out


def single_edge():
    states=[build(3,[v,0,0]) for v in GRID]
    out=[]
    selected={}
    half_open=endpoint=live=0
    for cs in LISTS:
        h=grid(cs)[0]
        classes={signature(s,cs) for s in states}
        n=ok=maxlen=0
        for i,j in combinations(range(len(states)),2):
            x,y=GRID[i],GRID[j]
            w=check(states[i],states[j],cs)
            crosses=ceil(h*x)<=h*y
            assert crosses==(w is not None)
            if w:
                ok+=1
                maxlen=max(maxlen,len(w[0])+1)
                if ceil(h*x)==h*y:
                    endpoint+=1
                else:
                    half_open+=1
            n+=1
            if (x,y) in [(F(1,5),F(2,5)),(F(1,4),HALF),(F(1,8),F(1,4))]:
                selected.setdefault(str(x)+' and '+str(y),[]).append(
                    [list(map(str,cs)),h,None if not w else [w[1],w[2],len(w[0])+1]])
        live+=ok
        out.append([cs,h,len(classes),n,ok,maxlen])
    assert live==half_open+endpoint
    return {'list_columns':['factors','h','classes','pairs','separated','longest word with gaps'],
            'values':GRID,'table':out,'strict_or_lower_threshold':half_open,
            'upper_endpoint_only':endpoint,
            'selected_columns':['factors','h','site, pulses, length with gaps or no witness'],
            'selected':selected}


def ordered():
    pairs={}
    for c in (F(1,8),F(1,5),F(1,4)):
        a,b=(run(blank(3),['12' if i else '','12','',c]) for i in range(2))
        pairs[c]={cs:check(a,b,cs) is not None for cs in LISTS}
    assert pairs[F(1,5)][A,B] and not pairs[F(1,5)][B,A]
    assert not pairs[F(1,8)][A,] and not pairs[F(1,8)][B,]
    assert F(1,8)<F(1,6)<F(1,4)
    assert pairs[F(1,4)][A,] and pairs[F(1,4)][B,]
    assert all(not ds[cs] for ds in pairs.values() for cs in LISTS[:3])
    return {str(k):[v[cs] for cs in LISTS] for k,v in pairs.items()}


def arbitrary():
    # Each single-step comparison tests an implication used in the induction.
    out=[]
    for n in (3,4,5):
        count=n*(n-1)//2
        a=build(n,[F((2*i+3)**2,17) for i in range(count)])
        b=build(n,[F((2*i+3)**2,17)+F(1,7) for i in range(count)])
        assert check(a,b) is None and a!=b
        equal=tested=steps=0
        for cs in LISTS[:8]:
            assert check(a,b,cs) is None
            base=F(1,13*grid(cs)[0]*unit(n,1).denominator)
            z,t=(build(n,[base*i]+[0]*(count-1)) for i in (1,2))
            for p,q in ((a,b),(z,t)):
                assert check(p,q,cs) is None
                equal+=1
                for action in product((-1,0,1),repeat=n):
                    one=step(p,action)
                    two=step(q,action)
                    assert one.pulses==two.pulses
                    assert signature(one,cs)==signature(two,cs)
                    steps+=1
                    if cs:
                        assert signature(gap(one,cs[0]),cs[1:])==signature(gap(two,cs[0]),cs[1:])
            for j in range(min(4,count)):
                seq=list(entries(a))
                seq[j]+=F(11,10)
                s=build(n,seq)
                assert check(s,a,cs)
                tested+=1
        out.append([n,equal,steps,tested])
    return out


def growth():
    entries=[]
    for k in range(1,9):
        x=F(1,2**(k+1))
        a,b=(build(3,[i*x,0,0]) for i in (1,2))
        for r in range(k):
            assert check(a,b,(B,)*r) is None
        ops,i,answers=check(a,b,(B,)*k)
        assert grid((B,)*k)[0]==2**k
        assert answers==[1,0]
        entries.append([k,x,len(ops)+1,i,answers])
    return entries


if __name__=='__main__':
    emit({'forced':shifts(),'one_edge':single_edge(),'ordered':ordered(),
          'induction_columns':['sites','equal examples','all intensity steps','separating examples'],
          'induction':arbitrary(),'endpoint_delays':growth()})

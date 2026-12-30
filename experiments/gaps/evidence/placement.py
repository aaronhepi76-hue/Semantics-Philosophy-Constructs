"""The number of adjustable instants differs for a sign and a table.
These examples use exact rational gaps and unbounded ordered coincident steps.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from math import ceil,floor
from collections import defaultdict
from contacts import (F, blank, send, on, d, run, act, emit, weighted, entries,
                      names, edges, centred, label, mask, build)
from shifts import subsets, contrast, unit, shift, signature


def combined(initial,C,ops):
    """Reconstruct the final table a second way from all actual pulse masks."""
    s=initial
    gains=[]
    w=F(1)
    diff=[F(0)]*len(entries(s))
    for e in reversed(ops):
        if isinstance(e,F):
            w*=e
        else:
            gains.append(w)
    assert w==C
    for e in ops:
        s=act(s,e)
        if isinstance(e,F):
            continue
        w=gains.pop()
        size=s.pulses.bit_count()
        if size<2:
            continue
        for j,(a,b) in enumerate(edges(len(s.loads))):
            if on(s,a) and on(s,b):
                diff[j]+=w/(size-1)
    assert not gains
    assert entries(s)==tuple(C*v+w for v,w in zip(entries(initial),diff,strict=True))
    return s


def window(n,C,cue):
    site=1
    row=[F(j%5+1,13) for j in range(len(edges(n)))]
    a=build(n,row)
    # Change strength to a neighbour outside the cue, keeping all others equal.
    index=next(j for j,(i,b) in enumerate(edges(n)) if i==site and b not in cue)
    row[index]+=F(1,17)
    b=build(n,row)
    x,y=[contrast(z,site,cue) for z in (a,b)]
    assert x<y
    k=ceil((C*(y-x)+2)/(1-C))
    l=floor(C*(k+y))+1
    lo,hi=(l-C*y)/k,(l-C*x)/k
    assert C<lo<hi<1 and hi-lo==C*(y-x)/k
    inside=shift(n,site,cue,k)
    finish=shift(n,site,cue,-l)
    positions=[(C+lo)/2,lo,(lo+hi)/2,hi,(hi+1)/2]
    outcomes=[]
    for w in positions:
        path=weighted(C,[(w,inside),(F(1),finish+[cue])])
        assert [e for e in path if not isinstance(e,F)]==inside+finish+[cue]
        vals=[]
        for value,start in [(x,a),(y,b)]:
            z=combined(start,C,path)
            raw=contrast(z,site,cue)
            assert raw==C*value+w*k-l and d(z,site)==raw*unit(n,len(cue))/(n-1)
            if w==positions[2]:
                assert abs(raw)==C*(y-x)/2
            vals.append(on(send(z,(),(site,)),site))
        outcomes.append(vals)
    assert outcomes==[[0,0],[0,0],[0,1],[0,1],[1,1]]
    return [len(cue),x,y,len(inside),len(finish),lo,hi]


def place(C,delta,p=()):
    m=len(delta)
    n=next(t for t in range(3,10) if t*(t-1)==2*m)
    add=entries(send(blank(n),p))
    raw=[a-b for a,b in zip(delta,add,strict=True)]
    # Every realised increment is positive. Negative displacements are modulo
    # a uniform term, checked against all physical entries.
    target=[v-min(raw) for v in raw]
    groups=defaultdict(list)
    for e,v in zip(edges(n),target,strict=True):
        if v==0:
            continue
        k=1+floor(v/(1-C))
        w=1-v/k
        assert C<w<1
        groups[w].extend([b for b in edges(n) if b!=e]*k)
        groups[F(1)].extend([e]*k)
    groups[F(1)].append(p)
    times=sorted(groups)
    assert len(times)-1<=m-1
    ops=weighted(C,[(w,groups[w]) for w in times])
    return ops,times[:-1]


def uniform(s):
    # Record only the responses, with no direct access to strengths.
    bits=[]
    for i,j in edges(len(s.loads)):
        for a,b in ((i,j),(j,i)):
            z=send(send(s,(a,)),(),(b,))
            bits.append(on(z,b))
            s=z
    return int(not any(bits))


def check_entries(s,z,C,target,p):
    offset=set(y-C*x-v for x,y,v in zip(entries(s),entries(z),target,strict=True))
    assert len(offset)==1 and z.pulses==mask(p)
    return next(iter(offset))


def translated(n,C):
    m=len(edges(n))
    base=[F(j*j+1,19) for j in range(m)]
    start=build(n,base,(2,))
    rows=[]
    for j,p in enumerate(((),(1,2),names(n),(2,))):
        v=[F((a+j)%7-2,17) for a in range(m)]
        ops,times=place(C,v,p)
        z=combined(start,C,ops)
        k=check_entries(start,z,C,v,p)
        rows.append([label(z),len(ops)-sum(isinstance(e,F) for e in ops),times,k])
    return rows


def outlet(n,C):
    m=len(edges(n))
    a,b=[build(n,[F(k,1021)]+[0]*(m-1)) for k in (1,2)]
    assert signature(a)==signature(b)
    target=tuple(-C*v for v in entries(a))
    ops,times=place(C,target)
    rows=[]
    for s in (a,b):
        z=combined(s,C,ops)
        check_entries(s,z,C,target,())
        biased=send(z,'3')
        conditional=send(biased,'3','1')
        forced=send(biased,'3')
        assert forced.loads[2]==z.loads[2]
        r=tuple(on(run(x,['2',('','3')]),3) for x in (forced,conditional))
        rows.append([uniform(z),on(conditional,1),*r])
    assert rows==[[1,0,0,0],[0,1,0,1]]
    return {'instants':times,'uniform_fired1_forced3_conditional3':rows}


def study(n,C):
    return {'C':C,'controlled':translated(n,C),'outlet':outlet(n,C),
            'one_weight':[window(n,C,tuple(range(2,a+2))) for a in range(1,n-1)]}


if __name__=='__main__':
    emit({'one_weight_columns':['cue size','x','y','inside contacts','final added contacts','lo','hi'],
          'controlled_columns':['last mask','contact count','interior weights','common offset'],
          'history':[study(n,C) for n,C in [(3,F(1,4)),(4,F(2,5)),(5,F(2,3)),(6,F(19,20))]]})

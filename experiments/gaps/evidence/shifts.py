"""Derive a common input witness. Replay uses field.step via send.
None of the normalised numbers or selected translations are part of the field.
"""
from math import ceil, gcd, lcm
from itertools import combinations
from functools import lru_cache
from collections import deque
from itertools import accumulate
from contacts import (F, State, names, mask, send, on, run, gap, blank, d)


@lru_cache(None)
def unit(n,a):
    L=lcm(*range(1,n-1))
    return F(gcd(a*L,n-1),L)


@lru_cache(None)
def subsets(n,i):
    rest=tuple(j for j in names(n) if j!=i)
    return tuple(c for k in range(1,n-1) for c in combinations(rest,k))


def contrast(s,i,cue):
    n=len(s.loads)
    return d(State(mask(cue),s.loads),i)*(n-1)/unit(n,len(cue))


@lru_cache(None)
def increments(n,i,cue):
    """Enumerate possible single-group shifts directly from the old field."""
    inc={}
    for other in subsets(n,i):
        group=tuple(sorted((i,)+other))
        z=contrast(send(blank(n),group),i,cue)
        assert z.denominator==1
        inc.setdefault(int(z),group)
    assert gcd(*inc)==1 and min(inc)<0<max(inc)
    return inc


@lru_cache(None)
def single(n,i,cue,goal):
    assert goal in (-1,1)
    inc=increments(n,i,cue)
    todo=deque([0])
    paths={0:()}
    while todo:
        x=todo.popleft()
        for value,group in inc.items():
            y=x+value
            if y in paths:
                continue
            path=paths[x]+(group,)
            if y==goal:
                return path
            todo.append(y)
            paths[y]=path
    raise AssertionError('missing unit shift')


def shift(n,i,cue,k):
    if not k:
        return []
    return list(single(n,i,cue,1 if k>0 else -1))*abs(k)


def bezout(a,b):
    if not b:
        return a,1,0
    g,m,n=bezout(b,a%b)
    return g,n,m-(a//b)*n


@lru_cache(None)
def grid(factors):
    # x after all operations, divided by total factor, was shifted by
    # the sum of one integer per stage divided by the accumulated scale.
    products=[F(1)]
    for c in factors:
        products.append(products[-1]*c)
    h=lcm(*(z.numerator for z in products))
    ints=[F(h,v) for v in products]
    assert all(z.denominator==1 for z in ints)
    vals=list(map(int,ints))
    divisors=list(accumulate(vals,gcd))
    assert divisors[-1]==1
    coeff=[0]*len(vals)
    rest=1
    # Choose small representatives, solving the last congruence first.
    for j in range(len(vals)-1,0,-1):
        pre=divisors[j-1]
        g,a,b=bezout(pre,vals[j])
        assert rest%g==0
        coeff[j]=((rest//g)*b)%(pre//g)
        rest-=coeff[j]*vals[j]
    coeff[0]=rest//vals[0]
    assert sum(a*b for a,b in zip(coeff,vals,strict=True))==1
    return h,tuple(coeff),products[-1]


@lru_cache(maxsize=4096)
def signature(s,factors=()):
    n=len(s.loads)
    h=grid(factors)[0]
    return (tuple(int(d(s,i)>0) for i in names(n)),
            tuple(ceil(h*contrast(s,i,cue))
                  for i in names(n) for cue in subsets(n,i)))


def expose(a,b,factors=()):
    """Return operations ending just BEFORE the separating read, and its site.
    Immediate differences of incoming mask can be read before any later gap.
    """
    n=len(a.loads)
    assert len(b.loads)==n
    h,coeff,total=grid(factors)
    for i in names(n):
        if (d(a,i)>0)!=(d(b,i)>0):
            return [],i
    for i in names(n):
        for cue in subsets(n,i):
            x,y=[contrast(v,i,cue) for v in (a,b)]
            threshold=min(ceil(h*x),ceil(h*y))
            if ceil(h*x)==ceil(h*y):
                continue
            ops=[]
            for k,amount in enumerate(coeff):
                if k:
                    ops.append(factors[k-1])
                ops.extend(shift(n,i,cue,-amount*threshold))
            ops.append(cue)
            left,right=run(a,ops),run(b,ops)
            for v,initial in ((left,x),(right,y)):
                assert contrast(v,i,cue)==total*(initial-F(threshold,h))
            assert (d(left,i)>0)!=(d(right,i)>0)
            return ops,i
    return None


def check(a,b,factors=()):
    word=expose(a,b,factors)
    assert (word is None)==(signature(a,factors)==signature(b,factors))
    if word is None:
        return None
    ops,i=word
    answers=[]
    for initial in (a,b):
        s=run(initial,ops)
        answers.append(on(send(s,(),(i,)),i))
    assert sum(answers)==1
    return ops,i,answers

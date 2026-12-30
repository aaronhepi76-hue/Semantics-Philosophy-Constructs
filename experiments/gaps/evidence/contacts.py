"""Examiner conveniences for the unmodified ordinary field.
The only extension used in a regular run is gap(). Its scaled loads may be
Fractions. No rounding or denominator limit is applied. Sites are 1-based.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import json
from field import State, blank, drive, step, scale


def emit(obj):
    print(json.dumps(obj, sort_keys=True, indent=2, default=str, ensure_ascii=False))


def names(n):
    return tuple(range(1,n+1))


def sites(x):
    return tuple(map(int,x))


@lru_cache(None)
def mask(x):
    assert len(x)==len(set(x))
    return sum(1<<(i-1) for i in sites(x))


def on(s,i):
    return (s.pulses>>(i-1))&1


def label(s):
    return ''.join(str(i) for i in names(len(s.loads)) if on(s,i)) or '-'


def q(s,i,j):
    return F(s.loads[i-1][j-1],scale(len(s.loads)))


def edges(n):
    return tuple(combinations(names(n),2))


def entries(s):
    return tuple(q(s,i,j) for i,j in edges(len(s.loads)))


def centred(s):
    row=entries(s)
    return tuple(a-row[-1] for a in row[:-1])


def build(n,values,p=()):
    table=[[0]*n for _ in range(n)]
    for (i,j),v in zip(edges(n),values,strict=True):
        assert v>=0
        table[i-1][j-1]=table[j-1][i-1]=scale(n)*F(v)
    return State(mask(p),tuple(map(tuple,table)))


def d(s,i):
    n=len(s.loads)
    return F(drive(s,i-1),scale(n)*(n-1))


@lru_cache(None)
def levels(n,hi,mid):
    h,r=mask(hi),mask(mid)
    assert not h&r and (h|r)<1<<n
    return tuple(1 if h>>i&1 else 0 if r>>i&1 else -1 for i in range(n))


def send(s,hi='',mid=''):
    return step(s,levels(len(s.loads),hi,mid))


def gap(s,c):
    assert isinstance(c,(int,F)) and 0<c<=1
    return State(s.pulses,tuple(tuple(v*c for v in line) for line in s.loads))


def act(s,op):
    if isinstance(op,F):
        return gap(s,op)
    return send(s,*op) if isinstance(op,tuple) and len(op)==2 and not isinstance(op[0],int) else send(s,op)


def run(s,ops):
    for op in ops:
        s=act(s,op)
    return s


def twin(s,ops):
    """The second machine never scales earlier loads.
    Actual decisions occur in both. Change only the size of later increases.
    """
    other=s
    total=1
    for op in ops:
        s=act(s,op)
        if isinstance(op,F):
            total*=op
        else:
            raw=act(other,op)
            if total!=1:
                updated=tuple(tuple(v+F(w-v,total) for v,w in zip(a,b,strict=True))
                              for a,b in zip(other.loads,raw.loads,strict=True))
                other=State(raw.pulses,updated)
            else:
                other=raw
        assert gap(other,total)==s
    return s


def weighted(c,groups):
    """Compile remaining weights to gap factors. Preserve order within a time."""
    prev=c
    assert 0<prev<=1
    history=[]
    for w,frames in groups:
        assert prev<=w<=1
        if prev<w:
            history.append(F(prev,w))
        history.extend(frames)
        prev=w
    if prev<1:
        history.append(F(prev))
    check=F(1)
    for e in history:
        if isinstance(e,F):
            check*=e
    assert check==c
    return history

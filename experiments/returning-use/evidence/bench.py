"""Ordinary field with named sites. Extra operations below are examiner controls."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import json
from field import State, blank, scale, drive, step


def emit(data):
    print(json.dumps(data, indent=2, sort_keys=True, default=str, ensure_ascii=False))


@lru_cache(None)
def names(n):
    pool='ABDEFGHIJKLMNOPQRTUVWXYZ'
    assert 3<=n<=len(pool)+2
    return 'S'+pool[:n-2]+'C'


def actors(s):
    return names(len(s.loads))


def mask(n,sites):
    assert len(sites)==len(set(sites))
    return sum(1<<names(n).index(c) for c in sites)


def active(s,i):
    return int(bool(s.pulses&mask(len(s.loads),i)))


def label(s):
    return ''.join(i for i in actors(s) if active(s,i))


def q(s,i,j):
    a=actors(s)
    return F(s.loads[a.index(i)][a.index(j)],scale(len(a)))


def total(s,i):
    a=actors(s)
    return F(sum(s.loads[a.index(i)]),scale(len(a)))


def totals(s):
    return tuple(total(s,i) for i in actors(s))


def edges(s):
    return [''.join(e) for e in combinations(actors(s),2)]


def entries(s):
    return tuple(q(s,*e) for e in edges(s))


def relative(s):
    x=entries(s)
    return tuple(y-x[0] for y in x[1:])


def d(s,i,source=None):
    """Signed numerator, always n-1 times the input."""
    n=len(s.loads)
    if source is not None:
        s=State(mask(n,source),s.loads)
    return F(drive(s,names(n).index(i)),scale(n))


@lru_cache(None)
def levels(n,hi,mid):
    h,j=mask(n,hi),mask(n,mid)
    assert not h&j
    return tuple(1 if h>>i&1 else 0 if j>>i&1 else -1 for i in range(n))


def give(s,hi='',mid=''):
    return step(s,levels(len(s.loads),hi,mid))


def force(s,*groups):
    for group in groups:
        s=give(s,group)
    return s


def intercept(s,hi,mid,source,blocked):
    """Withhold a previous pulse only from designated intermediate sites.
    The old state itself is not edited. Reapply the resulting group once.
    """
    if not blocked:
        return give(s,hi,mid)
    n=len(s.loads)
    x=mask(n,blocked)
    assert set(blocked)<=set(mid) and len(source)==1
    partial=State(s.pulses&~mask(n,source),s.loads)
    ordinary=give(s,hi,mid)
    altered=give(partial,hi,mid)
    chosen=(ordinary.pulses&~x)|(altered.pulses&x)
    return give(s,label(State(chosen,s.loads)))


def transplant(s,other,pairs):
    """Exchange just the indicated strengths on an examiner's copy."""
    a=actors(s)
    assert a==actors(other)
    rows=list(map(list,s.loads))
    for e in pairs:
        i,j=map(a.index,e)
        assert i!=j
        rows[i][j]=rows[j][i]=other.loads[i][j]
    return State(s.pulses,tuple(map(tuple,rows)))


def delta(s,t):
    return {e:q(t,*e)-q(s,*e) for e in edges(s) if q(s,*e)!=q(t,*e)}


def exclude(sites,drop):
    return ''.join(i for i in sites if i not in drop)


def groups(sites):
    return [''.join(w) for n in range(len(sites)+1) for w in combinations(sites,n)]

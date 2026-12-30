"""The contact lists are compiled before receipt of any field state."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from functools import lru_cache

from bench import exclude
from schedule import Builder, J, K, chain

marks = ('I','II','III','IV')
later = ('first','restoreK','restoreS')


def four(b, modes, tag=''):
    """One four-position sequence in the compact or extended construction."""
    v = exclude(b.sites, 'AS')
    for index, (name, mode) in enumerate(zip(marks,modes,strict=True)):
        b.force('S' if index in (1,2) else v)
        b.put(v if index >= 2 else '', 'A', tag+name+'a')
        b.put(J if mode == 'P' else '', 'S', tag+name)
        if mode == 'K':
            b.put(J, K, tag+name+'k')
        elif mode == 'J':
            b.put('', J, tag+name+'j')
        else:
            assert mode in ('P','-')
    b.count(v)
    b.count(v+'A')


@lru_cache(None)
def integrated(m, style='compact', q=1):
    b = Builder(m+2)
    if style=='copy':
        four(b,'JJJJ')
    elif style in ('short','compact'):
        if style=='compact':
            four(b,'-P-P')
            b.level(3)
        else:
            v = exclude(b.sites,'AS')
            b.force('S')
            b.put('','A','IIa')
            b.put(J,'S','II')
            b.force('S')
            b.put(v,'A','IIIa')
            b.put(v,'A','IVa')
            b.put(J,'S','IV')
            b.count(v)
            b.count(v+'A')
            b.level(1)
        b.force('S')
        b.put('S',J,'first')
        b.count('S'+J)
    elif style=='range':
        assert q>0
        for i in range(q):
            four(b,'-P-P',str(i)+'.')
            b.lower('A')
        b.level(4*q-1)
        b.force('S')
        b.put('',J,'first')
        for i in range(q,2*q):
            four(b,'P-P-',str(i)+'.')
            b.lower('A')
        b.count('S'+J, q)
    else:
        raise ValueError(style)
    return b.finish()


@lru_cache(None)
def actual(m):
    assert m>=3
    b = Builder(m+2)
    for i in range(m):
        four(b,'-K-K','early'+str(i)+'.')
        b.lower('A')
    four(b,'KPKP')
    b.lower('A')
    b.level(4*(m+1))
    b.force('S')
    b.put('S',J,'first')
    b.force(J+'C','S')
    b.put(K,J,'restoreK')
    b.force('S')
    b.put('S',J,'restoreS')
    for i in range(m):
        four(b,'K-K-','late'+str(i)+'.')
        b.lower('A')
    four(b,'P-P-','end.')
    b.lower('A')
    b.count('S'+J,2)
    b.count(K+J,m+1)
    return b.finish()


@lru_cache(None)
def one_lost(m):
    b = Builder(m+2)
    u = b.sites
    h, w, v = [exclude(u,p) for p in ('S','A','AS')]
    b.force('A')
    b.put('','S','sign')
    b.force(v)
    b.put('','A')
    b.put(h,'S','positive.1')
    b.force('A')
    b.put(h,'S','positive.2')
    for tag, partners in [('positive.3',''),('positive.4',h)]:
        b.force('S')
        b.put('','A')
        b.put(partners,'S',tag)
    for _ in range(2):
        b.lower('S',J)
        b.force(w)
        b.put(h,'S')
    b.count(h,3)
    b.count(u,2)
    first = b.finish()

    b = Builder(m+2)
    b.force('S')
    b.put(v,'A','negative.1')
    b.force('A'+J,u)
    b.put('','S','negative.2')
    b.put(v,'A','negative.2a')
    b.lower('A',J)
    b.lower('S',J)
    b.force('S')
    b.put(w,'A','negative.3a')
    b.put('','S','negative.3')
    b.force(v)
    b.put(w,'A','negative.4')
    b.force(v)
    b.put(v,'A','negative.5')
    b.count(h)
    b.count(v,2)
    b.count(w)
    b.count(u)
    return chain(first,b.finish())

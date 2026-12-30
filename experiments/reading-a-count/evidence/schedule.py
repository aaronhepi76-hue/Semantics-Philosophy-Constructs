"""Fixed contacts, ordinary histories and separate controls for the examiner."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from typing import NamedTuple

from bench import (active, actors, blank, d, exclude, force, give, groups,
                   label, mask, names)
from field import State, scale

# The physical letters are S A B D ... C. J is B, K is D.
J, K = 'B', 'D'


class Contact(NamedTuple):
    high: str
    middle: str = ''
    key: str = ''


@dataclass(frozen=True)
class ListOfContacts:
    contacts: tuple
    gain: int
    split: int


class Builder:
    """Never given a field, a history, test bit or observed response."""
    def __init__(self, n):
        self.sites = names(n)
        self.items = []
        self.groups = Counter()

    def count(self, high, number=1):
        assert number >= 0 and len(set(high)) == len(high)
        assert set(high) <= set(self.sites)
        if len(high) > 1 and number:
            self.groups[''.join(sorted(high))] += number

    def put(self, high='', middle='', key=''):
        assert len(middle) <= 1 and not set(high) & set(middle)
        self.items.append(Contact(high, middle, key))
        if not middle:
            self.count(high)

    def force(self, *symbols):
        for group in symbols:
            self.put(group)

    def times(self, group, amount):
        assert amount >= 0
        self.force(*([group] * amount))

    def lower(self, site, spare='C'):
        # Lower the input at site on the other of A,S by one.
        m = len(self.sites) - 2
        self.force('AS')
        self.times(site + spare, m-1)
        self.times(('S' if site == 'A' else 'A') + spare, m)

    def level(self, amount):
        self.times('S'+J, amount)
        self.times(J+'C', (len(self.sites)-3) * amount)

    def finish(self):
        items = list(self.items)
        pairs = Counter()
        for group, qty in sorted(self.groups.items()):
            items += [Contact(group)] * ((len(group)-2) * qty)
            for pair in combinations(group, 2):
                pairs[''.join(pair)] += qty
        gain = max(pairs.values(), default=0)
        for i, j in combinations(sorted(self.sites), 2):
            items += [Contact(i+j)] * (gain-pairs[i+j])
        labels = [c.key for c in items if c.key]
        assert len(set(labels)) == len(labels)
        return ListOfContacts(tuple(items), gain, len(self.items))


def chain(*plans):
    return ListOfContacts(sum((p.contacts for p in plans), ()),
                          sum(p.gain for p in plans),
                          sum(len(p.contacts) for p in plans[:-1])+plans[-1].split)


@lru_cache(None)
def prepare(m):
    recipients = names(m+2)[1:-1]
    return force(blank(m+2), 'S'+recipients, *([recipients]*m), '')


def restore(old):
    recipients = actors(old)[1:-1]
    return force(old, *([recipients]*len(recipients)), 'SC')


@lru_cache(maxsize=65536)
def cycle(old, receives, offers):
    """From a boundary to just before restoration. Offers in their given order."""
    recipients = actors(old)[1:-1]
    assert set(receives+offers) <= set(recipients)
    state = give(give(old, 'C'), '', 'S')
    assert label(state) == 'S'
    state = give(state, 'C', receives)
    assert set(label(state)) == set('C'+receives)
    for j in recipients:
        state = give(state, 'S'+j)
    for j in offers:
        replies = []
        for host in 'C'*(len(recipients)-1)+'S':
            state = give(give(state, 'S'), host, j)
            replies.append(active(state, j))
        assert len(set(replies)) == 1
    return state


def prefix(m, steps):
    state = prepare(m)
    for i, (arrivals, efforts) in enumerate(steps):
        state = cycle(restore(state) if i else state, arrivals, efforts)
    return state


def count(state, i='A'):
    m = len(actors(state))-2
    z = d(state, i, 'S') + F(1, m)
    assert z >= 0 and z.denominator == 1
    return int(z)


def short(m, k):
    words = groups(names(m+2)[1:-1])
    for blocks in product(tuple(product(words, repeat=2)), repeat=k):
        yield blocks, prefix(m, blocks)


class Visit(NamedTuple):
    before: State
    after: State
    seen: str


class Run(NamedTuple):
    final: State
    reads: dict
    end_core: State


def perform(old, plan, changes=None):
    """Only the examiner passes changes. Every contact has at most one middle site."""
    changes = changes or {}
    reads = {}
    state = old
    for index, (high, middle, tag) in enumerate(plan.contacts):
        if index == plan.split:
            core = state
        before = state
        seen = before.pulses
        if tag and tag in changes:
            kind, source = changes[tag]
            assert middle
            if kind in ('drop', 'supply'):
                bit = mask(len(state.loads), source)
                assert len(source) == 1 and source != middle
                if kind == 'drop':
                    assert seen & bit
                    seen &= ~bit
                else:
                    assert not seen & bit
                    seen |= bit
                # The input change is local. The other sites have prescribed pulses.
                state = give(State(seen, before.loads), high, middle)
            elif kind == 'force':
                assert source in (0, 1)
                state = give(before, high+middle*source)
            elif kind == 'skip_pair':
                # Cancel the increase, leave the pulse set intact.
                ordinary = give(before, high, middle)
                assert len(source) == 2 and set(source) == set(label(ordinary))
                state = State(ordinary.pulses, before.loads)
            elif kind == 'add_pair':
                ordinary = give(before, high, middle)
                assert len(source) == 2 and ordinary.loads == before.loads
                state = State(ordinary.pulses, give(before, source).loads)
            else:
                raise ValueError(kind)
        else:
            state = give(before, high, middle)
        if tag:
            reads[tag] = Visit(before, state, label(State(seen, before.loads)))
    assert set(changes) <= set(reads)
    return Run(state, reads, state if plan.split == len(plan.contacts) else core)


def bits(run, tags, site='S'):
    return ''.join(str(active(run.reads[tag].after, site)) for tag in tags)


def raised(s, t, amount):
    a = amount * scale(len(s.loads))
    return all(u+a == v for i,row in enumerate(s.loads)
               for j,(u,v) in enumerate(zip(row,t.loads[i])) if i<j)


def future(origin, end, gain):
    """Forced restoration, then contacts within and outside the cycle family."""
    assert raised(origin, end, gain)
    left, right = map(restore, (origin, end))
    assert left.pulses == right.pulses and raised(left, right, gain)
    sites = actors(origin)
    for high, mid in [('S', ''), ('', exclude(sites, 'S')),
                      ('C', exclude(sites, 'C')), ('', sites), ('A', 'S')]:
        left, right = give(left, high, mid), give(right, high, mid)
        assert left.pulses == right.pulses and raised(left, right, gain)
    left, right = restore(origin), restore(end)
    for u in ['', sites[1:-1]]:
        left, right = [restore(cycle(s,u,sites[1:-1])) for s in (left,right)]
        assert left.pulses == right.pulses and raised(left, right, gain)


def all_changes(run, keys, source='A'):
    possible = [key for key in keys if active(run.reads[key].before, source)]
    for size in range(len(possible)+1):
        for chosen in combinations(possible, size):
            yield {key: ('drop',source) for key in chosen}


def swap(run, keys):
    return {key: ('drop' if active(run.reads[key].before,'A') else 'supply', 'A')
            for key in keys}


def separation(s, t):
    """Seek a literal witness under a common forced start."""
    for cue in groups(actors(s)):
        left,right = [give(give(u,cue),'',actors(s)) for u in (s,t)]
        if left.pulses != right.pulses:
            return [cue, label(left), label(right)]
    return None

"""28 ordinary contacts. Only the two images and the late sender vary."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import lcm
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import State, drive


class Twelve:
    def __init__(self, n, rounded):
        assert n >= 7
        self.n = n
        self.rounded = rounded
        self.d = d = n + 11
        self.grid = lcm(*range(1, d-1))
        self.scale = 2 * lcm(*range(1, d+1))
        self.V = tuple('V'+str(i) for i in range(n))
        self.sites = self.V + tuple('abghcpqMNRUL')
        self.ix = {x:i for i, x in enumerate(self.sites)}
        assert len(self.ix) == d+1
        self.t, self.w = t, w = F(1,d), F(1,n-3)
        offsets = [[F(0)]*(d+1) for _ in range(d+1)]

        def put(a, b, weight):
            i, j = self.ix[a], self.ix[b]
            weight = F(weight)
            if rounded:
                weight = F(round(weight*self.grid),self.grid)
            offsets[i][j] = offsets[j][i] = weight

        for i, j in combinations(range(n), 2):
            put(self.V[i], self.V[j], 4 if j-i in (1,n-1) else -16)
        for v in self.V:
            for label, weight in zip('abghpqMNRU',
                                     (t,t,-t,-2*t,1,1,F(2,3)+w-4-8*t,-5-8*t,-11*t/2,-7*t),
                                     strict=True):
                put(v, label, weight)
        for label in 'pq':
            put(label, 'c', F(1,2))
        put('a','c',F(1,2)-2*t)
        put('a','h',1-2*t-3*(n-3)*t)
        put('h','R',-4-t)
        for label, values in (('M',(0,1,1)),('N',(1,-1,-1))):
            for addr, value in zip('pqa',values):
                put(label,addr,value)
            for addr in 'Uh':
                put(label,addr,-t/2)
        if rounded:
            put('g','R',-sum(sum(row) for row in offsets)/2)
        for i, node in enumerate(self.sites[:-1]):
            put(node,'L',(-2*d if node == 'h' else 0) - sum(offsets[i]))
            assert sum(offsets[i]) == (-2*d if node == 'h' else 0)
        if rounded:
            assert sum(offsets[-1]) == -2*d
        self.base = 1 + max(int(abs(x)) for row in offsets for x in row)
        self.initial = State(0, tuple(
            tuple(self.units(self.base-x) if i != j else 0 for j, x in enumerate(row))
            for i, row in enumerate(offsets)))
        self.contacts = self.prefix(0,0) + self.suffix(None)
        assert len(self.contacts) == 28

    def units(self, fraction):
        amount = fraction * self.scale
        assert int(amount) == amount
        return int(amount)

    def strength(self, state, x, y):
        return F(state.loads[self.ix[x]][self.ix[y]], self.scale)

    def gain(self, state, x, y):
        return self.strength(state,x,y) - self.strength(self.initial,x,y)

    def amount(self, state, x):
        return F(drive(state,self.ix[x]), self.scale*self.d)

    def visible(self, state):
        return state.pulses & ((1<<self.n)-1)

    def lit(self, state, name):
        return bool(state.pulses >> self.ix[name] & 1)

    def lights(self, image):
        return tuple(x for i, x in enumerate(self.V) if image >> i & 1)

    def active(self, state):
        return {x for x in self.sites if self.lit(state,x)}

    def prefix(self, first, second):
        V = self.V
        return [(self.lights(first)+('a',), ''), (self.lights(second)+('b',), ''),
                ('a',''),('g',V),('b',''),('h',V),('g',''),('a',V),('',V),
                ('c','p'),('a',''),('g',V),('h',''),('b',V),('',V),('c','q'),
                ('b',''),('h',V),('c','a'),('c',''),('','pqa'),('c','MN')]

    def suffix(self, sender):
        first = ('R',) if sender is None else ('R',self.V[sender])
        return [(first,''),('U','h'),('',self.V+('M','N')),('c',self.V),
                ('RhU',''),('',self.V)]

    def visit(self, state, high, mid, skip=None, omit=None):
        active = [self.ix[x] for x in high]
        for x in mid:
            prior = state
            if omit is not None and omit[1] == x:
                prior = State(state.pulses & ~(1<<self.ix[omit[0]]),state.loads)
            if x != skip and drive(prior,self.ix[x]) > 0:
                active.append(self.ix[x])
        pulses = sum(1<<i for i in active)
        if len(active)<2:
            return State(pulses,state.loads)
        assert len(set(active)) == len(active)
        rows = list(state.loads)
        unit = self.scale//(len(active)-1)
        for i in active:
            row = list(rows[i])
            for j in active:
                if j != i:
                    row[j] += unit
            rows[i] = tuple(row)
        return State(pulses,tuple(rows))

    def sequence(self, state, contacts, skip=None, omit=None):
        states = []
        for k, (high, mid) in enumerate(contacts,1):
            state = self.visit(state,high,mid,
                               skip=skip[1] if skip and k == skip[0] else None,
                               omit=omit[1:] if omit and k == omit[0] else None)
            states.append(state)
        return states

    def change(self, state, changes):
        rows = [list(row) for row in state.loads]
        for a,b,delta in changes:
            i,j = self.ix[a],self.ix[b]
            rows[i][j] += self.units(delta)
            rows[j][i] += self.units(delta)
            assert rows[i][j] >= 0 and i != j
        return State(state.pulses,tuple(map(tuple,rows)))


@lru_cache(maxsize=None)
def build(n,rounded=False):
    return Twelve(n,rounded)

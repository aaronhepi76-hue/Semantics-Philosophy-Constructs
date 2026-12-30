"""Examiners for fields whose sites have different names from the pictures."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from field import blank, scale, State, drive
from bench import frame, change, label


class Named:
    def __init__(self, names):
        self.names = names
        self.n = len(names)
        assert self.n == len(set(names))
        self.u = scale(self.n)

    @lru_cache(None)
    def bits(self, names):
        assert len(names) == len(set(names))
        return sum(1 << self.names.index(a) for a in names)

    def has(self, s, a):
        return int(bool(s.pulses & self.bits(a)))

    def pulses(self, s):
        return label(s.pulses, self.names)

    def send(self, s, high='', mid=''):
        return frame(s, self.bits(high), self.bits(mid))

    def emit_to(self, s, name, on):
        return State((s.pulses & ~self.bits(name)) | (self.bits(name) if on else 0),
                     s.loads)

    def read(self, s, name):
        return F(drive(s, self.names.index(name)), self.u*(self.n-1))

    def q(self, s, pair):
        i, j = map(self.names.index, pair)
        return F(s.loads[i][j], self.u)

    def w(self, s, a, b):
        return self.read(State(self.bits(b),s.loads),a)

    def put(self, s, pair, value):
        i, j = map(self.names.index, pair)
        raw = F(value)*self.u
        assert raw >= 0 and int(raw)==raw
        return change(s, {(i,j):int(raw)})

    def pairs(self, counts, duration):
        """Use only high pairs and all-low contacts, including final clear."""
        s = blank(self.n)
        total = sum(counts.values())
        assert total <= duration
        for pair, amount in counts.items():
            assert amount >= 0 and len(pair)==2 and pair[0]!=pair[1]
            for _ in range(amount):
                s = self.send(s,pair)
        for _ in range(duration-total+1):
            s = self.send(s)
        for a,b in combinations(self.names,2):
            assert self.q(s,a+b)==counts.get(a+b,0)+counts.get(b+a,0)
        assert not s.pulses
        return s

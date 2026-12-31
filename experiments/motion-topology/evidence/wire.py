"""Wire a bounded two-time field once. No occupied image or movement is an input."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import State, scale


def adjacent(a, b):
    return sum(abs(x-y) for x, y in zip(a, b)) == 1


def parts(points, early_parity=0):
    # None retains separate early and late roles at every location.
    vertices = tuple(sorted(set(points)))
    if early_parity is None:
        early = tuple((0, *p) for p in vertices)
        late = tuple((1, *p) for p in vertices)
        vertices = early + late
        edges = tuple((x, y) for x in early for y in late if adjacent(x[1:], y[1:]))
    else:
        early = tuple(x for x in vertices if sum(x) % 2 == early_parity)
        late = tuple(x for x in vertices if x not in early)
        edges = tuple((x, y) for x in early for y in late if adjacent(x, y))
    incident = {x: tuple(e for e in edges if x in e) for x in vertices}
    return vertices, early, late, edges, incident


def ending(v, e, pair):
    """At the edge f back to v, excluding the departure edge e."""
    return next((f for f in pair if v in f and f != e), None)


class Board:
    def __init__(self, points, rounds=1, parity=0, *, dense=True, separate=False):
        assert not separate or parity is None
        self.separate = separate
        self.rounds = rounds
        self.V, self.E, self.L, self.edges, self.inc = parts(points, parity)
        self.index = {}
        self.offset = {}
        self.group = defaultdict(list)
        self.terms = defaultdict(list)
        self.arrivals = defaultdict(list)
        for helper in ('silent', 'alone', 'helper', 'bias', 'late', 'early'):
            self.site((helper,))
        for x in self.E:
            for colour in 'rb':
                self.site(('S', x, colour))
        for x in self.L:
            self.site(('X', x))
        for i, j in self.edges:
            b = ('B', 0, (i, j))
            self.site(b)
            self.add(b, ('bias',), 2)
            self.add(b, ('X', j), -1)
            for c in 'rb':
                self.add(b, ('S', i, c), -1)
        for r in range(1, rounds + 1):
            self.stage(r)
        for j in self.L:
            for c in 'rb':
                self.site(('Y', j, c))
        for e in self.edges:
            i, j = e
            for c in 'rb':
                d = ('D', e, c)
                self.site(d)
                self.add(d, ('S', i, c), 1)
                self.add(d, ('B', rounds, e), -1)
                self.add(d, ('Y', j, c), 1)
        self.labels = tuple(self.index)
        self.n = len(self.labels)
        self.unit = scale(self.n) if dense else None
        self.initial = self.prepare()

    def site(self, key):
        assert key not in self.index
        self.index[key] = len(self.index)
        family = key[:2] if key[0] in ('B', 'F', 'G', 'Q') else key[:1]
        self.group[family].append(key)

    def add(self, x, y, value):
        a, b = sorted((self.index[x], self.index[y]))
        assert a < b and (a, b) not in self.offset
        if value:
            self.offset[a, b] = value

    def stage(self, r):
        for target in self.edges:
            b = ('B', r, target)
            self.site(b)
            self.add(b, ('B', r - 1, target), 1)
        for x, incident in self.inc.items():
            for count in (1, 2):
                for edges in combinations(incident, count):
                    test = ('F', r, x, edges[0]) if count == 1 else ('G', r, x, edges)
                    self.site(test)
                    for f in incident:
                        self.add(test, ('B', r - 1, f), -1 if f in edges else 1)
                    self.add(test, ('bias',), 1 - (len(incident) - count))
                    if count == 1:
                        e = edges[0]
                        for f in self.edges:
                            if e != f and set(e).intersection(f):
                                b = ('B', r, f)
                                self.add(test, b, 1)
                                self.terms[b].append(test)

        # An identical set of potential relays from each oriented start.
        amplitude = 2 * max(2, max(map(len, self.inc.values()))) + 1
        for v in self.V:
            for e in self.inc[v]:
                by_step = defaultdict(list)
                for _, _, x, pair in self.group['G', r]:
                    if x == v or (self.separate and (sum(v)-sum(x)) % 2):
                        continue
                    q = ('Q', r, v, e, x, pair)
                    self.site(q)
                    self.add(q, ('G', r, x, pair), amplitude)
                    self.add(q, ('early' if x in self.E else 'late',),
                             int(e in pair) - amplitude)
                    for f in pair:
                        for z in by_step[f]:
                            if z[4] != x:
                                self.add(q, z, 1)
                        by_step[f].append(q)
                    f = ending(v, e, pair)
                    if f is not None:
                        for target in self.inc[v]:
                            if target not in (e, f):
                                block = ('B', r, target)
                                self.add(q, block, 1)
                                self.arrivals[block].append(q)

    def prepare(self):
        n = self.n
        quiet = self.index['silent',]
        sums = [0]*n
        for (a, b), w in self.offset.items():
            sums[a] += w
            sums[b] += w
        for i, w in enumerate(sums):
            if i != quiet and w:
                self.add(self.labels[i], ('silent',), -w)
        self.base = max(map(abs, self.offset.values())) + 4*len(self.edges) + 2
        if self.unit is None:
            return None
        unit = self.unit
        k = self.base*unit
        rows = [[k]*n for _ in range(n)]
        for i in range(n):
            rows[i][i] = 0
        for (a, b), w in self.offset.items():
            rows[a][b] = rows[b][a] = k - w*unit
        assert all(sum(row) == (n-1)*k for i, row in enumerate(rows) if i != quiet)
        return State(0, tuple(map(tuple, rows)))

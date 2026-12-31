"""Fresh local roles in a single-use field. No shape test, origin or colouring here."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import State, scale, step
from lattice import neighbours, parity


class Panel:
    def __init__(self, points, first=0):
        self.vertices = sorted(points)
        self.early = [x for x in self.vertices if parity(x) == first]
        self.late = [y for y in self.vertices if parity(y) != first]
        self.edges = [(x, y) for x in self.early for y in self.late if y in neighbours(x)]
        inc = {x: [e for e in self.edges if x in e] for x in points}
        self.offsets, self.indices, self.layers = {}, {}, {}
        self.inputs = {}
        for tag in ('silent', 't', 'g', 'bias'):
            self.site(tag)
        for x in self.vertices:
            self.site(('place', x))
        for x in self.early:
            self.site(('red', x))

        for e in self.edges:
            self.make('live', e, {('place', x): 1 for x in e}, 2)
        for x in self.vertices:
            self.make('H', x, {('live', e): 1 for e in inc[x]}, 3)
        for e in self.edges:
            h = {('H', x): 1 for x in e}
            self.make('at_least_one', e, {('live', e): 2, **h}, 3)
            self.make('both', e, {('live', e): 1, **h}, 3)
        for x in self.vertices:
            self.make('L', x, {('both', e): 1 for e in inc[x]}, 2)
            self.make('Z', x, {('H', x): -4, **{('at_least_one', e): 1 for e in inc[x]}}, 2)
        for e in self.edges:
            self.make('early_Z', e, {('live', e): 1, ('Z', e[0]): 1}, 2)
            self.make('late_Z', e, {('live', e): 1, ('Z', e[1]): 1}, 2)
        for x in self.vertices:
            tag = 'late_Z' if x in self.early else 'early_Z'
            self.make('C', x, {(tag, e): 1 for e in inc[x]}, 1)
            self.make('B', x, {('C', x): 1, ('L', x): 1}, 2)
        for e in self.edges:
            self.make('pass', e, {('live', e): 2, **{('B', x): -1 for x in e}}, 1)
            self.make('signal', e, {('pass', e): 1, ('red', e[0]): 1}, 2)
        for y in self.late:
            self.make('seen', y, {('signal', e): 1 for e in inc[y]}, 1)
        self.labels = tuple(self.indices)
        self.n = len(self.labels)
        loads = [[0]*self.n for _ in self.labels]
        for (i, j), w in self.offsets.items():
            loads[i][j] = loads[j][i] = w
        for i in range(1, self.n):
            loads[i][0] = loads[0][i] = -sum(loads[i])
            assert sum(loads[i]) == 0
        self.base = 1+max(max(map(abs, row)) for row in loads)
        scalar = scale(self.n)
        self.initial = State(0, tuple(tuple((self.base-w)*scalar if i != j else 0
                                            for j, w in enumerate(row))
                                      for i, row in enumerate(loads)))

    def site(self, key):
        assert key not in self.indices
        self.indices[key] = len(self.indices)

    def make(self, family, key, weights, minimum):
        name = family, key
        self.site(name)
        self.layers.setdefault(family, []).append(name)
        self.inputs.setdefault(family, set()).update(weights)
        for k, w in {**weights, 'bias': 1-minimum}.items():
            i, j = self.indices[k], self.indices[name]
            assert i < j and (i, j) not in self.offsets
            self.offsets[i, j] = w

    def visit(self, state, forced=(), available=(), lower=(), raise_=()):
        stimuli = [-1]*self.n
        for key in available:
            stimuli[self.indices[key]] = 0
        for key in (*forced, *raise_):
            stimuli[self.indices[key]] = 1
        for key in lower:
            stimuli[self.indices[key]] = -1
        return step(state, stimuli)

    def present(self, state):
        return {key for j, key in enumerate(self.labels) if state.pulses >> j & 1}

    def recall(self, state, roles, lower=()):
        state = self.visit(state, ('t',))
        return self.visit(state, ('bias',), roles, lower)

    def operation(self, state, names, *, withhold=(), inhibit=(), force=()):
        inputs = set().union(*(self.inputs[name] for name in names))
        previous = self.recall(state, inputs, lower=withhold)
        recipients = [key for name in names for key in self.layers[name]]
        return self.visit(previous, ('g',), recipients, inhibit, force)

    def exchange(self, state, tag, a, b):
        """Exchange the increments, leave the preparation and pulses untouched."""
        i, j = self.indices[tag, a], self.indices[tag, b]
        order = list(range(self.n))
        order[i], order[j] = j, i
        init = self.initial.loads
        after = tuple(tuple(init[u][v]+state.loads[p][q]-init[p][q]
                            for v, q in enumerate(order))
                      for u, p in enumerate(order))
        return State(state.pulses, after)

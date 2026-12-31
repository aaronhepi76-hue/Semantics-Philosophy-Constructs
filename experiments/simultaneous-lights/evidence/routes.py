"""Prepared ring of ordinary sites. Contacts never receive chosen pairs or step signs."""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import State, drive, scale, step


@dataclass(frozen=True)
class Ring:
    n: int
    cap: int | None
    rival: bool
    nodes: tuple
    index: dict
    unit: int
    blank: State
    baseline: int

    def amount(self, state, site):
        return Fraction(drive(state, self.index[site]), (len(self.nodes) - 1) * self.unit)

    def link(self, state, left, right):
        return Fraction(state.loads[self.index[left]][self.index[right]], self.unit)

    def group(self, prefix, mask=-1):
        return tuple(prefix + str(i) for i in range(self.n) if mask >> i & 1)

    def mask(self, state, prefix):
        return sum(1 << i for i, label in enumerate(self.group(prefix))
                   if state.pulses >> self.index[label] & 1)

    def active(self, state):
        return {x for i, x in enumerate(self.nodes) if state.pulses >> i & 1}

    def visit(self, state, high=(), mid=()):
        intensities = [-1] * len(self.nodes)
        for x in high:
            intensities[self.index[x]] = 1
        for x in mid:
            assert intensities[self.index[x]] == -1
            intensities[self.index[x]] = 0
        return step(state, intensities)

    def contacts(self, a, b, source):
        group = self.group
        return [(group('V', a), ()), (group('V', b) + ('H',), group('U')),
                (('H',), group('P') + group('J')),
                (('H',) if self.rival else group('S'), group('E')), ((), ()),
                (() if source is None else ('S' + str(source),), ()),
                ((), group('E') + group('X')), ((), group('V'))]

    def before(self, a, b):
        state = self.blank
        for high, mid in self.contacts(a, b, None)[:5]:
            state = self.visit(state, high, mid)
        assert state.pulses == 0
        return state

    def transmit(self, state, source):
        assert not state.pulses
        for high, mid in self.contacts(0, 0, source)[5:]:
            state = self.visit(state, high, mid)
            yield state

    def change(self, state, changes):
        rows = [list(row) for row in state.loads]
        for a, b, delta in changes:
            i, j = self.index[a], self.index[b]
            amount = delta * self.unit
            assert i != j and int(amount) == amount
            rows[i][j] += int(amount)
            rows[j][i] += int(amount)
            assert rows[i][j] >= 0
        return State(state.pulses, tuple(map(tuple, rows)))


def symmetries(ring):
    for s, k in ((1, 1), (-1, 0)):
        def move(label):
            if len(label) == 1:
                return label
            delta = -1 if s == -1 and label[0] in 'EPJ' else 0
            return label[0] + str((k + s * int(label[1:]) + delta) % ring.n)
        perm = [ring.index[move(label)] for label in ring.nodes]
        assert sorted(perm) == list(range(len(perm)))
        for i, j in combinations(range(len(perm)), 2):
            loads = ring.blank.loads
            assert loads[perm[i]][perm[j]] == loads[i][j]


@lru_cache(None)
def layout(n, cap, rival=False):
    assert n >= 7 and (n % 2 if cap is None else 2 <= cap <= (n + 1) // 2)
    sites = tuple(p + str(i) for p in 'VUSXEPJ' for i in range(n)) + ('H', 'Z')
    ix = {v: i for i, v in enumerate(sites)}
    d = len(sites) - 1
    unit = scale(d + 1)
    delta = [[0] * len(sites) for _ in sites]

    def post(a, b, offset):
        i, j = ix[a], ix[b]
        assert i != j and delta[i][j] == 0
        delta[i][j] = delta[j][i] = -offset

    low, high = (0, 2) if cap is None else (cap, 3 * cap - 3)
    for place in range(n):
        name = str(place)
        post('U'+name, 'V'+name, 1)
        post('X'+name, 'S'+name, 1)
        post('X'+name, 'V'+name, -3)
        post('E'+name, 'P'+name, 1 if rival else -1)
        post('E'+name, 'J'+name, -1 if rival else 1)
        weights = {}
        for j in range(n):
            distance = min((place - j) % n, (j - place - 1) % n)
            size = 1 if cap is None else max(0, cap - 1 - distance)
            weights[j] = (-1)**distance * size
        guard = 1 + 2 * sum(map(abs, weights.values()))
        for j, w in weights.items():
            incident = j in (place, (place + 1) % n)
            post('E'+name, 'S'+str(j), int(incident) - 1)
            post('E'+name, 'V'+str(j), int(incident))
            for kind in 'PJ':
                post(kind+name, 'U'+str(j), w)
                post(kind+name, 'V'+str(j), w + guard * incident)
        post('P'+name, 'H', -2 * guard - low)
        post('J'+name, 'H', -2 * guard - high)
    base = 3 + max(sum(map(abs, row)) for row in delta)
    for i, node in enumerate(sites[:-1]):
        eta = {'V': -2, 'E': int(not rival)}.get(node[0], 0)
        delta[i][-1] = delta[-1][i] = eta - sum(delta[i])
        assert sum(delta[i]) == eta
    # Q repetitions of an isolated pair add Q to that link and zero elsewhere.
    rows = [[0] * len(sites) for _ in sites]
    for i, j in combinations(range(len(sites)), 2):
        repetitions = base + delta[i][j]
        assert repetitions == base + delta[j][i] and repetitions > 0
        rows[i][j] = rows[j][i] = repetitions * unit
    ring = Ring(n, cap, rival, sites, ix, unit, State(0, tuple(map(tuple, rows))), base)
    symmetries(ring)
    return ring

"""The examiner supplies contacts, interventions, copies and descriptions."""
from fractions import Fraction
from itertools import combinations
import json

from field import State, blank, drive, scale, step


def bits(*ports):
    """Ports are indexed from zero internally."""
    return sum(1 << p for p in set(ports))


def on(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def frame(state, high=0, medium=0, law='share'):
    n = len(state.loads)
    assert high & medium == 0 and 0 <= (high | medium) < 2**n
    intensities = tuple(1 if high >> i & 1 else 0 if medium >> i & 1 else -1
                        for i in range(n))
    return step(state, intensities, law)


def force(state, masks, law='share'):
    for mask in masks:
        state = frame(state, mask, law=law)
    return state


def all_middle(state):
    return step(state, (0,) * len(state.loads))


def edges(state):
    return tuple(row[j] for i, row in enumerate(state.loads) for j in range(i))


def label(mask, alphabet='123456789'):
    return ''.join(alphabet[i] for i in on(mask)) or '-'


def change(state, patch):
    """Absolute simultaneous replacements, preserving symmetry."""
    rows = [list(row) for row in state.loads]
    for (i, j), value in patch.items():
        assert i != j and value >= 0
        rows[i][j] = rows[j][i] = value
    return State(state.pulses, tuple(map(tuple, rows)))


def changed_edges(before, after):
    return {(i, j): after.loads[i][j] for i, j in combinations(range(len(before.loads)), 2)
            if before.loads[i][j] != after.loads[i][j]}


def value(state, i):
    n = len(state.loads)
    return str(Fraction(drive(state, i), scale(n) * (n - 1)))


def totals(masks, n):
    return tuple(sum(mask & key == key for mask in masks)
                 for key in [*[1 << i for i in range(n)],
                             *[bits(i, j) for i, j in combinations(range(n), 2)]])


def emit(result):
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))

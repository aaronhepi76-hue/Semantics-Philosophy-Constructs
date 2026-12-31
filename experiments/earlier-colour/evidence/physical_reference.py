"""Independent replay of agenda/which-neighbour at 107bd1a.

The supplied geometry, offsets and clock determine who is eligible. A pulse
must follow from the actual strengths at that visit. A wrong pre-write drive,
a changed read after an extra round, or a delivery from an impossible source
would challenge the construction. The correction predicts late F pulses and
no extra writes on two full pictures. A calculation from the pictures alone
could also reproduce the final deliveries. Only ordinary schedules run here.

Run with python3 -ISB physical_reference.py >physical_reference.json
"""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
from math import lcm


def _rounds(n):
    m = n if n % 2 else n // 2
    return (m - 1) // 2


@lru_cache(maxsize=4)
def _prepare(n):
    edges = [(i, (i + delta) % n) for i in range(n) for delta in (-1, 1)]
    colours = tuple(f"S{i}{c}" for i in range(n) for c in "rb")
    later = tuple(f"X{i}" for i in range(n))
    blocks = tuple(f"B{i}-{j}" for i, j in edges)
    forced = tuple(f"F{i}-{j}" for i, j in edges)
    deliveries = tuple(f"D{i}-{j}{c}" for i, j in edges for c in "rb")
    receivers = tuple(f"Y{i}{c}" for i in range(n) for c in "rb")
    names = ("g", "h", "a", "t", "L") + colours + later + blocks + forced + deliveries + receivers
    ix = {name: k for k, name in enumerate(names)}
    assert len(ix) == len(names) == 13 * n + 5
    W = [[0] * len(names) for _ in names]

    def connect(left, right, value):
        u, v = ix[left], ix[right]
        assert u != v and W[u][v] == W[v][u] == 0
        W[u][v] = W[v][u] = value

    for i, j in edges:
        b, f = f"B{i}-{j}", f"F{i}-{j}"
        connect(b, "a", 2)
        connect(b, f"X{j}", -1)
        connect(f, b, -2)
        connect(f, f"B{i}-{(2*i-j) % n}", 1)
        connect(f, f"B{(2*j-i) % n}-{j}", 1)
        for c in "rb":
            s, delivery = f"S{i}{c}", f"D{i}-{j}{c}"
            connect(b, s, -1)
            connect(delivery, s, 1)
            connect(delivery, b, -1)
            connect(delivery, f"Y{j}{c}", 1)
    for name in names:
        if name != "L":
            connect(name, "L", -sum(W[ix[name]]))
            assert sum(W[ix[name]]) == 0

    # One integer unit of strength is represented by this many ticks.
    # Thus 1/(b-1) is exactly representable for every firing group size b>=2.
    unit = lcm(*range(1, len(names)))
    K = max(abs(w) for row in W for w in row) + _rounds(n) + 3
    initial = tuple(tuple(0 if j == i else (K - w) * unit
                          for j, w in enumerate(row)) for i, row in enumerate(W))
    return ix, unit, initial, (colours, blocks, forced, deliveries, receivers)


def _clock(n, A, X, red, rounds, roles):
    colours, blocks, forced, deliveries, receivers = roles
    old = tuple(f"S{i}" + ("r" if red & (1 << i) else "b")
                for i in range(n) if A & (1 << i))
    new = tuple(f"X{i}" for i in range(n) if X & (1 << i))
    yield ("g",) + old, ()
    yield ("t",), ()
    yield ("a",) + new, colours
    yield ("g",), blocks
    for _ in range(rounds):
        yield ("h",), forced
        yield ("g",), blocks
    yield ("t",), ()
    yield (), blocks + colours
    yield (), deliveries
    yield (), receivers


def _run(n, A, X, red, rounds):
    if n < 3 or not (0 <= A < 1 << n and 0 <= X < 1 << n and red & A == red):
        raise ValueError("Require n>=3, n-bit pictures, and red a subset of A")
    if rounds is None:
        rounds = _rounds(n)
    if rounds < 0:
        raise ValueError("Negative number of rounds")
    ix, unit, initial, roles = _prepare(n)
    d = len(ix) - 1
    strength = [list(row) for row in initial]
    previous = set()
    visits = []
    for high, allowed in _clock(n, A, X, red, rounds, roles):
        fired, drives = set(high), {}
        for site in allowed:
            j = ix[site]
            row = strength[j]
            # The diagonal is zero. Count the other pulsing sites only.
            count = len(previous) - (j in previous)
            total = sum(row)
            incident = sum(row[k] for k in previous)
            drives[site] = Fraction(count * total - d * incident, d * unit)
            if drives[site] > 0:
                fired.add(site)
        visits.append((fired, drives))
        previous = {ix[site] for site in fired}
        if len(previous) >= 2:
            gain = unit // (len(previous) - 1)
            for j, k in combinations(previous, 2):
                strength[j][k] += gain
                strength[k][j] += gain
    return visits, strength


def trace(n, A, X, red, rounds=None):
    """Return (fired names, exact pre-write drives for allowed sites) by visit.

    Bit i represents position i. Red is a subset of the first picture A.
    Every other occupied place in A is blue. X has no colour data.
    """
    return _run(n, A, X, red, rounds)[0]


# Examiner's checks follow. No source sets enter _run or _clock.
def _mask(places):
    return sum(1 << i for i in places)


def _film(n, old, new, routes):
    A, X = _mask(old), _mask(new)
    assert {i for i, j in routes} == set(old)
    assert {j for i, j in routes} == set(new)
    R = _rounds(n)
    ix, unit, initial, _ = _prepare(n)
    d = len(ix) - 1
    all_steps = {(i, j) for i in range(n) for j in range(n)
                 if (j - i) % n in (1, n - 1)}
    blocked = {f"B{i}-{j}" for i, j in all_steps - set(routes)}
    compulsory = {f"F{i}-{j}" for i, j in routes if sum(k == i for k, _ in routes) == 1}
    usual, weights = _run(n, A, X, 0, R)
    extra, later_weights = _run(n, A, X, 0, R + 2)
    assert extra[:4 + 2*R] == usual[:4 + 2*R]
    changed = weights != later_weights
    assert changed == (A != (1 << n) - 1)
    for name, k in ix.items():
        joint = sum(name in sites and len(sites) > 1 for sites, _ in extra)
        assert sum(later_weights[k]) - sum(initial[k]) == joint * unit
    B = [extra[3 + 2*r][0] - {"g"} for r in range(R + 3)]
    F = [set()] + [extra[2 + 2*r][0] - {"h"} for r in range(1, R + 3)]
    assert B[R:] == [blocked] * 3
    assert F[R+1:] == [compulsory] * 2
    assert all(a <= b for sequence in (B, F) for a, b in zip(sequence, sequence[1:]))
    for i, j in all_steps:
        assert usual[3][1][f"B{i}-{j}"] == 2 - (i in old) - (j in new)

    for bits in range(1 << len(old)):
        red = _mask(i for k, i in enumerate(old) if bits & (1 << k))
        colour = {i: "r" if red & (1 << i) else "b" for i in old}
        S = {f"S{i}{colour[i]}" for i in old}
        D = {f"D{i}-{j}{colour[i]}" for i, j in routes}
        Y = {f"Y{j}{colour[i]}" for i, j in routes}
        for r in (R, R + 2):
            v = trace(n, A, X, red, r)
            assert v[0][0] == {"g"} | S and v[1] == ({"t"}, {})
            assert v[2][0] == {"a"} | {f"X{j}" for j in new} | S
            assert all(value == Fraction(site in S, d) for site, value in v[2][1].items())
            assert v[3:-4] == extra[3:4 + 2*r]
            assert v[-4] == ({"t"}, {})
            assert v[-3][0] == blocked | S
            assert all(v[-3][1][site] == Fraction(2, d) for site in S)
            assert v[-2][0] == D and v[-1][0] == Y
    return dict(n=n, old=old, later=new, colours=1 << len(old), rounds=R,
                first_complete_B=B.index(blocked), first_complete_F=F.index(compulsory),
                F_added_next=sorted(F[R+1] - F[R]), pairs_changed_after_extra=changed,
                blue_deliveries=sorted(usual[-2][0]))


def _eight():
    # 135 -> 024, only 3 red. Hand checks use d=108.
    short, ordinary, more = [trace(8, 42, 21, 8, r) for r in range(3)]
    assert short[-2][0] - ordinary[-2][0] == {"D1-2b", "D3-4r"}
    assert ordinary[4][0] == {"h", "F1-0", "F5-4"}
    assert ordinary[4][1]["F3-2"] == 0
    assert ordinary[5][1]["B1-2"] == 1 and ordinary[5][1]["B3-2"] == 0
    assert ordinary[5][1]["B0-1"] == Fraction(3, 108)
    assert ordinary[-3][1]["B1-2"] == Fraction(1, 108)
    assert ordinary[-3][1]["B3-2"] == 0
    assert ordinary[-2][1]["D1-2b"] == 0 and ordinary[-2][1]["D3-2r"] == 1
    assert more[6][1]["F3-2"] == 2
    # B1-2 joined B7-0, so two competitors now contribute to F1-0.
    assert more[6][1]["F1-0"] == 2 + Fraction(14, 108)
    assert more[7][1]["B1-2"] == 2 + Fraction(4, 108)
    assert ordinary[-2:] == more[-2:]
    # 1357 -> 0246. Swapping alternating colours hides the change at Y.
    a, b = [trace(8, 170, 85, red) for red in (34, 136)]
    assert a[-2][0] != b[-2][0] and a[-1] == b[-1]
    return dict(red_3_Y_by_round=[sorted(v[-1][0]) for v in (short, ordinary, more)],
                first_B12_drive=str(ordinary[5][1]["B1-2"]),
                read_B12_drive=str(ordinary[-3][1]["B1-2"]),
                second_F32_drive=str(more[6][1]["F3-2"]),
                hidden_change_1357_0246=[sorted(v[-2][0]) for v in (a, b)],
                shared_receipt=sorted(a[-1][0]))


def _check():
    cases = [
        (4, [1], [0], [(1, 0)]),
        (8, [], [], []),
        (8, [1, 3], [0, 2], [(1, 0), (3, 2)]),
        (8, [1, 3], [2, 4], [(1, 2), (3, 4)]),
        (8, [1, 3, 7], [0, 2, 4], [(7, 0), (1, 2), (3, 4)]),
        (8, [1, 3, 5], [0, 2, 4], [(1, 0), (3, 2), (5, 4)]),
        (8, [1, 3, 5], [2, 4, 6], [(1, 2), (3, 4), (5, 6)]),
        (8, [1, 3, 5, 7], [0, 2, 4, 6],
         [(i, (i+s) % 8) for i in (1, 3, 5, 7) for s in (-1, 1)]),
        (8, list(range(8)), list(range(8)),
         [(i, (i+s) % 8) for i in range(8) for s in (-1, 1)]),
        (12, [1, 3, 5, 7, 9], [0, 2, 4, 6, 8], [(i, i-1) for i in range(1, 10, 2)]),
        (16, [1, 3, 5, 6, 8, 10, 12, 15], [0, 2, 4, 7, 9, 11, 13, 14],
         [(1, 0), (3, 2), (5, 4), (6, 7), (8, 9), (10, 11), (12, 13), (15, 14)]),
        (16, [1, 3, 5, 8, 10, 12, 14, 15], [0, 2, 4, 6, 7, 9, 11, 13],
         [(1, 2), (3, 4), (5, 6), (8, 7), (10, 9), (12, 11), (14, 13), (15, 0)]),
    ]
    for n in (3, 5, 7):
        old = [2*i % n for i in range(n-1)]
        new = [(i+1) % n for i in old]
        cases.append((n, sorted(old), sorted(new), list(zip(old, new))))
    for left in (-1, 1):
        for right in (-1, 1):
            old = [1, 3, 6, 8]
            new = [1+left, 3+left, 6+right, 8+right]
            cases.append((10, old, new, list(zip(old, new))))
    films = [_film(*case) for case in cases]
    return dict(films=films, colourings=sum(f["colours"] for f in films),
                checked_rounds=["R", "R+2"], eight=_eight())


if __name__ == "__main__":
    print(json.dumps(_check(), sort_keys=True, indent=2))

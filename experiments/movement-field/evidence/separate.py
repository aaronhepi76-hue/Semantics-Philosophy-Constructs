"""Independent exact replay of the alternating field, followed by an arc-distance test.

Run python3 -ISB separate.py.  The checks use the film geometry only after replay.
"""

import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations


def add_group(table, group):
    """Apply a simultaneous clique increment. Unchanged tuple rows can be shared."""
    if len(group) < 2:
        return table
    unit = Q(1, len(group) - 1)
    result = list(table)
    for i in group:
        row = list(table[i])
        for j in group:
            if i != j:
                row[j] += unit
        result[i] = tuple(row)
    return tuple(result)


@cache
def prepared(n):
    """One common static history per size. Every contact here is forced."""
    A, B, C, R, F, Y, W, Z = range(n, n+8)
    table = ((0,) * (n+8),) * (n+8)
    for i, j in combinations(range(n), 2):
        group = (i, j, F) if j-i in (1, n-1) else (i, j)
        table = add_group(table, group)
    for i in range(n):
        for others in [(A,), (B,), (Y,), (W,), (A,C,F), (C,Z,F), (F,), (F,)]:
            table = add_group(table, (i,) + others)
    D = n+7
    for pair in [(Y,W)]*2 + [(Y,F)]*(2*D-n-2) + [(B,R)]*2:
        table = add_group(table, pair)
    return table


def contacts(n, film, cue):
    """High sites, intermediate sites. No dependence on the field's responses."""
    A, B, C, R, F, Y, W, Z = range(n, n+8)
    ring = range(n)
    yield ({"A": A, "B": B}[cue],), ()
    for i in film:
        yield (i,), (A,B)
    yield (), ()
    yield (A,C), ()
    for _ in range(n-1):
        yield (A,B), ring
    yield (A,R), ()
    yield (B,C,F,Y,W,Z), ring
    yield (), ring
    yield (Z,), (Y,)
    yield (A,B,Z), ()
    yield (), ring
    yield (W,), (Y,)
    yield (), ()
    yield (W,), ()
    yield (F,), (Y,)


def replay(n, film, cue):
    table = prepared(n)
    load = list(map(sum, table))
    pulses = frozenset()
    yield pulses, table, {}
    for high, intermediate in contacts(n, film, cue):
        drives = {}
        for i in intermediate:
            mean = Q(load[i], n+7)
            drives[i] = sum(mean - table[i][j] for j in pulses if j != i)
        pulses = frozenset(high).union(i for i, d in drives.items() if d > 0)
        table = add_group(table, pulses)
        if len(pulses) > 1:
            for i in pulses:
                load[i] += 1
        yield pulses, table, drives


def stages(n, film, cue):
    """Yield (pulse set, symmetric table) after the static clear and each contact."""
    for pulses, table, _ in replay(n, film, cue):
        yield pulses, table


def check_preparation(n):
    A, B, C, R, F, Y, W, Z = range(n, n+8)
    q = prepared(n)
    third = Q(n,3)
    helpers = {(A,C): third, (A,F): third, (B,R): 2, (C,F): 2*third,
               (C,Z): third, (F,Z): third, (F,Y): n+12, (Y,W): 2}
    for i in range(n):
        assert q[i][n:] == (Q(4,3), 1, Q(2,3), 0, Q(11,3), 1, 1, Q(1,3))
        assert sum(q[i]) == n+7
        for j in range(i+1, n):
            assert q[i][j] == (Q(1,2) if min(j-i, n-j+i) == 1 else 1)
    for i, j in combinations(range(n, n+8), 2):
        assert q[i][j] == helpers.get((i,j), 0)
    assert [sum(q[i]) for i in (A,B,Y)] == [2*n, n+2, 2*(n+7)]
    assert q == tuple(zip(*q)) and all(row[i] == 0 for i, row in enumerate(q))
    for transform in (lambda i: i+1, lambda i: -i):
        p = [transform(i) % n if i < n else i for i in range(n+8)]
        assert q == tuple(tuple(q[i][j] for j in p) for i in p)


def arcs(n, blocked, seeds):
    """Measure distances on each of the two open arcs; a seedless arc is a gap."""
    layers = [set() for _ in range(n-1)]
    gap = set()
    a, b = sorted(blocked)
    for arc in (range(a+1,b), range(b+1,a+n)):
        origins = [s for s in arc if s % n in seeds]
        for i in arc:
            if origins:
                layers[min(abs(i-s) for s in origins)].add(i % n)
            else:
                gap.add(i % n)
    return layers, gap


def check_film(n, film, cue, counts):
    D = n+7
    A, B, C, R, F, Y, W, Z = range(n, n+8)
    ring = set(range(n))
    trace = list(replay(n, film, cue))
    first = 0 if cue == "B" else 1
    blocked, seeds = set(film[first::2]), set(film[1-first::2])
    layers, gap = arcs(n, blocked, seeds)
    left, right = sorted(blocked)
    N, G = right-left not in (1,n-1), bool(gap)
    a, b, c, d = film
    same = (b-a) % n == (d-c) % n
    assert same == (N and not G)
    P = (ring - blocked) | {B,C,F,Y,W,Z}
    expected = [set(), {B if first == 0 else A}]
    expected.extend({i, A if i in blocked else B} for i in film)
    expected.extend([set(), {A,C}])
    expected.extend({A,B} | layer for layer in layers)
    expected.extend([{A,R}, P, blocked if N else set(), {Y,Z} if N else {Z},
                     {A,B,Z}, gap, {Y,W} if G else {W}, set(), {W},
                     {Y,F} if same else {F}])
    for t, ((pulse, _, _), wanted) in enumerate(zip(trace, expected, strict=True)):
        assert pulse == wanted, (n, film, cue, t, pulse, wanted)

    # Independent increments predicted by the distances, including merged arrivals.
    delta = [int(i in film) for i in range(n)]
    hA = [int(i in blocked) for i in range(n)]
    hB = [int(i in seeds) for i in range(n)]
    neighbours = [{(i-1) % n, (i+1) % n} for i in range(n)]
    for t, layer in enumerate(layers):
        prev = layers[t-1] if t else set()
        counts["double_arrival_layers"] += int(len(layer) == 2)
        counts["meetings"] += sum(neighbours[i] <= prev for i in layer)
        for i in ring:
            if not t:
                value = Q(2*delta[i], D) - hA[i]
            else:
                ell = len(prev - {i})
                r = len(neighbours[i] & prev)
                e = Q(ell, 1+len(prev)) if i in prev else 0
                value = Q(-1,3) + Q(r,2) + Q((ell+2)*delta[i],D) - hA[i] - hB[i] - e
            assert trace[8+t][2][i] == value, (n, film, cue, t, i)
            counts["propagation_drives"] += 1
        for i in layer:
            delta[i] += 1
            hA[i] += Q(1, 1+len(layer))
            hB[i] += Q(1, 1+len(layer))

    for i in ring:
        assert trace[-9][2][i] == Q(2,3) + Q(2*delta[i],D) - hA[i]
        test_N, test_G = trace[-8][2][i], trace[-5][2][i]
        if i in blocked:
            r = len(neighbours[i] - blocked)
            assert test_N == Q(-5,3) + Q(r,2) + 1 - Q(3,D)
            assert test_G <= Q(1,3) + Q(6,D) - 1 < 0
        else:
            assert test_N <= Q(-5,3) + (delta[i]+1)*Q(D-4,D) - hB[i] < 0
            assert test_G == Q(1,3) + Q(3*(delta[i]+1),D) - hA[i] - hB[i] - Q(2,D-4)
        counts["later_visual_drives"] += 3
    for t, site, flag in [(-7, Z, N), (-4, W, G), (-1, F, same)]:
        assert trace[t][1][Y][site] - trace[t-1][1][Y][site] == int(flag)
    assert trace[-1][2][Y] == Q(1+N+G,D) - Q(1,D-4) - G
    row = trace[-1][1][Y]
    gains = {F: same, Z: N, W: G}
    for j, prior in enumerate(trace[0][1][Y]):
        shared = Q(1,D-4) if j in P and j != Y else 0
        assert row[j] - prior == shared + gains.get(j, 0)
    assert sum(row) == 2*D + 1 + N + G + same
    counts["runs"] += 1
    counts["snapshots"] += len(trace)
    counts[f"N{int(N)}G{int(G)}"] += 1
    return trace[6][1], row, Y in trace[-1][0]


def check_size(n):
    check_preparation(n)
    counts = Counter()
    tables = {cue: defaultdict(set) for cue in "AB"}
    rows = {cue: set() for cue in "AB"}
    for film in permutations(range(n), 4):
        a, b, c, d = film
        if (b-a) % n not in (1,n-1) or (d-c) % n not in (1,n-1):
            continue
        results = []
        for cue in "AB":
            table, row, final = check_film(n, film, cue, counts)
            tables[cue][table].add(film)
            rows[cue].add(row)
            results.append((row, final))
        assert results[0][0] != results[1][0] and results[0][1] == results[1][1]
        counts["films"] += 1
    assert counts["films"] == 4*n*(n-3)
    for cue in "AB":
        assert len(tables[cue]) == 2*n*(n-3) and len(rows[cue]) == n*(n-2)
        for group in tables[cue].values():
            x, y = group
            assert x == y[2:] + y[:2]
    films = counts.pop("films")
    return {"films": films, "postfilm_tables_per_cue": len(tables["A"]),
            "final_Y_rows_per_cue": len(rows["A"]), "both_cues": counts}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    checks = {n: check_size(n) for n in range(5,13)}
    totals = sum((c["both_cues"] for c in checks.values()), Counter())
    print(json.dumps({"by_size": checks, "films": sum(c["films"] for c in checks.values()),
                      "both_cues": totals}, indent=2, sort_keys=True))

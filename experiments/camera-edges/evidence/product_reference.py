"""Exhaustive finite check for how-far.md §3 and the product controls, ed5689c.

Before the run. Compare the proposed ck threshold and 1+(2**m-1)**c
classes with complete response tables built from paths. A blocked positive,
an unexpected old obligation, an early distinction (including a named exit),
or a different partition would refute the corresponding prediction.
Assume the granted velocities, arbitrary exterior, and finite superposition
of paths in ONE case. Sources and destinations can recur. Only one path
is marked. Merge the possible endpoints over cases and retain conflict.
No inference about larger sizes, acquisition, or exclusive motion.

Run with python3 -ISB product_reference.py. No project imports or data.
"""

from functools import reduce
from itertools import product
import json
from operator import and_, or_


def add(p, v):
    return p[0] + v[0], p[1] + v[1]


def planes(sites):
    # Bit t indexes the dark subset with binary code t. Double the table
    # by leaving the next site available, then darkening that site.
    dark, weights = {}, [1]
    for j, point in enumerate(sites):
        shift = 1 << j
        dark = {x: b | (b << shift) for x, b in dark.items()}
        dark[point] = ((1 << shift) - 1) << shift
        weights = [lo | (hi << shift)
                   for lo, hi in zip(weights + [0], [0] + weights)]
    assert sum(weights) == (1 << (1 << len(sites))) - 1
    return dark, weights


def differences(rows, weights):
    # A row contains the entire truth table for each output atom. Compare
    # every row to one fixed row. No hash or sampled signature replaces it.
    changed = 0
    for row in rows:
        for x, y in zip(rows[0], row):
            changed |= x ^ y
    first = next(n for n, w in enumerate(weights) if changed & w)
    return first, changed & weights[first], len(set(rows))


def check(c, k, m):
    L = m + c * (k - 1) + 2
    N = 4 * (c + 1) * L
    q, S, w, u = (N, N), (0, 0), (-1, 0), (N + 1, 0)
    frame = set(product(range(N + 1), repeat=2))
    corner = set(product(range(N // 2, N + 1), repeat=2))
    p = {(i, a): ((i + 1) * L, (c - i) * L - a)
         for i in range(c) for a in range(m)}
    assert len(set(p.values())) == c * m and set(p.values()) <= frame - corner

    def b(i, r, a):
        return N - i * (k - 1) - r, N - 1 - a

    base = []
    blocks = {}
    for i in range(c):
        moves = [S]
        for r in range(1, k):
            x, y = b(i, r, 0)
            v = (x - p[i, 0][0], y - p[i, 0][1])
            moves.append(v)
            assert min(v) > N // 2
            assert all(add(t, v) not in frame for t in corner)
            for (j, a), t in p.items():
                hit = add(t, v)
                if j == i:
                    assert hit == b(i, r, a) and hit in corner
                elif j > i:
                    assert hit[0] - N >= L - c * (k - 1)
                else:
                    assert hit[1] - N >= L - m
        base.append(tuple(moves))
        for a in range(m):
            blocks[p[i, a]] = {p[i, a]} | {b(i, r, a) for r in range(1, k)}

    landings = set().union(*blocks.values())
    assert len(landings) == c * k * m
    assert not landings & {q, add(q, w)}
    moving = [v for moves in base for v in moves[1:]]
    assert len(set(moving)) == c * (k - 1)
    extras = [(v, u) for v in moving + [w]]
    cases = base + extras
    assert all(add(t, u) not in frame and (t[0] - u[0], t[1]) not in frame
               for t in frame)

    # Backwards: test each potential new light with NO optional old lights.
    # A witness for each bright endpoint can be added to any other paths
    # without touching a dark endpoint. Thus full lighting of the complement
    # and a sparse sample are equivalent, as are all intermediate samples.
    # Forwards: only sources without an exit contribute a dark restriction.
    # Test every compulsory old source for each case, including the corner.
    obligations, mark = [], []
    for n, moves in enumerate(cases):
        for x, y in frame:
            assert any((t := (x - dx, y - dy)) in corner or t not in frame
                       for dx, dy in moves)
        clauses = {}
        for t in corner.union(p.values()):
            ends = {add(t, v) for v in moves}
            if ends <= frame:
                clauses[t] = ends
        obligations.append(clauses)
        mark.append({add(q, v) for v in moves})
        expected = {p[n, a]: blocks[p[n, a]] for a in range(m)} if n < c else {}
        assert clauses == expected

    # Build the Boolean support from the paths, independently of D.
    endpoints = set().union(*mark)
    visible = endpoints & frame
    assert visible == {q, add(q, w)} and len(endpoints) == len(moving) + 3
    sites = sorted(visible.union(*(e for d in obligations for e in d.values())))
    assert set(sites) == landings | visible
    dark, weights = planes(sites)
    all_tests = sum(weights)

    def available(t):
        return all_tests ^ dark[t] if t in frame else all_tests

    can_leave = [{x: reduce(or_, map(available, ends)) for x, ends in d.items()}
                 for d in obligations]

    def merge(live, indices, report):
        conflict = all_tests ^ reduce(or_, (live[n] for n in indices), 0)
        out = {}
        for t in sorted(report):
            permitted = reduce(or_, (live[n] for n in indices if t in mark[n]), 0)
            out[t] = available(t) if permitted == all_tests else permitted & available(t)
        return (conflict, *out.values())

    optional = list(p.values())
    histories = [{x for j, x in enumerate(optional) if h >> j & 1}
                 for h in range(1 << len(optional))]
    full, restricted, missing = [], [], []
    control = (c, k, m) == (2, 2, 1)
    for old in histories:
        live = [reduce(and_, (mask for x, mask in d.items() if x in old or x in corner),
                       all_tests) for d in can_leave]
        full.append(merge(live, range(len(cases)), endpoints))
        restricted.append(merge(live, range(c), visible))
        if control:
            missing.append(merge(live, [n for n in range(len(cases)) if n != c],
                                 endpoints))

    first, cuts, count = differences(full, weights)
    restricted_result = differences(restricted, weights)
    conflict_result = differences([(row[0],) for row in restricted], weights)
    assert (first, cuts, count) == restricted_result == conflict_result

    # Only now compare with the predictions, including *every* dark
    # superset of each challenge. All one-site restorations are in the
    # exhaustive table. No challenge has a distinguishing proper subset.
    def code(points):
        return sum(1 << sites.index(t) for t in points)

    challenges = []
    minimal = 0
    for choice in product(range(m), repeat=c):
        required = {p[i, a] for i, a in enumerate(choice)}
        test = set().union(*(blocks[t] for t in required))
        minimal |= 1 << code(test)
        challenges.append((required, reduce(and_, (dark[t] for t in test))))
    assert first == c * k and cuts == minimal and cuts.bit_count() == m ** c
    assert count == 1 + (2 ** m - 1) ** c
    assert len({tuple(x & cuts for x in row) for row in full}) == count
    for old, row, limited in zip(histories, full, restricted):
        killed = reduce(or_, (tests for req, tests in challenges if req <= old), 0)
        rest = available(q) & ~killed
        assert row == (0, *(rest if t == q else available(t) for t in sorted(endpoints)))
        assert limited == (killed, *(rest if t == q else 0 for t in sorted(visible)))

    if control:
        threshold, leaked, _ = differences(missing, weights)
        bit = 1 << code(blocks[p[0, 0]])
        assert threshold == k and leaked == bit
        lost = add(q, base[0][1])
        for old, row, original in zip(histories, missing, full):
            delta = {t for t, a, b in zip(sorted(endpoints), row[1:], original[1:])
                     if (a ^ b) & bit}
            assert delta == ({lost} if p[0, 0] in old else set())
            assert not row[0] and row[1 + sorted(endpoints).index(q)] & bit

    return [c, k, m, len(histories), len(sites), 1 << len(sites), first,
            cuts.bit_count(), count]


if __name__ == "__main__":
    sizes = list(product((1, 2, 3), (2, 3), (1, 2))) + [(2, 2, 3)]
    rows = [check(*params) for params in sorted(sizes)]
    print('{"columns":["c","k","m","histories","sites","dark_subsets",'
          '"first_difference","minimal_tests","functions"],')
    print(' "rows":[\n  ' + ',\n  '.join(map(json.dumps, rows)) + '\n ],')
    print(' "same_counts_and_minimal_tests_without_supplements":'
          '["conflict","conflict_and_visible"],')
    print(' "removed_v01_pair_2_2_1":"Only q+v(0,1) varies at two dark contacts."}')

"""Exhaust receipt multisets and check examples by rational addition.

Use python3 -ISB. Each digit denotes a recipient, C the common partner.
Known length includes empty receipts. One opportunity per site per cycle
returns all counts to zero, except in the stated Pasch control. These are
examiner calculations using the complete activity law, without field pulses.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, pairwise
import json
from math import comb, lcm


SIX_CYCLES = (("123", "123", "123", "1", "2", "3"),
              ("12", "12", "13", "13", "23", "23"))
PASCH = (("123", "145", "246", "356"), ("124", "135", "236", "456"))


def direct(sites, history):
    """Accumulate a fraction on every active pair, omitting zero entries."""
    g = Counter()
    for group in history:
        assert group == "".join(i for i in sites if i in group)
        for a, b in combinations(group + "C", 2):
            g[a + b] += Fraction(1, len(group))
    assert sum(g[i + "C"] for i in sites) == sum(bool(group) for group in history)
    for i in sites:
        assert sum(x for edge, x in g.items() if i in edge) == sum(i in u for u in history)
    return g


def codes(sites, limit):
    """Give each edge one base-B digit. No sum of <= limit groups can carry."""
    scale = lcm(*range(1, len(sites) + 1))
    base = limit * scale + 1
    edges = [i + j for i, j in combinations(sites + "C", 2)]
    weights = {}
    for size in range(len(sites) + 1):
        for members in combinations(sites, size):
            group = "".join(members)
            code = 0
            for i, j in edges:
                code *= base
                if i in group and (j == "C" or j in group):
                    code += scale // size
            weights[group] = code
            # Check every digit against a separate fractional calculation.
            g = direct(sites, [group])
            for edge in reversed(edges):
                code, digit = divmod(code, base)
                assert digit == scale * g[edge]
            assert code == 0
    assert len(set(weights.values())) == len(weights) == 2 ** len(sites)
    return weights


def exhaust(m, limit):
    sites = "123456"[:m]
    weights = codes(sites, limit)
    multisets, tables, collisions = [], [], []
    for k in range(limit + 1):
        sums = sorted(map(sum, combinations_with_replacement(weights.values(), k)))
        assert len(sums) == comb(2 ** m + k - 1, k)
        multisets.append(len(sums))
        # Sorting permits exact equality without storing every history.
        repeated = Counter(x for x, y in pairwise(sums) if x == y)
        tables.append(len(sums) - repeated.total())
        del sums
        if not repeated:
            continue
        witnesses = {x: [] for x in repeated}
        for word in combinations_with_replacement(weights, k):
            x = sum(weights[group] for group in word)
            if x in witnesses:
                witnesses[x].append(word)
        for x, words in witnesses.items():
            assert len(set(words)) == len(words) == repeated[x] + 1
            g = direct(sites, words[0])
            assert all(direct(sites, word) == g for word in words[1:])
            collisions.append({"k": k, "multisets": words, "G": g})
    return {"multisets": multisets, "tables": tables, "collisions": collisions}


def boundary(sites, history, control=False):
    """Compute successes and the table after removing changes fixed by m,k."""
    table = direct(sites, history)
    counts = dict.fromkeys(sites, 0)
    trace = []
    for t, group in enumerate(history, 1):
        for i in group:
            counts[i] += 1
        offered = sites
        if control:
            offered = "3" if t == 1 else ""
        for i in offered:
            if counts[i]:
                counts[i] -= 1
                table[i + "C"] += len(sites) - 1
                table[i + "S"] += 1
        if not control:
            assert not any(counts.values())
        trace.append(tuple(counts.values()))
    return table, trace


def difference(left, right):
    return {e: left[e] - right[e] for e in left.keys() | right.keys() if left[e] != right[e]}


def examples():
    # Same receipt totals at each site. Compare G despite zero counts.
    left, right = ("12", "34"), ("13", "24")
    gl, gr = direct("1234", left), direct("1234", right)
    assert gl != gr and Counter("".join(left)) == Counter("".join(right))
    tl, _ = boundary("1234", left)
    tr, _ = boundary("1234", right)
    assert difference(tl, tr) == difference(gl, gr)
    assert boundary("1234", left[::-1])[0] == tl
    distinct = {"histories": [left, right], "G_left_minus_right": difference(gl, gr)}

    trades = {}
    for m in (3, 4, 5, 6):
        sites = "123456"[:m]
        left, right = PASCH if m == 6 else SIX_CYCLES
        assert len(left) == len(right) and Counter(left) != Counter(right)
        g = direct(sites, left)
        assert g == direct(sites, right)
        assert boundary(sites, left) == boundary(sites, right)
        trades[m] = {"histories": [left, right], "common_G": g}

    # Keep the written Pasch orders but give only one early opportunity.
    # Then offer four activities at site 3 without further receipts.
    tl, xl = boundary("123456", PASCH[0], control=True)
    tr, xr = boundary("123456", PASCH[1], control=True)
    assert xl[-1] == (2, 2, 1, 2, 2, 2) and xr[-1] == (2, 2, 2, 2, 2, 2)
    assert difference(tl, tr) == {"3C": 5, "3S": 1}
    outcomes = []
    for trace in (xl, xr):
        available = trace[-1][2]
        successes = []
        for _ in range(4):
            successes.append(int(available > 0))
            available -= successes[-1]
        outcomes.append(successes)
    assert outcomes == [[1, 0, 0, 0], [1, 1, 0, 0]]
    control = {"site_3_counts": [[row[2] for row in trace] for trace in (xl, xr)],
               "table_left_minus_right": difference(tl, tr),
               "next_site_3_successes": outcomes}
    return {"distinct_at_zero_counts_m4": distinct, "trades_at_zero_counts": trades,
            "Pasch_only_site_3_once_in_cycle_1": control}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    grid = {m: exhaust(m, k) for m, k in ((2, 6), (3, 6), (4, 5), (5, 5))}
    print(json.dumps({"by_m_from_k_zero": grid, **examples()},
                     default=str, indent=2, sort_keys=True))

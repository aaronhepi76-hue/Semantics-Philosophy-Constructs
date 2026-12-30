"""Finite checks of agenda/representation/access.md with repairs.md.

Compare proposed classes with actual responses to a fixed family of common
continuations. Preparations, table edits and comparisons belong to the examiner.
All numbers are in sixtieths, including writes by groups of two to five.
"""

from functools import cache
from itertools import combinations, product
import json
from math import comb, gcd, lcm


UNIT = 60
GRID = (0, 12, 20, 30, 45, 60)


def groups(n):
    return [g for k in range(n + 1) for g in combinations(range(n), k)]


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def extend(tables, writes):
    return {add(q, w) for q in tables for w in writes}


def row_write(d, neighbours):
    """Write from a group containing the tested site and these neighbours."""
    return tuple(UNIT // len(neighbours) if j in neighbours else 0 for j in range(d))


def margin(row, cue):
    """Cross multiply the means outside and inside the cue. Positive fires."""
    outside = sum(x for j, x in enumerate(row) if j not in cue)
    inside = sum(row[j] for j in cue)
    return outside * len(cue) - inside * (len(row) - len(cue))


def probes(d, depth):
    # Enumerate every possible row preparation, merging equal increments.
    # Then force a cue WITHOUT the tested site and give it intermediate input.
    # For a fixed cue keep one actual preparation per distinct change in margin.
    writes = [row_write(d, g) for g in groups(d)]
    prepared = {(0,) * d}
    for _ in range(depth):
        prepared = extend(prepared, writes)
    tests = [(cue, p) for cue in groups(d)[1:-1]
             for p in {margin(x, cue): x for x in prepared}.values()]

    @cache
    def responses(row):
        return tuple(margin(add(row, p), cue) > 0 for cue, p in tests)

    return responses, len(tests)


@cache
def ceilings(row):
    d = len(row)
    scale = lcm(*range(1, d))
    result = []
    for cue in groups(d)[1:-1]:
        a = len(cue)
        c = a * sum(row) - d * sum(row[j] for j in cue)
        result.append(-((-c * scale) // (UNIT * gcd(a * scale, d))))
    return tuple(result)


def normalized(q):
    base = min(q)
    return tuple(x - base for x in q)


def compare(tables, rows, depth, edited):
    observe, tests = probes(len(rows[0]), depth)
    by_test, by_claim = {}, {}
    count = 0
    for q in tables:
        count += 1
        field = tuple(tuple(q[j] for j in r) for r in rows)
        record = tuple(map(observe, field))
        claim = tuple(map(ceilings, field)) if edited else normalized(q)
        assert by_test.setdefault(record, claim) == claim, ("probe collision", q)
        assert by_claim.setdefault(claim, record) == record, ("divergence", q)
    return dict(cases=count, classes=len(by_claim), prep_depth=depth, tests_per_site=tests)


def edited_updates(d):
    # Every row of the edited grid and every possible additive write. Other
    # sites may also change. The prediction is coordinatewise, so work by row.
    writes = [row_write(d, g) for g in groups(d)]
    for row in product(GRID, repeat=d):
        for w in writes:
            updated = add(row, w)
            predicted = add(ceilings(row), ceilings(w))
            assert ceilings(updated) == predicted, (row, w)
            for cue, value in zip(groups(d)[1:-1], predicted, strict=True):
                assert (margin(updated, cue) > 0) == (value > 0), (row, w, cue)
    return len(GRID) ** d * len(writes)


def uncleared(n, rows, writes):
    # Every two-mask history from blank, including shorter ones by padding.
    states = {(add(first, writes[p]), p) for first in set(writes.values()) for p in writes}
    neighbours = [tuple(j for j in range(n) if j != i) for i in range(n)]

    @cache
    def description(q, p):
        positive = []
        for i, edges in enumerate(rows):
            row = tuple(q[j] for j in edges)
            cue = tuple(k for k, j in enumerate(neighbours[i]) if j in p)
            if margin(row, cue) > 0:
                positive.append(i)
        return normalized(q), tuple(positive)

    classes = {}
    for q, p in states:
        key = description(q, p)
        transitions = []
        for inputs in product(range(3), repeat=n):
            pulse = tuple(i for i, x in enumerate(inputs) if x == 2 or (x == 1 and i in key[1]))
            transitions.append((pulse, description(add(q, writes[pulse]), pulse)))
        assert classes.setdefault(key, transitions) == transitions, (q, p)
    return dict(states=len(states), classes=len(classes), transitions=len(states) * 3**n)


def fields(n, limit):
    edges = list(combinations(range(n), 2))
    rows = [[j for j, edge in enumerate(edges) if i in edge] for i in range(n)]
    m = len(edges)
    writes = {g: tuple(UNIT // (len(g) - 1) if i in g and j in g else 0
                       for i, j in edges) for g in groups(n)}
    tables = {(0,) * m}
    growth = []
    scale = lcm(*range(1, n - 1))
    for t in range(limit + 1):
        if t:
            tables = extend(tables, set(writes.values()))
        size = len(set(map(normalized, tables)))
        assert comb(t + m, m) - comb(t, m) <= size <= (scale * t + 1)**m - (scale * t)**m
        if n == 3:
            assert size == 1 + 3 * t * (t + 1) // 2
        growth.append(size)
    # Empty frames allow every shorter history at the final depth as well.
    reachable = compare(tables, rows, (n - 2) * limit, False)
    assert reachable["classes"] == growth[-1]
    edited = compare(product(GRID, repeat=m), rows, 3, True)
    edited["row_updates"] = edited_updates(n - 1)
    return dict(n=n, growth=growth, reachable=reachable, edited=edited,
                uncleared=uncleared(n, rows, writes))


def five_site_rows():
    # Here the predicted unit varies with cue size (1/3 or 2/3).
    # Exhaust one row, leaving every other row unobserved.
    result = compare(product(GRID, repeat=4), [range(4)], 5, True)
    result["row_updates"] = edited_updates(4)
    return result


def delay(n, r):
    # Only the two ends of 12 can differ. Check 1, since exchanging 1 and 2
    # permutes all masks. Row coordinates start with neighbours 2, 3.
    d = n - 1
    base = ((d - 1) * r * UNIT,) + (0,) * (d - 1)
    extra = (UNIT,) + (0,) * (d - 1)
    masks = [(cue, row_write(d, cue) if includes_site else (0,) * d)
             for cue in groups(d) for includes_site in (False, True)]
    prefixes = {base}
    counts = []
    for t in range(1, r + 1):
        # The first step after clearing always ties. At step t+1, test every
        # prefix through t-1 and every last mask, including its own write.
        counts.append(len(prefixes) * len(masks))
        separated = False
        for q, (cue, w) in product(prefixes, masks):
            row = add(q, w)
            if (margin(row, cue) > 0) != (margin(add(row, extra), cue) > 0):
                assert t == r, (n, r, t, q, cue)
                separated = True
        if t < r:
            prefixes = extend(prefixes, {w for _, w in masks})
    witness = add(base, (0, r * UNIT) + (0,) * (d - 2))
    assert separated and margin(witness, (1,)) == 0
    assert margin(add(witness, extra), (1,)) == UNIT
    return dict(n=n, r=r, first=r + 1, prefix_mask_counts=counts)


def three_sites():
    observe, _ = probes(2, 3)
    # The three edges in order are 12, 13, 23. Check every row of each pair.
    def lone_link(x):
        return observe((x, 0)), observe((x, 0)), observe((0, 0))
    assert lone_link(30) != lone_link(60)
    assert lone_link(30) == lone_link(45)
    # Force 13 then 2 and test 1. For the absolute reset of 12, cue 1 and test 2.
    after_pair = [margin((x, UNIT), (0,)) for x in (30, 60)]
    after_reset = [margin((0, x), (0,)) for x in (30, 0)]
    assert after_pair == after_reset == [30, 0]
    return dict(half_vs_unit=after_pair, reset=after_reset)


if __name__ == "__main__":
    result = dict(unit=UNIT, grid=GRID, three_site_margins=three_sites(),
                  fields=[fields(3, 6), fields(4, 4)], five_site_rows=five_site_rows(),
                  delay=[delay(n, r) for n in (3, 4, 5) for r in range(1, 5)])
    print(json.dumps(result, separators=(",", ":")))

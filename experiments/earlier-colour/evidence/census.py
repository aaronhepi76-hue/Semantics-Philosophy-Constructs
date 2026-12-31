"""Finite checks for radius.md and vacancies.md. Run python3 -ISB census.py.

Every mask uses bit 0 for position 0. The movement table does not use the
cycle argument, the vacancy formula or any round rule.
"""

import json
from collections import Counter, defaultdict
from itertools import product
from math import gcd, prod


def movements(n):
    """Choose dark, step back, or step forward at each earlier position."""
    table = {}
    counts = Counter()
    sources = [0] * n

    def visit(i, a, b):
        if i == n:
            key = a, b
            counts[key] += 1
            if key in table:
                table[key] = tuple(x | y for x, y in zip(table[key], sources))
            else:
                table[key] = tuple(sources)
            return
        visit(i + 1, a, b)
        for j in ((i - 1) % n, (i + 1) % n):
            if b & (1 << j):
                continue
            sources[j] = 1 << i
            visit(i + 1, a | (1 << i), b | (1 << j))
            sources[j] = 0

    visit(0, 0, 0)
    return table, counts


def films(n):
    """Map (earlier, later) to the n predecessor masks, zero where unlit."""
    return movements(n)[0]


def proposed_radius(n, k, whole_b):
    q = n // 2
    if k == n - 1:
        return q if n % 2 and not whole_b else 0
    if not whole_b:
        return min(k, q if n % 2 else q - 1)
    m = k if n % 2 else min(k, q - 1)
    r = min(m - (m % 2 == 0), q)
    return 0 if r == 1 else r


def radius_census(n, table):
    by_count = {k: [] for k in range(2, n)}
    both = (1 << (n - 1)) | 2
    for (a, b), s in table.items():
        if not a & 1 and b & 1 and a & both == both:
            by_count[a.bit_count()].append((a, b, s[0]))
    assert all(by_count.values())

    def add(groups, view, film):
        first = groups.setdefault(view, film)
        if first[2] != film[2]:
            return first, film

    rows = {k: {"k": k, "eligible": len(group)} for k, group in by_count.items()}
    examples = []
    for whole_b, label in ((False, "local"), (True, "whole_B")):
        for r in range(n // 2 + 1):
            visible = sum(1 << i for i in range(n) if min(i, n - i) <= r)
            pooled = {}
            pooled_pair = None
            bound = 0
            for k, group in by_count.items():
                fixed = {}
                fixed_pair = None
                # Keep the count out of the pooled key, even across k values.
                for a, b, source in group:
                    view = a & visible, b if whole_b else b & visible
                    film = a, b, source
                    fixed_pair = add(fixed, view, film) or fixed_pair
                    pooled_pair = add(pooled, view, film) or pooled_pair
                predicted = proposed_radius(n, k, whole_b)
                bound = max(bound, predicted)
                for mode, pair, expected in (("exact", fixed_pair, predicted),
                                             ("range", pooled_pair, bound)):
                    assert (pair is None) == (r >= expected), (
                        n, label, mode, k, r, expected, pair)
                    if pair is None:
                        rows[k].setdefault(mode + "_" + label, r)
                if k in (2, n - 2, n - 1) and r + 1 == predicted:
                    examples.append(dict(k=k, view=label, radius=r, pair=fixed_pair))
    return {"radii": list(rows.values()), "one_short": examples}


def runs(n, a):
    """Return the later lists of incomplete runs and the full later cycles."""
    d = gcd(n, 2)
    cycles = [[(i + 2 * j) % n for j in range(n // d)] for i in range(d)]
    full_b = red = 0
    lists = []
    for cycle in cycles:
        if all(a & (1 << i) for i in cycle):
            full_b |= sum(1 << ((i + 1) % n) for i in cycle)
            continue
        # Start immediately after a dark position, so no run wraps.
        cut = next(j for j, i in enumerate(cycle) if not a & (1 << i)) + 1
        slots = []
        for i in cycle[cut:] + cycle[:cut]:
            if a & (1 << i):
                if not slots:
                    slots.append((i - 1) % n)
                if len(slots) % 2 == 0:
                    red |= 1 << i
                slots.append((i + 1) % n)
            elif slots:
                lists.append(slots)
                slots = []
    return lists, full_b, red


def verify_films(n, a, group, counts, lists, full_b):
    """Check the actual vacancy choices and source masks, including repeats."""
    full_count = full_b.bit_count() // (n // gcd(n, 2))
    seen = set()
    for b, sources in group.items():
        assert counts[a, b] == 2 ** full_count, (n, a, b, full_count)
        expected = [0] * n
        for i in range(n):
            if full_b & (1 << i):
                expected[i] = (1 << ((i - 1) % n)) | (1 << ((i + 1) % n))
        holes = []
        for slots in lists:
            hole, = (j for j, i in enumerate(slots) if not b & (1 << i))
            holes.append(hole)
            for j, i in enumerate(slots):
                if j != hole:
                    expected[i] = 1 << ((i + (1 if j < hole else -1)) % n)
        assert tuple(expected) == sources, (n, a, b, expected, sources)
        seen.add(tuple(holes))
    assert len(seen) == len(group) == prod(map(len, lists)), (n, a, lists)
    return full_count


def patterns(lists, full_b, t):
    """Compute signatures and film multiplicities from the surviving stretches."""
    factors = []
    for slots in lists:
        # A stretch is identified by the targets before it in this list.
        before = 0
        sizes = Counter()
        for i in slots:
            if t & (1 << i):
                before |= 1 << i
            else:
                sizes[before] += 1
        factors.append(sizes)
    result = Counter()
    for choice in product(*(f.items() for f in factors)):
        forward = sum(mask for mask, _ in choice)
        # Each signature lists targets allowing i-1, then those allowing i+1.
        result[t ^ forward, forward | (t & full_b)] += prod(size for _, size in choice)
    return result, [len(f) for f in factors]


def measured(n, group, t, red):
    """Group the direct films by projected source sets and by colour sets."""
    positions = [i for i in range(n) if t & (1 << i)]
    result = Counter()
    colours = set()
    for b, sources in group.items():
        if b & t != t:
            continue
        minus = plus = 0
        for i in positions:
            if sources[i] & (1 << ((i - 1) % n)):
                minus |= 1 << i
            if sources[i] & (1 << ((i + 1) % n)):
                plus |= 1 << i
        result[minus, plus] += 1
        colours.add(tuple((bool(sources[i] & red), bool(sources[i] & ~red))
                          for i in positions))
    return result, len(colours)


def vacancy_census(n, table, counts):
    by_earlier = defaultdict(dict)
    for (a, b), sources in table.items():
        by_earlier[a][b] = sources
    assert len(by_earlier) == 1 << n
    classes = defaultdict(Counter)
    best = {"patterns": 0}
    histogram = Counter()
    for a, group in by_earlier.items():
        lists, full_b, red = runs(n, a)
        full = verify_films(n, a, group, counts, lists, full_b)
        bucket = classes[full]
        bucket.update(earlier=1, films=len(group), movements=len(group) * 2 ** full)
        eligible = sum(1 << i for i in range(n)
                       if not a & (1 << i) and a & (1 << ((i - 1) % n))
                       and a & (1 << ((i + 1) % n)))
        t = eligible
        while True:
            predicted, factors = patterns(lists, full_b, t)
            actual, colours = measured(n, group, t, red)
            assert actual == predicted, (n, a, t, actual, predicted)
            assert len(actual) == colours == prod(factors), (n, a, t, factors)
            bucket.update(groups=1, groups_testing_full_cycle=int(bool(t & full_b)))
            histogram[len(actual)] += 1
            if len(actual) > best["patterns"]:
                best = dict(patterns=len(actual), earlier=a, targets=t,
                            films=actual.total(), factors=factors, red=red)
            if t == 0:
                break
            t = (t - 1) & eligible
    b, remainder = divmod(n, 3)
    expected = 3 * 2 ** (b - 2) if remainder == 1 else 2 ** b
    assert best["patterns"] == expected, (n, expected, best)
    return {"by_full_cycle_count": classes, "groups_by_patterns": histogram,
            "maximum_example": best}


def census(n):
    table, counts = movements(n)
    return dict(n=n, films=len(table), movements=counts.total(),
                **radius_census(n, table), **vacancy_census(n, table, counts))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps({
        "key": {
            "masks": "Integers, place zero in the low bit.",
            "radii": "eligible and exact use k lights. range pools 2 through k.",
            "one_short": "Selected exact counts. Each film is [earlier, later, sources at 0].",
            "groups": "Fixed earlier mask and target subset, including the empty subset.",
            "full_cycles": "Count occupied earlier step-two cycles, including both on even rings.",
            "factors": "Nonempty stretches per incomplete run after deleting the targets."
        },
        "rings": [census(n) for n in range(7, 12)]
    }, indent=2, sort_keys=True))

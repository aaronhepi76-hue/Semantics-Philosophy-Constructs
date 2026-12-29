"""Finite checks of reports/count-together/limits.md, without the Circle.

The proposed histories supply fields, never assignments. Enumerate all legal
bijections for each step. In the small searches generate all moves directly,
including swaps, and compare complete maps in rank order. A disjoint pair
would defeat the corresponding common-map argument in its stated range.
"""

import json
from collections import defaultdict
from itertools import accumulate, combinations, pairwise, product


def reports(field):
    """Check vacancies and reconstruct every bounded field with these sums."""
    assert 0 in field[::2] and 0 in field[1::2], field
    # Entry i covers i-1 and i, with the edge across zero first.
    sums = tuple(x + y for x, y in zip(field[-1:] + field[:-1], field))
    solutions = []
    for start in range(4):
        values = [start]
        for s in sums[1:]:
            values.append(s - values[-1])
        if values[-1] + start == sums[0] and all(0 <= x <= 3 for x in values):
            solutions.append(tuple(values))
    assert solutions == [field], (field, solutions)
    return sums[1::2], sums[::2]


def matchings(old, new, n):
    """List destinations in the order of the old sites, without using a cut."""
    choices = [tuple(y for y in new if abs(x - y) in (0, 1, n - 1)) for x in old]
    used = []

    def extend():
        if len(used) == len(old):
            yield tuple(used)
            return
        for y in choices[len(used)]:
            if y not in used:
                used.append(y)
                yield from extend()
                used.pop()

    yield from extend()


def trace(fields, k):
    sites = [tuple(i for i, x in enumerate(field) if x) for field in fields]
    assert all(len(row) == k for row in sites), sites
    paths = {x: (x,) for x in sites[0]}
    for old, new in pairwise(sites):
        maps = list(matchings(old, new, len(fields[0])))
        assert len(maps) == 1, (old, new, maps)
        paths = {y: paths[x] + (y,) for x, y in zip(old, maps[0])}
    return paths


def compare(n, histories, amounts, target):
    """Check the reports and derive both comparisons from the forced paths."""
    left, right = histories
    assert left[0] == right[0] and left[-1] == right[-1]
    k = len(left[0])
    paths, totals, views = [], [], []
    for history in histories:
        fields = []
        for t, sites in enumerate(history):
            strengths = amounts if t == 0 else {}
            fields.append(tuple(strengths.get(i, 2) if i in sites else 0 for i in range(n)))
        views.append([reports(field) for field in fields])
        path = trace(fields, k)
        paths.append(path)
        total = sum(fields[t][x] for t, x in enumerate(path[target][:-1]))
        assert fields[-1][target] == 2
        totals.append(total)
    changes = []
    for t, ((a, b), (c, d)) in enumerate(zip(*views, strict=True)):
        assert a == c, (histories, t, a, c)
        if b != d:
            changes.append(t)
    assert changes == list(range(1, len(left) - 1)), (histories, changes)
    assert all(paths[0][x][0] != paths[1][x][0] for x in left[-1]), paths
    count = len(left) - 1
    signs = ["above" if 2 * count > t else "below" if 2 * count < t else "equal" for t in totals]
    result = {"target": target, "incoming": 2, "previous_count": count,
              "previous_totals": totals, "comparisons": signs}
    return paths, result, views


def gap_patterns(m, k):
    # Every gap is one or two. Keep the least rotation of each gap sequence.
    for long in combinations(range(k), m - k):
        gaps = tuple(1 + (i in long) for i in range(k))
        if all(gaps <= gaps[i:] + gaps[:i] for i in range(1, k)):
            yield tuple(accumulate(gaps[:-1], initial=0))


def two_changes(m, cells):
    n = 2 * m
    opening = tuple(2 * i for i in cells)
    finish = tuple((x + 2) % n for x in opening)
    forward = tuple(x + 1 for x in opening)
    back = tuple((2 * i - ((i - 1) % m not in cells)) % n for i in cells)
    histories = ((opening, forward, finish, finish),
                 (opening, opening, back, finish))
    # At target 2 the second history should use the opening from the next
    # selected cell after cell zero.
    amounts = {x: 1 if x == 0 else 3 for x in opening}
    (a, b), result, _ = compare(n, histories, amounts, 2)
    for j, x in enumerate(opening):
        assert a[finish[j]] == (x, forward[j], finish[j], finish[j])
        assert b[finish[j - 1]] == (x, x, back[j], finish[j - 1])
    assert result["previous_totals"] == [5, 7], (m, cells, result)
    assert result["comparisons"] == ["above", "below"], result
    return result


def one_change(m, d):
    n = 2 * m
    opening = (*range(0, 2 * d, 2), *range(2 * d + 1, n - 2, 2), n - 2)
    middle = (*range(0, 2 * d, 2), *range(2 * d + 1, n, 2))
    shifted = tuple(2 * d if x == 2 * d + 1 else x for x in middle)
    finish = (0, *range(1, 2 * d, 2), *range(2 * d + 2, n, 2))
    histories = ((opening, middle, finish), (opening, shifted, finish))
    assert len(opening) == m
    paths, result, views = compare(n, histories, {0: 1, n - 2: 3}, 0)
    assert result["previous_totals"] == [5, 3], (m, d, result)
    assert result["comparisons"] == ["below", "above"], result
    for routes, sites in zip(paths, (middle, shifted), strict=True):
        prefixes = {p[1]: p[:2] for p in routes.values()}
        assert prefixes == {y: (x, y) for x, y in zip(opening, sites, strict=True)}
        candidates = {x: p for x, p in prefixes.items() if x in (0, 1, n - 1)}
        assert candidates == {0: (0, 0), n - 1: (n - 2, n - 1)}
    a, b = (v[1][1] for v in views)
    changed = [i for i in range(m) if a[i] != b[i]]
    assert changed == [d, d + 1], (m, d, changed)
    # Count the distance to the nearest endpoint of either changed sum.
    distance = min(min(x, n - x) for i in changed for x in (2 * i - 1, 2 * i))
    return result, distance


def constructions():
    cases = patterns = shifts = greatest_distance = 0
    two = one = None
    for m in range(3, 21):
        for k in range((m + 1) // 2, m):
            cases += 1
            layouts = list(gap_patterns(m, k))
            assert layouts, (m, k)
            for cells in layouts:
                assert len(cells) == k
                result = two_changes(m, cells)
                assert two is None or result == two
                two = result
                patterns += 1
        for d in range(1, m - 1):
            result, distance = one_change(m, d)
            assert one is None or result == one
            one = result
            greatest_distance = max(greatest_distance, distance)
            shifts += 1
    return {
        "m_inclusive": [3, 20],
        "two_consecutive_second_views": {
            "k": "ceil(m/2) through m-1",
            "m_k_pairs": cases,
            "gap_patterns_up_to_rotation": patterns,
            "all_cases": two,
        },
        "one_second_view": {
            "k": "m",
            "d": "1 through m-2",
            "m_d_pairs": shifts,
            "all_cases": one,
            "largest_distance_to_nearest_site_of_changed_sum": greatest_distance,
        },
    }


def all_steps(m, k):
    """Generate movements independently of the construction checks above."""
    n = 2 * m
    # For k=m exclude alternating positions. At uniform strength 2 those
    # fields are ambiguous. For k<m both kinds of vacancy are automatic.
    sites = [s for s in combinations(range(n), k)
             if k < m or len({x % 2 for x in s}) == 2]
    steps = {s: defaultdict(set) for s in sites}
    for s in sites:
        for moves in product((-1, 0, 1), repeat=k):
            destinations = tuple((x + dx) % n for x, dx in zip(s, moves))
            end = tuple(sorted(destinations))
            if end in steps:  # also excludes collisions
                steps[s][end].add(tuple(end.index(x) for x in destinations))
    return steps


def cells(sites):
    """Equal tuples mean equal counts, including repeats within a cell."""
    return tuple(x // 2 for x in sites)


def same_counts(steps):
    groups = defaultdict(list)
    for old, successors in steps.items():
        for new, maps in successors.items():
            groups[cells(old), cells(new)].append(maps)
    yield from groups.values()


def isolated(steps):
    # Hold both endpoints fixed. There is one map set per middle field.
    for successors in steps.values():
        groups = defaultdict(list)
        for mid, first in successors.items():
            for end, last in steps[mid].items():
                maps = {tuple(b[i] for i in a) for a in first for b in last}
                groups[cells(mid), end].append(maps)
        yield from groups.values()


def contrasts(m, k, groups, expect_disjoint):
    pairs = unequal = disjoint = 0
    for group in groups:
        for a, b in combinations(group, 2):
            pairs += 1
            unequal += a != b
            disjoint += a.isdisjoint(b)
    assert pairs and bool(disjoint) == expect_disjoint, (m, k, pairs, disjoint)
    return {"m": m, "k": k, "pairs": pairs, "unequal": unequal, "disjoint": disjoint}


def searches():
    sparse, single = [], []
    for m in range(3, 8):
        for k in range(1, m + 1):
            test_step = 2 * k <= m
            test_isolated = m <= 5 and (k < m or m == 3)
            if test_step or test_isolated:
                steps = all_steps(m, k)
                if test_step:
                    sparse.append(contrasts(m, k, same_counts(steps), 2 * k == m))
                if test_isolated:
                    single.append(contrasts(m, k, isolated(steps), k == m))
    return {
        "scope": "Uniform 2, unordered distinct feasible field histories. Compare sets of complete rank maps.",
        "one_step_same_cell_counts_at_both_ends": sparse,
        "two_steps_fixed_endpoints_same_middle_cell_counts": single,
    }


if __name__ == "__main__":
    print(json.dumps({"constructions": constructions(), "searches": searches()}, indent=2))

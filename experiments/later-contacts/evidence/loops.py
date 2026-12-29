"""Finite checks 3 and 4. Entries start at 1. Run python3 -ISB loops.py."""

import json
from collections import defaultdict
from itertools import combinations, permutations
from math import comb, factorial


def place(rows, p):
    return {(p[i - 1], p[j - 1]) for i, j in rows}


def extensions(matches, allowed=None):
    """Index only points extended by actual matches, including the empty test."""
    index = defaultdict(list)
    for p in matches:
        edges = tuple(e for e in enumerate(p, 1) if allowed is None or e in allowed)
        for k in range(len(edges) + 1):
            for points in combinations(edges, k):
                index[points].append(p)
    return dict(index)


def answers(matches):
    """One answer per name. No answers means conflict."""
    return tuple(col[0] if len(set(col)) == 1 else "open" for col in zip(*matches))


def witness(points, name, **histories):
    result = dict(points=dict(points), name=name)
    for label, tests in histories.items():
        result[label] = answers(tests[points])[name - 1] if points in tests else "conflict"
    return result


def loops(n):
    a = n // 2
    entries = range(1, n + 1)
    perms = list(permutations(entries))
    identity = {(i, i) for i in entries}
    places = {(i, i) for i in entries if i > a}
    late = {(1, 2)} | {(i, i) for i in entries if i != 1}
    tables = [place(late, q) for q in perms]

    def actual_fits(count):
        names = {(i, i) for i in range(1, count + 1)}
        fits = []
        for p in perms:
            rows = places | place(names, p)
            assert rows <= identity  # All fit before the late table arrives.
            if any(rows <= table for table in tables):
                fits.append(p)
        return fits

    full, dropped = actual_fits(a), actual_fits(a - 1)
    assert full == [p for p in perms if any(x > a for x in p[:a])]
    assert len(full) == factorial(n) - factorial(a) * factorial(n - a)
    assert dropped == perms
    left, right = extensions(full), extensions(dropped)
    assert left.keys() <= right.keys()
    assert len(right) == sum(comb(n, k)**2 * factorial(k) for k in range(n + 1))
    conflicts = right.keys() - left.keys()
    differences = []
    reverse_only = 0
    for points, fits in right.items():
        out = any(i <= a < j for i, j in points)
        back = any(j <= a < i for i, j in points)
        if out or back:
            assert left[points] == fits
            reverse_only += back and not out
            continue
        s = a - sum(i <= a for i, j in points)
        t = n - len(points) - s
        assert (points in left) == (s > 0 and t > 0)
        if points in left:
            changed = answers(left[points]) != answers(fits)
            assert changed == (s == t == 1)
            if changed:
                differences.append(points)
    conflict_at = min(map(len, conflicts))
    common_at = min(map(len, differences))
    assert conflict_at == min(conflict_at, common_at) == a
    assert common_at == n - 2
    blocked = tuple((i, i) for i in range(1, a + 1))
    shared = tuple((i, i) for i in entries if i not in (a, n))
    reverse = ((a + 1, 1),)
    assert blocked in conflicts and shared in differences
    assert answers(left[shared])[a - 1] == n and answers(right[shared])[a - 1] == "open"
    assert left[reverse] == right[reverse] and len(left[reverse]) == factorial(n - 1)
    result = dict(n=n, before_each=len(perms), full=len(full), dropped=len(dropped),
                  tests=len(right), reverse_only=reverse_only, conflicts=len(conflicts),
                  common_differences=len(differences), first_conflict=conflict_at,
                  first_difference=min(conflict_at, common_at), first_common_difference=common_at)
    if n == 6:
        result["witnesses"] = [witness(p, a, full=left, dropped=right)
                               for p in (blocked, shared, reverse)]
    return result


def leaf_matches(label):
    leaves = tuple(map(int, label))
    others = tuple(i for i in range(1, 9) if i not in leaves)

    def rows(group):
        return {(i, 9 if i in group else i) for i in range(1, 10)}

    words, physical = rows(leaves), rows(range(1, 5))
    matches = []
    for a in permutations(range(1, 5)):
        for b in permutations(range(5, 9)):
            mapping = dict(zip(leaves + others + (9,), a + b + (9,)))
            p = tuple(mapping[i] for i in range(1, 10))
            assert place(words, p) == physical
            matches.append(p)
    assert len(set(matches)) == len(matches) == factorial(4)**2
    return matches


def leaves():
    histories = {label: leaf_matches(label) for label in ("1234", "1256", "1237")}
    edges = {k: {e for p in ps for e in enumerate(p, 1)} for k, ps in histories.items()}
    comparisons = []
    for x, y in (("1234", "1256"), ("1256", "1237"), ("1234", "1237")):
        assert set(histories[x]).isdisjoint(histories[y])
        assert edges[x] - edges[y] and edges[y] - edges[x]  # Single-point conflicts exist.
        # Every common point must occur individually on both sides. Still check
        # that the entire set of points extends to a match on each side.
        allowed = edges[x] & edges[y]
        left, right = (extensions(histories[k], allowed) for k in (x, y))
        assert left.keys() == right.keys()
        differences = [p for p in left if answers(left[p]) != answers(right[p])]
        result = dict(left=x, right=y, common_tests=len(left), differences=len(differences),
                      single_points_invalidating_one=len(edges[x] ^ edges[y]))
        if (x, y) == ("1234", "1237"):
            shared = ((1, 1), (2, 2), (3, 3))
            assert shared in differences and min(map(len, differences)) == 3
            result["witness"] = witness(shared, 4, left=left, right=right)
            assert answers(left[shared])[3] == 4 and answers(right[shared])[3] == "open"
        else:
            assert not differences
        comparisons.append(result)
    return dict(centre=9, matches_each=len(histories["1234"]), comparisons=comparisons)


if __name__ == "__main__":
    print(json.dumps(dict(loops=[loops(n) for n in range(3, 7)], leaves=leaves()), indent=2))

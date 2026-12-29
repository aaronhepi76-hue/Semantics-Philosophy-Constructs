"""Finite checks of the two bounds. Names and places are numbered from zero."""

import json
from itertools import combinations, permutations, product
from math import comb, factorial, perm


def profile(matches, n, bound):
    """All point sets through the bound, with a reply for each requested name."""
    replies = {}
    for size in range(bound + 1):
        # Non-injections give conflict for every history.
        for names in combinations(range(n), size):
            for places in permutations(range(n), size):
                points = tuple(zip(names, places))
                live = [p for p in matches if all(p[i] == j for i, j in points)]
                if not live:
                    replies[points] = ("conflict",) * n
                else:
                    replies[points] = tuple(
                        col[0] if len(set(col)) == 1 else "open" for col in zip(*live)
                    )
    assert len(replies) == sum(comb(n, s) * perm(n, s) for s in range(bound + 1))
    return replies


def recover_any(candidates, replies):
    """Point to the proposed prefix and inspect just the next direction."""
    k = max(0, len(candidates[0]) - 2)
    return {p for p in candidates
            if replies[tuple(enumerate(p[:k]))][k] in (p[k], "open")}


def recover_rows(candidates, replies):
    """Exclude a proposal only by a conflicting or contrary response."""
    def survives(p):
        for points, answers in replies.items():
            if all(p[i] == j for i, j in points):
                if any(a not in (p[i], "open") for i, a in enumerate(answers)):
                    return False
        return True
    return {p for p in candidates if survives(p)}


def arbitrary(n):
    candidates = list(permutations(range(n)))
    k = max(0, n - 2)
    count = 0
    for size in range(len(candidates) + 1):
        for subset in combinations(candidates, size):
            assert recover_any(candidates, profile(subset, n, k)) == set(subset)
            count += 1
    assert count == 2 ** factorial(n)
    return dict(n=n, points=k, sets_recovered=count)


def matches(candidates, words, places):
    """After renaming, the rows that overlap must agree on their result."""
    def fits(p):
        for inputs, result in words.items():
            key = tuple(p[i] for i in inputs)
            if key in places and places[key] != p[result]:
                return False
        return True
    return {p for p in candidates if fits(p)}


def movements(n):
    candidates = list(permutations(range(n)))
    k = min(1, max(0, n - 2))
    tables = [{(i,): y for i, y in enumerate(row) if y != n}
              for row in product(range(n + 1), repeat=n)]
    distinct = set()
    for words, places in product(tables, repeat=2):
        actual = matches(candidates, words, places)
        assert recover_rows(candidates, profile(actual, n, k)) == actual
        distinct.add(frozenset(actual))
    assert len(tables) == (n + 1) ** n
    return dict(n=n, points=k, pairs_recovered=len(tables) ** 2,
                distinct_sets=len(distinct))


def parity(p):
    return sum(a > b for a, b in combinations(p, 2)) % 2


def orientations(n, k):
    """Build both tables, including repeated inputs and outsiders."""
    core = set(range(k + 2))
    forward, reverse = {}, {}
    for args in product(range(n), repeat=k):
        if len(set(args)) == k and set(args) <= core:
            rest = sorted(core.difference(args))
            if parity(args + tuple(rest)):
                rest.reverse()
            forward[args], reverse[args] = rest
        else:
            forward[args] = reverse[args] = args[0]
    if k == 1:
        assert [forward[i,] for i in range(3)] == [1, 2, 0]
        assert [reverse[i,] for i in range(3)] == [2, 0, 1]
    return forward, reverse


def sharp(n, arity=None):
    candidates = list(permutations(range(n)))
    k = n - 2 if arity is None else arity
    core = k + 2
    classes = [set(), set()]
    for p in candidates:
        if all(i < core for i in p[:core]):
            classes[parity(p[:core])].add(p)
    if arity is None:
        actual = classes
        recover = recover_any
    else:
        forward, reverse = orientations(n, k)
        actual = [matches(candidates, words, forward) for words in (forward, reverse)]
        assert actual == classes
        recover = recover_rows
    even, odd = [profile(group, n, k) for group in actual]
    assert [recover(candidates, replies) for replies in (even, odd)] == actual
    changed = [pts for pts in even if even[pts] != odd[pts]]
    first = min(changed, key=len)
    assert len(first) == k
    assert len(changed) == comb(core, k) * perm(core, k)
    for pts in changed:
        assert all(i < core and j < core for i, j in pts)
        assert "conflict" not in even[pts] + odd[pts]
    name = next(i for i in range(n) if even[first][i] != odd[first][i])
    witness = ", ".join(f"{i}->{j}" for i, j in first)
    return dict(n=n, core=core, matches_each=len(actual[0]), point_sets=len(even),
                differing_sets=len(changed), first_difference=len(first),
                witness=f"{witness} gives {name}->{even[first][name]} (even), "
                        f"{name}->{odd[first][name]} (odd)")


if __name__ == "__main__":
    print(json.dumps(dict(
        arbitrary=[arbitrary(n) for n in range(1, 4)],
        parity=[sharp(n) for n in range(3, 7)],
        partial_movements=[movements(n) for n in range(1, 4)],
        orientations=[dict(arity=k, **sharp(k + 2 + outsiders, k))
                      for k in (1, 2) for outsiders in (0, 2)],
    ), indent=2))

"""One complete blank list. Run with python3 -ISB blank.py > blank.json."""

import json
from itertools import combinations, permutations
from math import comb


def tests(n, matches):
    # Coordinates 0..n-1 name old words, then old places, then blank entries.
    # Fix the old places in order. Every match gets every independent blank.
    places = tuple(range(n))
    worlds = {words + places + blank for words in matches for blank in matches}
    edges = {(i, j): {v for v in worlds if v[i] == v[j]}
             for i, j in combinations(range(3 * n), 2) if i // n != j // n}
    assert len(worlds) == len(matches) ** 2 and len(edges) == 3 * n * n
    for k in range(n):
        for points in combinations(edges, k):
            # One blank placement must satisfy all points in the same test.
            surviving = worlds.intersection(*(edges[e] for e in points))
            yield points, frozenset(v[:n] for v in surviving)


def acts(matches):
    assert matches
    return tuple(row[0] if len(set(row)) == 1 else None for row in zip(*matches))


def construction(n, r, s, support):
    # Check each exclusive p, each q with the most agreements and each free w.
    checked = 0
    for p in r - s:
        agreements = {q: [i for i in range(n) if p[i] == q[i]] for q in s}
        most = max(map(len, agreements.values()))
        for q, fixed in agreements.items():
            if len(fixed) != most:
                continue
            free = [i for i in range(n) if i not in fixed]
            assert len(free) >= 2
            for w in free:
                others = sorted({p[i] for i in free} - {p[w], q[w]})
                points = [(i, n + p[i]) for i in fixed] + [(w, 2 * n)]
                points += [(n + j, 2 * n + b) for b, j in enumerate(others, 1)]
                keep = support[tuple(sorted(points))]
                assert len(points) == n - 1 and p in keep and q in keep
                assert acts(s & keep)[w] == q[w] != acts(r & keep)[w]
                checked += 1
    return checked


def all_pairs(n, matches, support):
    histories = [frozenset(group) for size in range(1, len(matches) + 1)
                 for group in combinations(matches, size)]
    minimum = [0] * n
    checked = 0
    for r, s in combinations(histories, 2):
        for points, keep in support.items():  # nondecreasing point count
            if r & keep and s & keep and acts(r & keep) != acts(s & keep):
                minimum[len(points)] += 1
                break
        else:
            raise AssertionError((n, r, s))
        checked += construction(n, r, s, support) + construction(n, s, r, support)
    pairs = comb(2 ** len(matches) - 1, 2)
    assert sum(minimum) == pairs and (n > 2 or minimum[0] == pairs)
    return dict(n=n, histories=len(histories), pairs=pairs,
                least_points=minimum, constructions_checked=checked)


def lower(n, matches, support):
    identity = tuple(range(n))
    s = frozenset(p for p in matches if all(p[i] != i for i in range(n)))
    r = s | {identity}
    total, compatible, separating = [0] * n, [0] * n, [0] * n
    witness = None
    for points, keep in support.items():
        k = len(points)
        total[k] += 1
        if not (s & keep and r & keep):
            continue
        compatible[k] += 1
        a, b = acts(r & keep), acts(s & keep)
        if k < n - 1 and identity in keep:
            assert a == b == (None,) * n
        if a != b:
            separating[k] += 1
            assert k == n - 1 and identity in keep
            if witness is None:
                w = next(i for i in range(n) if a[i] != b[i])
                labels = [f"{part}{i}" for part in "NPB" for i in range(n)]
                witness = dict(points=[f"{labels[i]}={labels[j]}" for i, j in points],
                               name=f"N{w}", with_identity=a[w], without_identity=b[w])
    assert total == [comb(3 * n * n, k) for k in range(n)]
    assert separating[-1] > 0
    return dict(n=n, derangements=len(s), tests=total, compatible=compatible,
                separating=separating, witness=witness)


def main():
    pairs, examples = [], []
    for n in range(1, 5):
        matches = list(permutations(range(n)))
        support = dict(tests(n, matches))
        if n <= 3:
            pairs.append(all_pairs(n, matches, support))
        if n >= 3:
            examples.append(lower(n, matches, support))
    print(json.dumps(dict(all_pairs=pairs, lower_examples=examples),
                     separators=(",", ":"), sort_keys=True))


if __name__ == "__main__":
    main()

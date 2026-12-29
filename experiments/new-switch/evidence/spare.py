"""Fit the two old movements, then add points. Run with python3 -ISB spare.py."""
from collections import Counter
from itertools import combinations, permutations
from json import dumps
from math import comb, factorial, perm

P, Q = 0, 1
W, X = 0, 1
UNSEEN = "unseen"


def fit(places, words, size):
    """Anchor the place list at 0..n-1. Try every injection of the word list.

    Each surviving injection has a witness total function. Only the rows
    actually prescribed constrain the fit, so arbitrary missing rows can loop.
    """
    models = {}
    for image in permutations(range(size), len(words)):
        movement = list(places) + [None] * (size - len(places))
        for source, target in enumerate(words):
            if target is None:
                continue
            a, b = image[source], image[target]
            if movement[a] not in (None, b):
                break
            movement[a] = b
        else:
            models[image] = tuple(i if b is None else b for i, b in enumerate(movement))
    return models


def choices(models, word, n):
    return {image[word] if image[word] < n else UNSEEN for image in models}


def act(options):
    assert options, "A test must be compatible before we compare acts"
    if options == {UNSEEN}:
        return "outside"
    return next(iter(options)) if len(options) == 1 else "open"


def arrows():
    # Each expected set lists every possible ordered pair (W, X).
    expected = {
        (2, False): {(P, Q), (Q, P)},
        (2, True): {(P, Q)},
        (3, False): {(P, Q), (Q, P), (Q, 2), (2, P), (2, Q)},
        (3, True): {(P, Q), (2, P), (2, Q)},
    }
    results = []
    for (size, repaired), pairs in expected.items():
        models = fit((Q, Q if repaired else None), (X, None), size)
        assert set(models) == pairs
        if repaired and size == 3:
            assert models[2, P] == (Q, Q, P)
        results.append(dict(size=size, Q_to_Q=repaired, WX=sorted(models),
                            X_act=act(choices(models, X, 2))))
    return results


def rows(n, s):
    """In each place list the special fixed point is P or Q."""
    m = n - s
    common = set(range(2, m + 1))
    histories = []
    for special in (P, Q):
        movement = list(range(n))
        rest = sorted(set(movement) - common - {special})
        for i, source in enumerate(rest):
            movement[source] = special if s == 1 else rest[(i + 1) % s]
        histories.append(tuple(movement))
    words = tuple(range(m + 1)) + (W,) * (s - 1)
    return histories, words, common


def old_tests(n):
    # Every consistent set of direct points is a partial injection.
    for k in range(n + 1):
        for names in combinations(range(n), k):
            for places in permutations(range(n), k):
                yield tuple(zip(names, places))


def blank_extensions(n, size):
    # Check all choices of two different blank labels. Keep one actual
    # extension for each pair of destinations using labels 0 and 1.
    blanks = tuple(permutations(range(size), n))
    expected = {pair: perm(size - 2, n - 2) for pair in permutations(range(size), 2)}
    for i, j in permutations(range(n), 2):
        assert Counter((b[i], b[j]) for b in blanks) == expected
    return {b[:2]: b for b in reversed(blanks)}


def overlaps(image, n):
    return tuple((word, place) for word, place in enumerate(image) if place < n)


def check_size(n, s, size, histories, words, common):
    m = n - s
    fixed = set(range(m + 1))
    tests = tuple(old_tests(n))
    models = [fit(h, words, size) for h in histories]
    for special, fits in zip((P, Q), models):
        # Independently check every predicted overlap and its multiplicity.
        observed = Counter(overlaps(image, n) for image in fits)
        predicted = {
            t: perm(size - n, n - len(t)) for t in tests
            if len(t) >= 2 * n - size
            and all(w in fixed and p in common | {special} for w, p in t)
        }
        assert observed == predicted
    blanks = blank_extensions(n, size)
    old_by_k = [0] * m
    blank_tests = 0
    witness = None
    for test in tests:
        paired = [[im for im in fits if all(im[w] == p for w, p in test)]
                  for fits in models]
        legal = all(paired)
        assert legal == all(w in fixed and p in common for w, p in test)
        if not legal:
            continue
        old_by_k[len(test)] += 1
        points = dict(test)
        free_places = common - set(points.values())
        for special, fits in zip((P, Q), paired):
            if size == 2 * n:
                # A witness with exactly the requested coincidences.
                assert any(overlaps(im, n) == test for im in fits)
            for w in range(n):
                if w in points:
                    expected, answer = {points[w]}, points[w]
                elif w in fixed:
                    expected, answer = free_places | {special, UNSEEN}, "open"
                else:
                    expected, answer = {UNSEEN}, "outside"
                options = choices(fits, w, n)
                assert options == expected and act(options) == answer

        if free_places:
            continue
        # With the common places pointed, try both orders of the two
        # remaining fixed names. Labels 0 and 1 of the blank take X and P.
        for w, x in permutations(sorted(fixed - points.keys()), 2):
            after = [[im for im in fits if (im[x], P) in blanks] for fits in paired]
            assert all(after)
            blank_tests += 1
            left = {P} if size == n + s else {P, UNSEEN}
            assert choices(after[0], w, n) == left
            assert act(left) == (P if size == n + s else "open")
            assert choices(after[0], x, n) == {UNSEEN}
            assert choices(after[1], w, n) == {Q, UNSEEN}
            assert act(choices(after[1], w, n)) == "open"
            if (w, x) == (W, X) and witness is None:
                # One realization for each alternative of W in both histories.
                examples = []
                for fits in after:
                    by_destination = {}
                    for im in fits:
                        key = str(im[W]) if im[W] < n else UNSEEN
                        by_destination.setdefault(key, dict(words=im, blank=blanks[im[X], P]))
                    examples.append(by_destination)
                witness = dict(old=test, after=examples)
    assert witness and blank_tests == factorial(m + 1)
    assert old_by_k == [comb(m - 1, k) * perm(m + 1, k) for k in range(m)]
    return dict(size=size, candidates=perm(size, n), fits=list(map(len, models)),
                legal_old_by_k=old_by_k, blank_tests=blank_tests, witness=witness)


def spare(n, s):
    histories, words, common = rows(n, s)
    checks = [check_size(n, s, size, histories, words, common) for size in (n + s, 2 * n)]
    return dict(n=n, s=s, places=histories, words=words, checks=checks)


if __name__ == "__main__":
    assert __debug__
    print(dumps(dict(
        labels="P,Q and W,X use indices 0,1 in their own lists. Movement arrays give targets.",
        counts="Fits count word injections per history. Blank tests count ordered free names for each full common pointing, up to blank relabelling.",
        witness="Old points are (word,place). Blank entries 0,1 meet X,P. Each history lists one pair of injections per destination of W.",
        arrows=arrows(),
        spare=[spare(n, s) for n in range(2, 5) for s in range(1, n)],
    ), separators=(",", ":")))

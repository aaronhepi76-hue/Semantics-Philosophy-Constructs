"""Independent physical path check for two positive-union exposures.

Give the camera size, the bright and withheld positions at each time, and
the movement cap. The examiner constructs paths by stepping from concrete
positions. It receives no list of feasible movements, covers or route bits.
Compare A and B at fixed coverage, both against their common restriction
and before the one sample arrives. A third direction at old 1, agreement
on its only permitted direction, or exclusion of either outcome by the
restriction would refute the proposed example. Test the two additional
sources for new 2 and the two destinations from old 1 independently. A
path can be possible without being present in every compatible film.
All these tests concern the supplied physics, before any payload use.
"""

from functools import lru_cache
from itertools import product
import json

STEPS = tuple(product((-1, 0, 1), repeat=2))


def _geometry(h, w, X, Y, k, unknown_old, unknown_new):
    if type(h) is not int or type(w) is not int or h < 1 or w < 1:
        raise ValueError("positive integer camera dimensions needed")
    if type(k) is not int or not 1 <= k <= 9:
        raise ValueError("k must be a positive integer through 9")
    X, Y, U, W = map(frozenset, (X, Y, unknown_old, unknown_new))

    def inside(p):
        return 0 <= p[0] < h and 0 <= p[1] < w

    if any(len(p) != 2 or any(type(c) is not int for c in p) or
           not inside(p) for p in X | Y | U | W):
        raise ValueError("coordinates must be integer pairs inside the camera")
    if X & U or Y & W:
        raise ValueError("a withheld sample cannot also be reported bright")

    # A single step reaches only the first layer of the exterior. Keep
    # paths meeting the camera at either end, including withheld samples.
    paths = {}
    for i, j in product(range(-1, h + 1), range(-1, w + 1)):
        a = (i, j)
        if inside(a) and a not in X and a not in U:
            continue
        for di, dj in STEPS:
            b = (i + di, j + dj)
            if inside(b):
                if b not in Y and b not in W:
                    continue
            elif not inside(a):
                continue
            paths[a, b] = (di, dj)
    return X, Y, paths


def examine(h, w, X, Y, k=2, unknown_old=(), unknown_new=()):
    """Return (possible, required) frozensets of (source, destination).

    A point is a (row, column) tuple. Unlisted in-field points are dark.
    A withheld sample may be lit or dark. Either end may be exterior.
    Return None for an impossible pair. Exterior-to-exterior paths cannot
    affect observed readings and are omitted from the reported domain.
    """
    X, Y, paths = _geometry(h, w, X, Y, k, unknown_old, unknown_new)
    ends = {(t, p): [] for t, side in enumerate((X, Y)) for p in side}
    for edge in paths:
        for t, p in enumerate(edge):
            if (t, p) in ends:
                ends[t, p].append(edge)
    order = sorted(ends, key=lambda item: (len(ends[item]), item))

    @lru_cache(None)
    def complete(old, new, steps):
        # Select a path for one as-yet unserved light. Every compatible
        # film takes at least one such branch. Branches may overlap.
        if not old and not new:
            # Everything required has been served. Each extra edge that
            # fits can be added singly, and none of them must be added.
            optional = frozenset(e for e, v in paths.items()
                                 if len(steps) < k or v in steps)
            return optional, frozenset()
        pending = next((t, p) for t, p in order if p in (old, new)[t])
        possible, required = set(), None
        for edge in ends[pending]:
            extended = steps | {paths[edge]}
            if len(extended) > k:
                continue
            a, b = edge
            result = complete(old - {a}, new - {b}, extended)
            if result is None:
                continue
            may, must = result
            possible.update(may)
            branch = must | {edge}
            required = branch if required is None else required & branch
        if required is None:
            return None
        return frozenset(possible), required

    return complete(X, Y, frozenset())


# The checks below are for small films only. Generate *every* allowed
# subset of paths, including redundant ones. Build the candidates anew
# from pairs of endpoints instead of stepping from each old point.
def _films(h, w, X, Y, k, U, W):
    border = {(i, j) for i in range(-1, h + 1) for j in range(-1, w + 1)
              if i in (-1, h) or j in (-1, w)}
    pairs = [(a, b) for a in sorted(X | U | border)
             for b in sorted(Y | W | border)
             if (a not in border or b not in border)
             and max(abs(x - y) for x, y in zip(a, b)) <= 1]

    def extend(start, given, departures, arrivals, movements):
        if X <= departures and Y <= arrivals:
            yield given
        for i in range(start, len(pairs)):
            a, b = pairs[i]
            v = (b[0] - a[0], b[1] - a[1])
            if len(movements | {v}) <= k:
                yield from extend(i + 1, given | {pairs[i]}, departures | {a},
                                  arrivals | {b}, movements | {v})

    yield from extend(0, frozenset(), set(), set(), set())


def _verified(case):
    """Compare with literal films. The empty film is a valid witness."""
    worlds = tuple(_films(*case))
    expected = ((frozenset.union(*worlds), frozenset.intersection(*worlds))
                if worlds else None)
    actual = examine(*case)
    assert actual == expected, (case, actual, expected)
    return actual, worlds


def _symmetries(case, result):
    """Check the eight rectangle orientations and both time orders."""
    h, w, X, Y, k, U, W = case
    n = 0
    for swap, up, left, reverse in product((False, True), repeat=4):
        rows, cols = (w, h) if swap else (h, w)

        def move(point):
            i, j = point[::-1] if swap else point
            return rows - 1 - i if up else i, cols - 1 - j if left else j

        old, new, u, v = (Y, X, W, U) if reverse else (X, Y, U, W)
        moved = examine(rows, cols, map(move, old), map(move, new), k,
                        map(move, u), map(move, v))
        expected = None if result is None else tuple(
            frozenset((move(b), move(a)) if reverse else (move(a), move(b))
                      for a, b in paths) for paths in result)
        assert moved == expected, (case, swap, up, left, reverse)
        n += 1
    return n


def _points(cols):
    return frozenset((1, j) for j in cols)


def _row(old, new, w=8, k=2, withheld=()):
    return (3, w, _points(old), _points(new), k, frozenset(), _points(withheld))


def _edges(*pairs):
    return frozenset(((1, a), (1, b)) for a, b in pairs)


def _bounded_check():
    """Try to beat the eight columns in a specified middle-row family.

    Fix dark ends and bright 1,2 at both times. Allow all other interior
    middle-row readings to vary independently. Any two compatible films
    of width < 8 differing only at one later sample with opposite unique
    outcomes at 1 refute minimality in this family. Also check when a
    forced path at 1 first coexists with a required and an optional path
    at 2. No claim about other geometries or other target positions.
    """
    counts, switches, mixed = [], [], []
    for w in range(4, 9):
        frames = [frozenset({1, 2} | {j for j, lit in zip(range(3, w - 1), flags)
                                      if lit})
                  for flags in product((0, 1), repeat=w - 4)]
        before = len(switches), len(mixed)
        for X in frames:
            unique = {}
            for Y in frames:
                result, _ = _verified(_row(X, Y, w))
                if result is None:
                    continue
                may, must = result
                dest = [b for a, b in may if a == (1, 1)]
                if len(dest) != 1:
                    continue
                unique[Y] = dest[0]
                if (any(a == (1, 2) for a, _ in must) and
                        any(a == (1, 2) for a, _ in may - must)):
                    mixed.append((w, sorted(X), sorted(Y)))
            for Y, d in unique.items():
                for j in range(3, w - 1):
                    Z = Y | {j}
                    if Z in unique and unique[Z] != d:
                        switches.append((w, sorted(X), sorted(Y), sorted(Z)))
        counts.append([w, len(frames) ** 2, len(switches) - before[0],
                       len(mixed) - before[1]])
    assert switches == [(8, [1, 2, 4, 6], [1, 2, 5], [1, 2, 4, 5])]
    assert mixed[0][0] == 7 and (7, [1, 2, 5], [1, 2, 4, 5]) in mixed
    return {"width_pairs_switches_mixed": counts, "switches": switches,
            "first_mixed": mixed[0]}


def run():
    report = {}
    orientations = 0

    def check(label, case, expected, publish=True):
        nonlocal orientations
        result, worlds = _verified(case)
        assert result == expected, (label, result, expected)
        orientations += _symmetries(case, result)
        if publish:
            report[label] = {"films": len(worlds),
                             "possible": sorted(result[0]) if result else None,
                             "required": sorted(result[1]) if result else None}
        return set(worlds)

    left = _edges((6, 5))
    a = left | _edges((1, 2), (2, 1), (4, 5))
    b = left | _edges((1, 1), (2, 2), (4, 4))
    opt = _edges((2, 1))
    local = _edges((1, 1), (1, 2), (2, 1), (2, 2))
    empty = frozenset()
    X, Y, Z = {1, 2, 4, 6}, {1, 2, 5}, {1, 2, 4, 5}
    crop = check("crop", _row({1, 2}, {1, 2}, 4), (local, empty))
    A = check("A", _row(X, Y), (a, a))
    B = check("B", _row(X, Z), (b | opt, b))
    before = check("withheld", _row(X, Y, withheld={4}), (a | b, left))
    assert before == A | B and B == {b, b | opt}
    # Restrict actual films, retaining entries or departures at the cut.
    # Before the sample all four local paths remain possible. One local
    # history has already disappeared, though, because it needs right and
    # rest in addition to the left step forced by 6.
    restricted = {frozenset((i, j) for i, j in s if i[1] < 4 or j[1] < 4)
                  for s in before}
    assert restricted < crop
    assert crop - restricted == {_edges((1, 1), (2, 2), (1, 2))}
    assert frozenset.union(*restricted) == local

    for old3, new0 in product((False, True), repeat=2):
        x = X | ({3} if old3 else set())
        y = Y | ({0} if new0 else set())
        possible = a | (_edges((3, 2)) if old3 else empty)
        mandatory = possible
        if new0:
            possible |= _edges((-1, 0), (1, 0))
            if old3:
                mandatory -= _edges((1, 2))
        name = "A" + ("_old3" if old3 else "") + ("_new0" if new0 else "")
        if old3 or new0:
            check(name, _row(x, y), (possible, mandatory))
        # Both possible answers to the sample, including the controls.
        partial, worlds = _verified(_row(x, y, withheld={4}))
        dark = set(_films(*_row(x, y)))
        lit = set(_films(*_row(x, y | {4})))
        assert set(worlds) == dark | lit and dark.isdisjoint(lit)
        assert partial[1] <= mandatory

    mixed = a | b | _edges((3, 2), (3, 4))
    check("B_old3", _row(X | {3}, Z), (mixed, left))
    check("padded_B", _row(X, Z, 12), (b | opt, b))
    shortcut = a | _edges((5, 4), (9, 10))
    x, y = X | {5, 9}, Z | {10}
    ctrl = check("padded_control", _row(x, y, 12), (shortcut, shortcut))
    assert not check("control_dark", _row(x, y - {4}, 12), None)
    assert ctrl == check("control_withheld", _row(x, y - {4}, 12, withheld={4}),
                         (shortcut, shortcut), False)

    for k in range(1, 10):
        for label, y, allowed, required in (("A", Y, a, a), ("B", Z, b | opt, b)):
            if k == 1:
                expected = None
            elif k == 2:
                expected = allowed, required
            else:
                fixed = required - local
                all_paths = local | fixed | _edges((4, 5))
                expected = all_paths, fixed
            check(label + "_k" + str(k), _row(X, y, k=k), expected, k == 3)

    distances = (4, 5, 6, 9, 16, 31)
    for r in distances:
        def shift(j):
            return j + r - 4 if j >= 4 else j
        for y, pending, paths in ((Y, False, (a, a)), (Z, False, (b | opt, b)),
                                  (Y, True, (a | b, left))):
            target = tuple(_edges(*((shift(i[1]), shift(j[1])) for i, j in s))
                           for s in paths)
            case = _row(map(shift, X), map(shift, y), r + 4,
                        withheld={r} if pending else ())
            check("translated", case, target, False)

    # Exterior controls. With one site and k=1, every nonzero departure
    # can pair with the matching entrance. The ninth option is rest.
    p = (0, 0)
    both = frozenset({(p, step) for step in STEPS} |
                     {(step, p) for step in STEPS})
    singleton = check("single", (1, 1, {p}, {p}, 1, empty, empty),
                      (both, empty), False)
    assert len(singleton) == 9 and len(both) == 17
    # Every nonzero direction can be forced, including an exit.
    mid = (1, 1)
    for di, dj in STEPS:
        q, z = (1 + di, 1 + dj), (1 + 2 * di, 1 + 2 * dj)
        forced = frozenset({(mid, q), (q, z)})
        check("forced", (3, 3, {mid, q}, {q}, 1, empty, empty),
              (forced, forced), False)
    check("both_withheld", (3, 4, empty, empty, 2, {mid}, {(1, 2)}),
          (_edges((1, 2)), empty), False)
    entries = frozenset(((i, 3), (1, 2)) for i in range(3))
    check("boundary_withheld", (3, 3, empty, empty, 2, {mid}, {(1, 2)}),
          (_edges((1, 2)) | entries, empty), False)
    check("empty", _row(set(), set()), (empty, empty), False)
    check("stranded", _row({1}, set()), None, False)

    # In this 3x3 case one old light has just one path. The other has
    # a required path and can additionally depart toward the exterior.
    # With at most two rows, opposite vertical steps can serve every
    # light from outside or to outside. Opposite diagonals can do so as
    # well. These alternatives share no path. Transpose for two columns.
    # Hence no smaller-area camera can force even one path at k=2.
    small = (3, 3, {p, mid}, {p, mid, (0, 1), (1, 2), (2, 1)}, 2, empty, empty)
    need = frozenset({(p, mid), (mid, p), ((-1, 0), (0, 1)),
                      ((2, 3), (1, 2)), ((3, 2), (2, 1))})
    extra = frozenset({(p, (-1, -1)), ((-1, -1), p)})
    assert len(check("corner", small, (need | extra, need))) == 4

    return {"cases": report, "orientations_including_reverse": orientations,
            "translated_r": distances, "middle_row_search": _bounded_check()}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, separators=(",", ":")))

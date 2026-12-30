"""Physical comparison for the visible-source catalogue. Python 3, no packages.

Use solve(width, height, k, earlier_lights, later_lights) or run this file.
Coordinates are (column, row), starting at zero. A path is (column, row,
step) at its origin. Steps run NW, N, NE, W, rest, E, SW, S, SE.

Each selected set of velocities permits the simultaneous union of *all*
paths avoiding measured darkness. Test that union against the two readings.
This calculation has no side types, corner rules, or recipient state.
"""

from collections import defaultdict, namedtuple
from functools import lru_cache, reduce
from itertools import combinations
import json
from operator import and_, or_

STEPS = tuple((dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
SETS = tuple(tuple(sum(1 << i for i in part) for part in combinations(range(9), k))
             for k in range(10))


def target(path):
    x, y, i = path
    dx, dy = STEPS[i]
    return x + dx, y + dy


def _unions(bits):
    """Index the union of the selected coverage bits by the subset mask."""
    out = [0]
    for b in bits:
        out += [u | b for u in out]
    return out


@lru_cache(maxsize=128)
def _scene(w, h, early, late):
    # A separate required bit for each bright reading, including each time.
    first = {p: 1 << i for i, p in enumerate(early)}
    last = {q: 1 << i for i, q in enumerate(late, len(first))}
    required = (1 << (len(first) + len(last))) - 1

    def inside(x, y):
        return 0 <= x < w and 0 <= y < h

    if not all(inside(*p) for p in first) or not all(inside(*q) for q in last):
        raise ValueError("a light lies outside the camera")

    paths = []
    cover = []
    for i, (dx, dy) in enumerate(STEPS):
        edges = {}
        # Visible sources, including departures.
        for (x, y), old in first.items():
            q = x + dx, y + dy
            if q in last or not inside(*q):
                edges[x, y, i] = old | last.get(q, 0)
        # The only other paths that can touch a measured site are arrivals.
        for (x, y), new in last.items():
            a, b = x - dx, y - dy
            if not inside(a, b):
                edges[a, b, i] = new
        paths.append(edges)
        cover.append(reduce(or_, edges.values(), 0))
    return paths, cover, required


def _viable(k, cover, required):
    left, right = _unions(cover[:4]), _unions(cover[4:])
    return frozenset(m for m in SETS[k] if left[m & 15] | right[m >> 4] == required)


def solve(w, h, k, early, late):
    """Return None for an impossible film, otherwise the two frozensets (M, P).

    M holds all individually possible visible-source paths. P holds all
    size-k velocity allowances (9-bit integers) for which a history exists.
    An allowance may contain unused velocities. A path family with distinct
    earlier sites passes exactly if its paths belong to M and one member of
    P contains all requested velocities.
    """
    if min(w, h) < 1 or not 1 <= k <= 9:
        raise ValueError("positive camera dimensions and 1 <= k <= 9 required")
    early = frozenset(early)
    paths, cover, required = _scene(w, h, early, frozenset(late))
    P = _viable(k, cover, required)
    if not P:
        return None
    live = reduce(or_, P)
    M = frozenset(p for i in range(9) if live & (1 << i)
                  for p in paths[i] if p[:2] in early)
    return M, P


# The remainder examines examples. Nothing in solve depends on these checks.
Movie = namedtuple("Movie", "M P entries compulsory")


def examine(w, h, k, early, late):
    M, P = solve(w, h, k, early, late)
    edges, cover, required = _scene(w, h, frozenset(early), frozenset(late))
    possible = reduce(or_, P)
    common = reduce(and_, P)
    arrivals = set()
    compulsory = set()
    for i, group in enumerate(edges):
        if possible & (1 << i):
            arrivals.update(p for p in group if p[:2] not in early)
        if common & (1 << i):
            for p in group:
                # Remove this physical path and allow all other paths.
                remaining = cover.copy()
                remaining[i] = reduce(or_, (b for q, b in group.items() if q != p), 0)
                if not _viable(k, remaining, required):
                    compulsory.add(p)
    assert {p[:2] for p in M} == early
    assert {target(p) for p in M | arrivals
            if 0 <= target(p)[0] < w and 0 <= target(p)[1] < h} == late
    assert compulsory <= M | arrivals
    return Movie(M, P, frozenset(arrivals), frozenset(compulsory))


def transpose(movie):
    trans = [STEPS.index((dy, dx)) for dx, dy in STEPS]

    def flip(paths):
        return frozenset((y, x, trans[i]) for x, y, i in paths)

    P = frozenset(sum(1 << j for i, j in enumerate(trans) if m & (1 << i))
                  for m in movie.P)
    return Movie(flip(movie.M), P, flip(movie.entries), flip(movie.compulsory))


def requests(a, b):
    """Count *named* families with distinct sources, allowing repeated steps.

    a,b are the two unrestricted endpoint path sets. A source contributes
    either no path, or exactly one labelled step. Keep the order, union of
    steps, and which films admit every endpoint. Families with a dark
    endpoint in each film always fail in both and can be left out.
    """
    options = defaultdict(list)
    for p in a | b:
        options[p[:2]].append((1 << p[2], int(p in a) + 2 * int(p in b)))
    counts = {(0, 0, 3): 1}
    for choices in options.values():
        after = defaultdict(int, counts)
        for (n, steps, films), ways in counts.items():
            for v, valid in choices:
                if films & valid:
                    after[n + 1, steps | v, films & valid] += ways
        counts = after
    return counts


def subsets(P):
    accepted = {0}
    for m in P:
        s = m
        while s:
            accepted.add(s)
            s = (s - 1) & m
    return accepted


def compare(counts, a, b):
    fit_a, fit_b = subsets(a.P), subsets(b.P)
    totals = [0, 0, 0, 0]
    first = None
    distinct = set()
    for (n, steps, films), ways in counts.items():
        result = films & (int(steps in fit_a) + 2 * int(steps in fit_b))
        totals[result] += ways
        if result in (1, 2):
            first = min(n, first) if first is not None else n
            if n == bin(steps).count("1"):
                distinct.add(steps)
    assert (a.M == b.M) == (first != 1)
    return [first, len(distinct), *totals[1:]]


def allows(movie, family):
    assert len({p[:2] for p in family}) == len(family)
    request = reduce(or_, (1 << p[2] for p in family), 0)
    return all(p in movie.M for p in family) and any(request & m == request for m in movie.P)


def check_pair(w, h, old, late_a, late_b, through, probes, start=1):
    # With all nine velocities, compatible movies realise every admissible path.
    unrestricted = [solve(w, h, 9, old, late)[0] for late in (late_a, late_b)]
    counts = requests(*unrestricted)
    rows = []
    for k in range(1, 10):
        a, b = [examine(w, h, k, old, late) for late in (late_a, late_b)]
        for film, late in ((a, late_a), (b, late_b)):
            flipped = examine(h, w, k, {(y, x) for x, y in old}, {(y, x) for x, y in late})
            assert flipped == transpose(film)
        result = compare(counts, a, b)
        assert result[0] == (k if start <= k <= through else None)
        assert (a.entries != b.entries) == (late_a != late_b)
        if k >= 2:
            assert not a.compulsory and not b.compulsory
            assert [a.M, b.M] == unrestricted
        if max(start, 2) <= k <= through:
            separated = False
            for family, expected in probes(k):
                assert len(family) == len({p[2] for p in family}) == k
                assert set(family) <= a.M & b.M
                assert (allows(a, family), allows(b, family)) == expected
                separated |= expected[0] != expected[1]
            assert separated
        if k in range(2, 7):
            rows.append([k, len(a.M), len(b.M), len(a.P), len(b.P),
                         len(a.entries), len(b.entries), *result])
    return rows


def two_rows(w):
    # At widths 3 and 4 shorten the band. Keep the extra point one dark
    # column away, on a corner for widths <= 5 and on a side at width 6.
    x = min(w - 1, 4)
    old = {(i, y) for i in range(x - 1) for y in range(2)}
    through = {3: 2, 4: 4, 5: 4, 6: 6}[w]

    def probes(k):
        anchor = min(1, x - 2)
        for y in range(2):
            for sources in combinations(sorted(old), k):
                if (anchor, y) not in sources or not any(r != y for _, r in sources):
                    continue
                family = [(i, r, STEPS.index((anchor - i, y - r))) for i, r in sources]
                if x == w - 1 and any(STEPS[p[2]][0] < 0 for p in family):
                    # W can enter either right-hand corner.
                    expected = (True, True)
                else:
                    expected = (y == 1, y == 0)
                assert {target(p) for p in family} == {(anchor, y)}
                yield family, expected

    rows = check_pair(w, 2, old, old | {(x, 0)}, old | {(x, 1)}, through, probes)
    for k, row in enumerate(rows, 2):
        assert row[-3] == row[-2]
        if w == 5 and k >= 5:
            assert row[-3:-1] == [0, 0]
    return rows


def square(with_left):
    old = {(x, y) for x in range(6) for y in range(3)}
    wires = [(1, 2, 4), (2, 2, 5), (1, 1, 1), (4, 1, 2), (2, 1, 7), (3, 1, 8)]
    assert list(map(target, wires)) == [(1, 2), (3, 2), (1, 0), (5, 0), (2, 2), (4, 2)]

    def probes(k):
        for others in combinations(wires[1:], k - 1):
            family = [wires[0], *others]
            east = any(STEPS[p[2]][0] > 0 for p in family)
            yield family, (False, east or not with_left)
            if with_left:
                mirror = [(5 - x, y, STEPS.index((-STEPS[i][0], STEPS[i][1])))
                          for x, y, i in family]
                yield mirror, (east, False)

    return check_pair(6, 6, old, old | {(5, 4)}, old | ({(0, 4)} if with_left else set()),
                      6, probes)


def one_row():
    old = {(0, 0), (1, 0), (2, 0)}

    def probes(k):
        if k == 2:
            yield [(0, 0, 5), (1, 0, 4)], (True, False)
        if k == 3:
            yield [(0, 0, 5), (1, 0, 3), (2, 0, 4)], (True, False)

    rows = check_pair(6, 1, old, old, old | {(4, 0)}, 3, probes)
    assert all(row[1:3] == [26, 26] and row[5:7] == [19, 25] for row in rows)
    # Try every location of the added light. The near case adds a visible
    # endpoint, and the distant corner admits W in the original triple.
    for x in range(6):
        late = old | {(x, 0)}
        counts = requests(solve(6, 1, 9, old, old)[0], solve(6, 1, 9, old, late)[0])
        for k in range(1, 10):
            a, b = [examine(6, 1, k, old, photo) for photo in (old, late)]
            first = compare(counts, a, b)[0]
            expected = [None, None, None, 1, k if k <= 3 else None, k if k <= 2 else None][x]
            assert first == expected
            if k == 3:
                assert allows(b, next(probes(3))[0]) == (x != 4)
                assert b.M - a.M == ({(2, 0, 5)} if x == 3 else set())
    # Keep even the number of later lights fixed. Moving the extra point
    # from the end to column 4 removes the possible horizontal entry.
    def balanced(k):
        if k == 2:
            yield [(1, 0, 3), (2, 0, 4)], (True, False)
        if k == 3:
            yield from probes(k)

    extra = check_pair(6, 1, old, old | {(5, 0)}, old | {(4, 0)}, 3, balanced, start=2)
    small = {(0, 0), (1, 0)}
    short = check_pair(4, 1, small, small, small | {(3, 0)}, 2, probes)
    return {"1x6_base_vs_4": rows, "1x6_5_vs_4": extra, "1x4_base_vs_3": short}


def controls():
    c = {(1, 1)}
    for k in range(1, 10):
        assert solve(3, 3, k, set(), set()) == (frozenset(), frozenset(SETS[k]))
        assert solve(3, 3, k, set(), c) is None
        assert solve(3, 3, k, c, set()) is None
        assert examine(3, 3, k, c, c).compulsory == {(1, 1, 4)}
    # A later light with an endpoint-admissible predecessor can still
    # require an outside supplier. Neither rest nor E can cover both lights.
    movie = examine(3, 1, 1, {(1, 0)}, {(1, 0), (2, 0)})
    assert {p[2] for p in movie.M} == {0, 1, 2, 6, 7, 8}
    assert {target(p) for p in movie.entries} == {(1, 0), (2, 0)}
    assert not movie.compulsory


def main():
    controls()
    results = {**one_row(), "6x6_right_vs_base": square(False),
               "6x6_right_vs_left": square(True)}
    for w in range(3, 7):
        results["2x%d_top_vs_bottom" % w] = two_rows(w)
    print(json.dumps({
        "checked_k": list(range(1, 10)), "transposes": True,
        "paired_examples_compulsory_paths_k2_to_9": 0,
        "columns": ["k", "visible_A", "visible_B", "allowances_A", "allowances_B",
                    "entries_A", "entries_B", "first_difference_order",
                    "different_masks_with_distinct_sources", "A_only", "B_only", "both_yes"],
        "pairs_height_by_width": results}, sort_keys=True))


if __name__ == "__main__":
    main()

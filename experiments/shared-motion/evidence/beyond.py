"""Finite examiner checks for the common-motion argument (axes, checks, two-ends).

The examiner has coordinates and every complete movement. Compare their answers
with rules given only the union of allowed contacts and the axis of each step.
An unachievable pair at an impossible contact, opposite steps there, or either
global or local misclassification would contradict the proposed implications.
Also test the simpler rival that the two bend reports suffice on three axes.
Only the examiner does these calculations. No recipient or later use is simulated.

Run python3 -ISB beyond.py and compare stdout with beyond.json.
"""
import json
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def components(n, edges):
    """Indices i at the first time, n+j at the second, even at coincident sites."""
    adjacent = [[] for _ in range(2*n)]
    for i, j in edges:
        adjacent[i].append(n+j)
        adjacent[n+j].append(i)
    label = {}
    for start in range(2*n):
        if start not in label:
            stack = [start]
            while stack:
                v = stack.pop()
                if v not in label:
                    label[v] = start
                    stack.extend(adjacent[v])
    return label


def endpoint_pairs(n, edges, moves, counts):
    """A movement lists contacts in earlier order. Compare actual step identities."""
    possible = set().union(*moves)
    comp = components(n, possible)
    pieces = {k: [] for k in set(comp.values())}
    for i in range(n):
        pieces[comp[i]].append(i)
    # Every choice of entire component restrictions must extend to a movement.
    ways = [len({tuple(m[i] for i in sites) for m in moves})
            for sites in pieces.values()]
    assert prod(ways) == len(moves) == len(set(moves))
    counts['legal'] += 1
    counts['movements'] += len(moves)
    counts['unique'] += len(moves) == 1
    counts['contacts'] += len(edges)
    counts['split_possible_graph'] += len(pieces) > 1
    incoming = [sorted(m, key=lambda e: e[1]) for m in moves]
    pairs = {}
    for e in edges:
        i, j = e
        actual = {(m[i], t[j]) for m, t in zip(moves, incoming)}
        assert (e in possible) == (comp[i] == comp[n+j])
        if e not in possible:
            left = {p for p in possible if p[0] == i}
            right = {p for p in possible if p[1] == j}
            assert actual == set(product(left, right))
            counts['impossible'] += 1
            counts['both_ends_variable'] += min(len(left), len(right)) > 1
        else:
            assert (e, e) in actual
        pairs[e] = actual
    return possible, pairs


def masks(n):
    """All labelled masks, including disconnected ones. Test by permutations."""
    order = range(n)
    candidates = []
    for destinations in permutations(order):
        movement = tuple(zip(order, destinations))
        bits = sum(1 << (i*n+j) for i, j in movement)
        candidates.append((bits, movement))
    counts = Counter(per_time=n, masks=1 << (n*n), impossible=0, both_ends_variable=0)
    for mask in range(counts['masks']):
        moves = [m for bits, m in candidates if mask & bits == bits]
        if moves:
            edges = {(i, j) for i, j in product(order, repeat=2)
                     if mask & (1 << (i*n+j))}
            endpoint_pairs(n, edges, moves, counts)
    assert counts['movements'] == factorial(n) * 2**(n*n-n)
    return counts


def movements(n, edges):
    """For the geometric cases, extend each partial movement one row at a time."""
    rows = [[] for _ in range(n)]
    for i, j in edges:
        rows[i].append(j)

    def extend(path, free):
        i = len(path)
        if i == n:
            yield path
        else:
            for j in rows[i]:
                if j in free:
                    yield from extend(path + ((i, j),), free - {j})

    return list(extend((), set(range(n))))


def peel(n, edges):
    """Select a degree-one pair until none remain. Keep the original edges intact."""
    remaining = set(edges)
    chosen = set()
    while remaining:
        degrees = Counter(v for i, j in remaining for v in (i, n+j))
        leaf = next((v for v in range(2*n) if degrees[v] == 1), None)
        if leaf is None:
            break
        a, b = next((i, j) for i, j in remaining if leaf in (i, n+j))
        chosen.add((a, b))
        remaining = {(i, j) for i, j in remaining if i != a and j != b}
    return chosen


def opposite(d):
    return tuple(-x for x in d)


def axis(d):
    return min(d, opposite(d))


def common_moves(edges, moves):
    return [m for m in moves if len({edges[e] for e in m}) == 1]


def translation(first, second, directions):
    """Independent test directly on the two visible sets."""
    target = set(second)
    return any({tuple(x+y for x, y in zip(p, d)) for p in first} == target
               for d in directions)


def check_geometry(n, edges, moves, counts):
    possible, pairs = endpoint_pairs(n, edges, moves, counts)
    common = bool(common_moves(edges, moves))
    assert not common or len(moves) == 1
    counts['common'] += common
    assert common == (len({axis(edges[e]) for e in possible}) == 1)
    selected = peel(n, edges)
    assert (len(selected) == n) == (len(moves) == 1)
    assert all(selected.issubset(m) for m in moves)
    assert common == (len(selected) == n and len({axis(edges[e]) for e in selected}) == 1)

    reports = [set() for _ in range(2*n)]
    for i, j in possible:
        a = axis(edges[i, j])
        reports[i].add(a)
        reports[n+j].add(a)
    alarm = any(len(s) > 1 for s in reports)
    for e, joint in pairs.items():
        i, j = e
        left, right = reports[i], reports[n+j]
        differences = {edges[p] != edges[q] for p, q in joint}
        disjoint = left.isdisjoint(right)
        assert disjoint == (differences == {True})
        alarm |= disjoint
        for p, q in joint:
            if edges[p] == opposite(edges[q]):
                reverse = (q[0], p[1])
                assert e in possible and reverse in possible
                assert edges[reverse] == opposite(edges[e])
                counts['opposite_pairs'] += 1
        if e not in possible:
            agree = left == right and len(left) == 1
            assert agree == (differences == {False})
            counts['different' if disjoint else 'same' if agree else 'either'] += 1
    assert common == (not alarm)


def norm2(d, triangular):
    # Triangular basis vectors enclose 60 degrees.
    return sum(x*x for x in d) + (d[0]*d[1] if triangular else 0)


def contacts(early, late, triangular=False):
    edges = {}
    for i, p in enumerate(early):
        for j, q in enumerate(late):
            d = tuple(y-x for x, y in zip(p, q))
            if norm2(d, triangular) == 1:
                edges[i, j] = d
    return edges


def patch(shape, triangular=False):
    points = list(product(*(range(length) for length in shape)))
    if triangular:
        pools = [(points, points)]
    else:
        # A path changes parity at every change of time. A connected input
        # therefore uses just one parity at each time. Include both choices.
        parts = [[p for p in points if sum(p) % 2 == b] for b in (0, 1)]
        pools = [parts, parts[::-1]]
    full = contacts(points, points, triangular)
    directions = set(full.values())
    assert len(directions) == (6 if triangular else 2*len(shape))
    heading = {(points[i], points[j]): d for (i, j), d in full.items()}
    counts = Counter(candidates=0, connected=0, unequal_sets=0, unequal_overlapping=0,
                     impossible=0, both_ends_variable=0, opposite_pairs=0,
                     same=0, different=0, either=0)
    for earlier, later in pools:
        for n in range(1, min(len(earlier), len(later))+1):
            for first in combinations(earlier, n):
                for second in combinations(later, n):
                    counts['candidates'] += 1
                    edges = {(i, j): heading[x, y] for i, x in enumerate(first)
                             for j, y in enumerate(second) if (x, y) in heading}
                    if len(edges) < 2*n-1 or len(set(components(n, edges).values())) > 1:
                        continue
                    counts['connected'] += 1
                    moves = movements(n, edges)
                    assert translation(first, second, directions) == bool(common_moves(edges, moves))
                    if moves:
                        counts['unequal_sets'] += first != second
                        counts['unequal_overlapping'] += first != second and bool(set(first) & set(second))
                        check_geometry(n, edges, moves, counts)
    assert counts['candidates'] == sum(comb(len(a)+len(b), len(a))-1 for a, b in pools)
    assert counts['same'] + counts['different'] + counts['either'] == counts['impossible']
    if triangular:
        assert counts['unequal_overlapping'] and counts['unequal_sets'] < counts['legal']
    return dict(shape=shape, triangular=triangular, **counts)


def changed_grants():
    separated = contacts([(0,), (4,)], [(1,), (3,)])
    moves = movements(2, separated)
    assert len(set(components(2, separated).values())) == 2
    assert len(moves) == 1 and not common_moves(separated, moves)
    assert len({axis(d) for d in separated.values()}) == 1

    square = contacts([(0, 0), (1, 1)], [(1, 0), (0, 1)])
    before = movements(2, square)
    assert len(square) == 4 and len(before) == 2
    # In a single square all contacts are possible. Each end has two
    # choices but only two of the four combinations occur at a contact.
    _, pairs = endpoint_pairs(2, square, before, Counter())
    assert len(pairs[0, 1]) == 2
    del square[1, 0]
    moves = movements(2, square)
    assert len(moves) == 1 and not common_moves(square, moves)
    possible, pairs = endpoint_pairs(2, square, moves, Counter())
    assert len({axis(square[e]) for e in possible}) == 1
    assert pairs[0, 1] == {((0, 0), (1, 1))}
    assert square[0, 0] == opposite(square[1, 1])

    ring = {(i, j): (d,) for i, x in enumerate((0, 2)) for j, y in enumerate((1, 3))
            for d in (-1, 1) if (x+d) % 4 == y}
    moves = movements(2, ring)
    assert len(moves) == len(common_moves(ring, moves)) == 2
    assert {ring[m[0]] for m in moves} == {(-1,), (1,)}
    return dict(disconnected='0 to 1 and 4 to 3. One axis, opposite forced steps.',
                omitted='Remove (1,1) to (1,0) on a square. Opposite forced steps on one '
                        'axis differ across the remaining vertical contact.',
                ring='0,2 to 1,3 modulo four. Two translations, one for each sign.')


def bend_pair(c, d, f, triangular=False):
    """Four-site paths with identical incidence and all unsigned meeting angles."""
    origin = (0,) * len(c)
    observations = []
    answers = []
    for last in (d, f):
        r = tuple(x-y for x, y in zip(c, last))
        edges = contacts([origin, r], [d, c], triangular)
        assert edges == {(0, 0): d, (0, 1): c, (1, 1): last}
        moves = movements(2, edges)
        assert len(moves) == 1
        # Unit vectors a,b at a meeting have 2 cos(angle) = 2 - |a-b|^2.
        observations.append([2-norm2(tuple(x-y for x, y in zip(c, step)), triangular)
                             for step in (d, last)])
        answers.append([bool(common_moves(edges, moves)), edges[0, 0] != edges[1, 1]])
    assert observations[0] == observations[1] and all(abs(x) < 2 for x in observations[0])
    assert answers == [[True, False], [False, True]]
    return dict(middle=c, first=d, alternate_last=f, twice_cosines=observations[0],
                common_and_middle_difference=answers)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    print(json.dumps(dict(
        scope='Labelled balanced masks through four per side. The empty mask at size zero '
              'is separate. Count movements and contacts only on masks admitting a movement. '
              'Patches require connectedness too. Cartesian candidates use both parity '
              'assignments, triangular candidates use independent occupied sets at each time. '
              'Same, different and either classify impossible contacts only. '
              'Opposite pairs count distinct selections per contact.',
        masks=[masks(n) for n in range(5)],
        patches=[patch((12,)), patch((3, 3, 2)), patch((3, 3), triangular=True)],
        changed_grants=changed_grants(),
        bends='Earlier 0,c-last. Later d,c. Middle c, first d. Compare last d with last f.',
        cubic=bend_pair((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        triangular=bend_pair((1, 0), (0, -1), (-1, 1), triangular=True)), indent=2))

"""Examiner's preparation and independent movement enumeration."""
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lattice import neighbours, orbit, parity, shapes


def enumerate_moves(n, pairs):
    bits = {e: 1 << j for j, e in enumerate(pairs)}
    assert len(bits) == len(pairs)
    results = []
    for choice in permutations(range(n)):
        total = 0
        for u, v in enumerate(choice):
            bit = bits.get((u, v))
            if bit is None:
                break
            total |= bit
        else:
            results.append(total)
    return results


def union(movements):
    bits = 0
    for move in movements:
        bits |= move
    return bits


def grid(points, prior=0):
    early, late = [sorted(p for p in points if parity(p) == k) for k in (prior, 1-prior)]
    assert len(early) == len(late)
    pairs = tuple((i, j) for i, x in enumerate(early) for j, y in enumerate(late)
                  if x in neighbours(y))
    return early, late, pairs


def fixed_graphs(k):
    """Representative points of all fixed shapes, up to eight isometries."""
    left = {tuple(sorted(ps)) for ps in shapes(k)}
    while left:
        ps = min(left)
        group = orbit(ps)
        assert group <= left
        left -= group
        yield ps, len(group)


def rename(pairs, a, b):
    return tuple((a[x], b[y]) for x, y in pairs)


def pack(n, pairs):
    return sum(1 << (n*x+y) for x, y in pairs)


def labelled_graphs(n, reduce):
    """For n=4 reduce by independent permutations of each time.
    Check all images against movements listed afresh on each labelled graph.
    The order on steps in each image is carried along from the representative.
    """
    edges = list(product(range(n), repeat=2))
    seen = set()
    for word in range(1 << len(edges)):
        if word in seen:
            continue
        pairs = tuple(e for i, e in enumerate(edges) if word >> i & 1)
        moves = enumerate_moves(n, pairs)
        if not reduce:
            seen.add(word)
            yield word, pairs, moves, 1
            continue
        group = {}
        for a, b in product(permutations(range(n)), repeat=2):
            e = rename(pairs, a, b)
            bits = pack(n, e)
            if bits not in group:
                assert bits not in seen and sorted(enumerate_moves(n, e)) == sorted(moves)
                group[bits] = e
        seen.update(group)
        yield word, pairs, moves, len(group)
    assert len(seen) == 1 << (n*n)


def rectangle(x, y, width=2, height=None):
    height = height if height is not None else 5-width
    return set(product(range(x, x+width), range(y, y+height)))


def fixtures():
    a = rectangle(0, 0)
    b = rectangle(1, 2, 3)
    return dict(A=a | rectangle(2, 2), B=b | rectangle(0, -1),
                A_prime=a | rectangle(2, 2, 3),
                C=rectangle(0, 0, 3) | rectangle(3, 1, 3),
                single=a, far=a | rectangle(5, 5),
                squares=rectangle(-1, 0, 2, 2) | rectangle(1, -1, 2, 2),
                circle=rectangle(0, 2) | rectangle(1, 0, 3, 3))

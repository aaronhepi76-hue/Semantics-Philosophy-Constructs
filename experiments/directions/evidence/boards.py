"""Examiner geometry for finite two-time films. Coordinates never enter a recipient."""
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lattice import neighbours, orbit, parity, shapes


def ordered(points, prior=0):
    """Return split of earlier places, places in role order, incident pairs."""
    a, b = [sorted(p for p in points if parity(p) == k) for k in (prior, 1-prior)]
    n = len(a)
    index = {p: j for j, p in enumerate(a+b)}
    return n, tuple(a+b), tuple((i, j) for i, x in enumerate(a)
                                for j in sorted(index[y] for y in neighbours(x) if y in index))


def camera(points, prior=0):
    n, sites, links = ordered(points, prior)
    assert len(sites) == 2*n
    return sites, links


def corner_path(*corners):
    points = []
    for (x, y), (a, b) in zip(corners, corners[1:]+corners[:1]):
        assert (x == a) != (y == b)
        size = abs(a-x)+abs(b-y)
        points += [(x+i*(a-x)//size, y+i*(b-y)//size) for i in range(size)]
    assert len(set(points)) == len(points)
    return points


def centre():
    return corner_path((0, 0), (4, 0), (4, 2), (6, 2), (6, 4), (8, 4),
                       (8, 8), (4, 8), (4, 6), (2, 6), (2, 4), (0, 4))


def side():
    return corner_path((-2, 0), (-6, 0), (-6, 2), (-4, 2), (-4, 4), (-2, 4))


def panels():
    m, l = centre(), side()
    r = [(8-x, 8-y) for x, y in l]
    points = set(m+l+r+[(9, 8), (9, 9), (-1, 0), (-1, -1)])
    a = [(l[0], l[1]), (r[0], r[1])]
    b = [(m[0], m[1]), (m[16], m[17])]
    extra = set(corner_path((0, 0), (6, 0), (6, 2), (12, 2), (12, 8), (0, 8)))
    extra.update(corner_path((-7, 8), (-1, 8), (-1, 12), (-7, 12)))
    f, g, h = ((2, 0), (3, 0)), ((-4, 8), (-3, 8)), ((8, 2), (9, 2))
    return dict(A=(points, a), B=(points, b), east_A=(extra, [f, g]), east_B=(extra, [f, h]))


def panel(name):
    points, marks = panels()[name]
    sites, links = camera(points)
    chosen = [(sites.index(u), sites.index(v)) for u, v in marks]
    assert all(e in links for e in chosen)
    return sites, links, tuple(links.index(e) for e in chosen)


def types(sites, links, kind):
    """The design supplies an edge kind, measured early to late, per contact."""
    def value(dx, dy):
        assert abs(dx)+abs(dy) == 1
        return dict(axis=int(dx != 0), diagonal=dx+dy, vertical=dy,
                    reflected=dx-dy, north=int(dy < 0), plain=0)[kind]
    return tuple(value(sites[v][0]-sites[u][0], sites[v][1]-sites[u][1]) for u, v in links)


def moves(size, links):
    """Independent reference. All complete movements as bit words."""
    options = [[] for _ in range(size)]
    for j, (u, v) in enumerate(links):
        options[u].append((v, j))
        options[v].append((u, j))

    def cover(free, used):
        if not free:
            yield used
            return
        p = min(free, key=lambda k: len(options[k]))
        for q, j in options[p]:
            if q in free:
                yield from cover(free - {p, q}, used | 1 << j)
    return sorted(cover(set(range(size)), 0))


def marked_counts(choices, ids):
    mask = sum(1 << j for j in ids)
    counts = [0]*(len(ids)+1)
    for word in choices:
        counts[(word & mask).bit_count()] += 1
    return counts


def rectangles(width=4, height=3):
    """All nonempty connected subsets. Retain distinct positions."""
    all_points = list(product(range(width), range(height)))
    for n in range(1, len(all_points)+1):
        for ps in combinations(all_points, n):
            todo = set(ps[1:])
            queue = [ps[0]]
            while queue:
                fresh = neighbours(queue.pop()) & todo
                queue.extend(fresh)
                todo -= fresh
            if not todo:
                yield ps


def basis(limit=7):
    left = {tuple(sorted(ps)) for ps in shapes(limit)}
    while left:
        points = min(left)
        images = orbit(points)
        assert images <= left
        left -= images
        yield points, sorted(images)

"""Check the positive certificates using xy digits and the full earlier field.
A single working set with rest or failure of the indicated set refutes a row.
Check the remaining exceptional 4 by 6 partition independently by tiling.
"""
from itertools import combinations, product
import json

V = dict(zip("NW N NE W O E SW S SE".split(),
             ((x, y) for y in (-1, 0, 1) for x in (-1, 0, 1))))
MOVING = "NW N NE W E SW S SE"
# k, h, w, targets, one cover (singletons first when k>=5), extra requirement
TABLE = [
    (1, 1, 2, "10", "E", None),
    (2, 3, 2, "11", "W E", None),
    (3, 3, 3, "10", "N NW SE", None),
    (4, 3, 4, "01 31", "W E N S", None),
    (5, 3, 6, "20 51", "NW N NE E S", "12"),
    (5, 4, 4, "10 13", "NW N SW S E", "31"),
    (6, 3, 7, "30 01 61", "NW N NE W E S", "22"),
    (6, 4, 5, "20 23", "NW N NE SW S SE", None),
    (7, 3, 9, "20 81 52", "NW N NE E SW S SE", None),
    (7, 4, 6, "20 51 23", "NW N NE E SW S SE", None),
    (7, 5, 5, "10 21 24", "NW N NE W SW S SE", None),
    (8, 3, 10, "30 01 91 62", MOVING, None),
    (8, 4, 7, "30 01 61 33", MOVING, None),
    (8, 5, 5, "00 11 41 24", MOVING, None),
]


def full(k, h, w, targets, given, extra):
    def point(token):
        a, b = map(int, token)
        return a, b

    x = set(product(range(w), range(h)))
    y = set(map(point, targets.split()))
    assert y and y <= x
    dark = x-y
    needs = {p: {d for d, (dx, dy) in V.items()
                 if (p[0]+dx, p[1]+dy) not in dark} for p in x}
    singles = {next(iter(a)): p for p, a in sorted(needs.items()) if len(a) == 1}
    if k >= 5:
        assert set(singles) == set(given.split()[:k-int(bool(extra))])
    if extra is not None:
        cause = needs[point(extra)]
        assert len(singles) == k-1 and not cause & (set(singles) | {"O"})
        assert cause == ({"SW", "S", "SE"} if extra != "31" else {"NE", "E", "SE"})
    workable = [c for c in combinations(V, k)
                if all(not a.isdisjoint(c) for a in needs.values())]
    assert set(given.split()) in list(map(set, workable))
    assert all("O" not in c for c in workable)
    return dict(k=k, height=h, width=w, new_xy=sorted(y), forced_by=singles,
                working_sets=workable,
                additional_requirement=None if extra is None else sorted(cause))


def partitions(h, w):
    interior = set(product(range(1, w-1), range(1, h-1)))
    assert len(interior) == 8
    # Every later target alone forces each old interior neighbour. No
    # two targets may reach the same old interior point for a singleton.
    tiles = {}
    for i, j in product(range(w), range(h)):
        velocities = {p: (i-p[0], j-p[1]) for p in interior
                      if (i-p[0], j-p[1]) in V.values()}
        if velocities:
            tiles[i, j] = velocities

    def extend(left, used):
        if not left:
            yield len(used)
            return
        first = min(left)
        for tile in tiles.values():
            if first in tile and tile.keys() <= left:
                yield from extend(left-tile.keys(), used | set(tile.values()))

    counts = list(extend(interior, set()))
    return {n: counts.count(n) for n in sorted(set(counts))}


if __name__ == '__main__':
    tiles = {f"{h}x{w}": partitions(h, w) for h, w in [(3, 10), (4, 6)]}
    assert 8 in tiles["3x10"] and 8 not in tiles["4x6"]
    print(json.dumps(dict(rows=[full(*row) for row in TABLE],
                          distinct_velocities_per_tiling=tiles), sort_keys=True))

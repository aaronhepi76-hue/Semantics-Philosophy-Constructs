"""Examiner checks for roles.md and contact-output.md. Run python3 -ISB kinds.py.

The positive check is a reduction to the height argument, not a test of every
film. On the other partitions we check local projections, cycle lengths and
movement counts. No claim about selecting or transmitting one movement.
"""
from collections import Counter
from itertools import pairwise, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import witness as w


NESW = "NESW"


def partitions():
    # Every labelling uses at most four names. Order blocks by first appearance.
    for word in product(range(4), repeat=4):
        yield tuple("".join(h for h, a in zip(NESW, word) if a == b)
                    for b in dict.fromkeys(word))


def reductions(blocks):
    # List every tested signed height change determined by the given labels.
    heights = {"x+y": (1, 1), "x-y": (1, -1), "x": (1, 0), "y": (0, 1)}
    for name, (a, b) in heights.items():
        change = {h: a*x+b*y for h, (x, y) in w.MOVE.items()}
        if all(len({change[h] for h in group}) == 1 for group in blocks):
            yield name


def rotate(g, turns):
    def point(x, y):
        for _ in range(turns):
            x, y = -y, x
        return x, y

    def path(points):
        return [point(x, y) for x, y in points]

    return g._replace(middle=path(g.middle), outer=list(map(path, g.outer)),
                      bridges=list(map(path, g.bridges)), leaves=path(g.leaves))


def cycles(adj):
    # Start at the least vertex and keep just one orientation per simple cycle.
    for start in adj:
        def visit(path):
            for v in adj[path[-1]]:
                if v == start and len(path) >= 4 and path[1] < path[-1]:
                    yield frozenset(w.edge(a, b) for a, b in pairwise(path+[start]))
                elif v > start and v not in path:
                    yield from visit(path+[v])
        yield from visit([start])


def stable(adj, kinds, marks):
    """Rank counted reports directly. No circuit labels or projection indices."""
    ranks = {v: w.role(v) for v in adj}
    for _ in range(len(adj)):
        rows = {}
        for u, neighbours in adj.items():
            reports = []
            for v in neighbours:
                e = w.edge(u, v)
                reports.append((kinds[e], e in marks, ranks[v]))
            rows[u] = ranks[u], tuple(sorted(reports))
        order = {row: i for i, row in enumerate(sorted(set(rows.values())))}
        new = {u: order[row] for u, row in rows.items()}
        if ranks == new:
            return ranks
        ranks = new
    raise AssertionError("No stable round")


def project(g, adj, kinds, marks, film):
    # Circuit labels and indices are examiner data. In the leaf case collapse
    # all circuits and fold both bridges, retaining repeated incident reports.
    p = g.period
    centre, outer = {"A": "QP", "B": "PQ", "leaves": "PP"}[film]
    label = {v: (centre, j % p) for j, v in enumerate(g.middle[:-1])}
    for c, b, leaf in zip(g.outer, g.bridges, g.leaves):
        label.update({v: (outer, j) for j, v in enumerate(c[:-1])})
        d = len(b)-1
        for i, v in enumerate(b[1:-1], 1):
            j = {"A": d-i, "B": i, "leaves": min(i, d-i)}[film]
            label[v] = ("C", j)
        label[leaf] = ("L", 0)
    assert label.keys() == adj.keys() and len(set(marks)) == 2
    assert set(marks) <= kinds.keys()
    step = {(u, v): (label[u], label[v], kind, (u, v) in marks)
            for (u, v), kind in kinds.items()}
    ranks = stable(adj, kinds, marks)
    rows, classes = {}, {}
    for u, neighbours in adj.items():
        reports = sorted(step[w.edge(u, v)] for v in neighbours)
        row = w.role(u), reports
        assert rows.setdefault(label[u], row) == row
        assert classes.setdefault(label[u], ranks[u]) == ranks[u]
    # Thus each type has a common time role and identical counted neighbours
    # of every type and kind, an induction certificate for every round.
    if film == "leaves":
        for j in range(p):
            sites = [g.outer[0][j], g.outer[1][j], g.middle[j], g.middle[j+p]]
            edges = [w.edge(c[j], c[j+1]) for c in g.outer]
            edges += [w.edge(g.middle[k], g.middle[k+1]) for k in (j, j+p)]
            assert len({label[v] for v in sites}) == len({step[e] for e in edges}) == 1
    else:
        assert set(Counter(label.values()).values()) == {2}
        assert set(Counter(step.values()).values()) == {2}
    return rows, Counter(label.values()), Counter(step.values()), classes


def negative(blocks, drawings):
    single = [h for h in blocks if len(h) == 1]
    if single:
        high, = single
        turns = NESW.index(high)
        g = rotate(drawings["north"], turns)
    else:
        assert blocks in (("NESW",), ("NS", "EW"))
        turns = 0
        g = drawings["fixed"]
    _, points, a, b = w.inputs(g)
    d = len(g.bridges[0])-1
    adj, contacts = w.induced(g, points, d)
    value = {h: group for group in blocks for h in group}
    kinds = {e: value[w.heading(e)] for e in contacts}
    if single:
        assert {w.heading(e) for e in a+b} == {high}
        for bridge in g.bridges:
            assert [i for i, e in enumerate(pairwise(bridge))
                    if kinds[w.edge(*e)] == high] == [0, d-1]

    # Same film, both leaf steps marked. Check every circuit vertex and step,
    # including both attachments of the middle circuit and both short starts.
    leaves = [w.edge(c[d//2], leaf) for c, leaf in zip(g.bridges, g.leaves)]
    *_, classes = project(g, adj, kinds, leaves, "leaves")
    found = list(cycles(adj))
    assert len(found) == 3
    for circuit in [*g.outer, g.middle]:
        edges = frozenset(w.edge(u, v) for u, v in pairwise(circuit))
        assert edges in found
        for u, v in pairwise(circuit):
            assert [c for c in found if w.edge(u, v) in c] == [edges]
            assert [c for c in found if any(u in e for e in c)] == [edges]
    lengths = sorted(map(len, found))
    assert lengths == [g.period, g.period, 2*g.period]

    # Distinct A/B films. Return to the two circuit marks on each.
    assert project(g, adj, kinds, a, "A") == project(g, adj, kinds, b, "B")
    moves = list(w.movements(adj, points))
    def counts(marks):
        hist = Counter(len(m.intersection(marks)) for m in moves)
        return [hist[i] for i in range(3)]
    assert counts(a) == [2, 4, 2] and counts(b) == [4, 0, 4]
    assert counts(leaves) == [0, 0, 8]
    return dict(drawing=g.name, clockwise=turns, cycles=lengths,
                leaf_classes=len(set(classes.values())),
                circuit_index=g.offset, A=counts(a), B=counts(b))


if __name__ == "__main__":
    assert __debug__
    all_blocks = sorted(set(partitions()))
    assert Counter(map(len, all_blocks)) == {1: 1, 2: 7, 3: 6, 4: 1}
    drawings = {g.name: g._replace(offset=int(g.name == "north"))
                for g in w.drawings() if g.name in ("north", "fixed")}
    for g in drawings.values():
        w.check(g)
    positive, failures = {}, {}
    for blocks in all_blocks:
        key = "|".join(blocks)
        heights = list(reductions(blocks))
        if heights:
            positive[key] = heights
        else:
            failures[key] = negative(blocks, drawings)
    assert len(positive) == 9 and len(failures) == 6
    print('{')
    print('  "heights": ' + json.dumps(positive) + ',')
    print('  "key": "Clockwise quarter turns. With both leaf steps marked, count stable site classes.'
          ' The four starts tie, as do corresponding circuit steps. Each lies on exactly one cycle.'
          ' A and B mark circuit steps instead. Counts by zero, one and two uses.",')
    print('  "counterexamples": {')
    print(',\n'.join('    ' + json.dumps(k) + ': ' + json.dumps(v) for k, v in failures.items()))
    print('  }\n}')

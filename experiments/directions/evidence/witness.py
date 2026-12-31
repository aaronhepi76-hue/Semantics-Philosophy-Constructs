"""Direct geometric and movement checks for fixed.md, north.md and same-heading.md.

Run with python3 -ISB witness.py > witness.json. Coordinates and projection
indices are examiner data. cases() exports only occupied points and test marks.
"""
from collections import Counter, namedtuple
from itertools import combinations, pairwise, permutations, product
import json


MOVE = {"E": (1, 0), "S": (0, 1), "W": (-1, 0), "N": (0, -1)}
HEADING = {v: k for k, v in MOVE.items()}
Drawing = namedtuple("Drawing", "name period offset middle outer bridges leaves")


def path(start, runs, scale=1):
    x, y = start
    points = [start]
    for word in runs.split():
        dx, dy = MOVE[word[0]]
        for _ in range(int(word[1:] or 1) * scale):
            x, y = x + dx, y + dy
            points.append((x, y))
    return points


def drawings():
    # Each bridge runs from the middle circuit to an outer one, left then right.
    middle = path((0, 0), "E4 S2 E2 S2 E2 S4 W4 N2 W2 N2 W2 N4")
    left = path((-2, 0), "W4 S2 E2 S2 E2 N4")
    right = [(8-x, 8-y) for x, y in left]
    bridges = [path((0, 0), "W2"), path((8, 8), "E2")]
    yield Drawing("fixed", 16, 0, middle, [left, right], bridges, [(-1, -1), (9, 9)])

    middle = path((0, 0), "S3 W12 S W4 N W12 N3 E3 S E3 N E N E N E N E3 "
                           "S E4 N E3 S E S E S E S E3 N E3")
    left = path((-32, 0), "S3 W12 S W3 N3 E12 N E3")
    right = path((6, 0), "S3 E12 S E3 N3 W12 N W3")
    bridges = [path((-26, 0), "N2 W6 S2"), path((0, 0), "N2 E6 S2")]
    yield Drawing("north", 38, 0, middle, [left, right], bridges, [(-29, -3), (3, -3)])

    for a in (1, 2, 4):
        middle = path((0, 0), "E4 S2 E2 N2 E2 S4 W4 S2 W2 N2 W2 N4", a)
        left = path((-6, 0), "W4 S2 E2 S2 E2 N4", a)
        right = path((8*a+6, 4*a), "E4 S2 W2 S2 W2 N4", a)
        bridges = [path((0, 0), "W6"), path((8*a, 4*a), "E6")]
        leaves = [(-3, 1), (8*a+3, 4*a+1)]
        yield Drawing(f"same-{a}", 16*a, 4*a+2*(a//2), middle, [left, right], bridges, leaves)


def role(point):
    return sum(point) % 2


def edge(u, v):
    assert role(u) != role(v)
    return (u, v) if role(u) == 0 else (v, u)


def heading(contact):
    (x, y), (s, t) = contact
    return HEADING[s-x, t-y]


def inputs(g):
    points = set(g.middle).union(*g.outer, *g.bridges, g.leaves)
    j = g.offset
    marks_a = [edge(c[j], c[j+1]) for c in g.outer]
    marks_b = [edge(g.middle[i], g.middle[i+1]) for i in (j, j+g.period)]
    return g.name, points, marks_a, marks_b


def cases():
    """Yield name, set of (x,y) points, A and B lists of (early,late) pairs."""
    for g in drawings():
        yield inputs(g)


def induced(g, points, d):
    p = g.period
    for circuit, n in zip([g.middle, *g.outer], [2*p, p, p]):
        assert circuit[0] == circuit[-1] and len(set(circuit)) == n == len(circuit)-1
    assert {b[0] for b in g.bridges} == {g.middle[0], g.middle[p]}
    assert all(len(b) == d+1 and b[-1] == c[0] for b, c in zip(g.bridges, g.outer))
    assert Counter(map(role, points)) == {0: 2*p+d, 1: 2*p+d}
    intended = [edge(u, v) for walk in [g.middle, *g.outer, *g.bridges] for u, v in pairwise(walk)]
    intended += [edge(b[d//2], leaf) for b, leaf in zip(g.bridges, g.leaves)]
    actual = {edge(u, v) for u, v in combinations(points, 2)
              if abs(u[0]-v[0]) + abs(u[1]-v[1]) == 1}
    assert Counter(intended) == Counter(actual), (set(intended)-actual, actual-set(intended))
    adj = {u: set() for u in points}
    for u, v in actual:
        adj[u].add(v)
        adj[v].add(u)
    reached = set()
    todo = [g.middle[0]]
    while todo:
        u = todo.pop()
        if u not in reached:
            reached.add(u)
            todo.extend(adj[u]-reached)
    assert reached == points
    return adj, actual


def project(g, adj, contacts, marks, outer_marked, d):
    p = g.period
    outer, middle = ("P", "Q") if outer_marked else ("Q", "P")
    label = {v: (middle, i % p) for i, v in enumerate(g.middle[:-1])}
    for c, b, leaf in zip(g.outer, g.bridges, g.leaves):
        label.update({v: (outer, i) for i, v in enumerate(c[:-1])})
        bridge = b[::-1] if outer_marked else b
        label.update({v: ("C", i) for i, v in enumerate(bridge[1:-1], 1)})
        label[leaf] = ("L", 0)
    assert set(label) == set(adj)
    assert all(role(v) == label[v][1] % 2 for v in adj)
    assert len(set(label.values())) == 2*p+d and set(Counter(label.values()).values()) == {2}
    pairs = Counter((label[u], label[v]) for u, v in contacts)
    assert len(pairs) == 2*p+d+1 and set(pairs.values()) == {2}
    expected = (("P", g.offset), ("P", g.offset+1))
    if g.offset % 2:
        expected = expected[::-1]
    assert len(set(marks)) == 2 and {e for e in contacts if tuple(map(label.get, e)) == expected} == set(marks)

    def kind(u, v):
        direction = heading(edge(u, v))
        if g.name == "north":
            return int(direction == "N")
        return "H" if direction in "EW" else "V"

    if g.name == "north":
        for c in [g.middle, *g.outer]:
            assert [i for i, e in enumerate(pairwise(c)) if kind(*e)] == [
                j+k for j in range(0, len(c)-1, p) for k in (1, 15, 20, 34)]
        for b, leaf in zip(g.bridges, g.leaves):
            assert [i for i, e in enumerate(pairwise(b)) if kind(*e)] == [0, 9]
            assert not kind(b[5], leaf)

    # Compare incidence under the exact same neighbour-type bijection, including
    # ordered pairs of contacts at a meeting when unsigned turns are supplied.
    rows = {}
    for u in adj:
        vs = sorted(adj[u], key=label.get)
        assert len({label[v] for v in vs}) == len(vs)
        slots = tuple((label[v], role(v), edge(u, v) in marks, kind(u, v)) for v in vs)
        turns = () if g.name == "north" else tuple(
            (v[0]+w[0], v[1]+w[1]) == (2*u[0], 2*u[1]) for v, w in permutations(vs, 2))
        row = role(u), slots, turns
        assert rows.setdefault(label[u], row) == row
    return rows


def movements(adj, left):
    if not left:
        yield frozenset()
        return
    u = min(left, key=lambda v: (len(left & adj[v]), v))
    for v in sorted(left & adj[u]):
        for partial in movements(adj, left-{u, v}):
            yield partial | {edge(u, v)}


def check(g):
    name, points, a, b = inputs(g)
    d = {"fixed": 2, "north": 10}.get(name, 6)
    adj, contacts = induced(g, points, d)
    rows_a = project(g, adj, contacts, a, True, d)
    rows_b = project(g, adj, contacts, b, False, d)
    assert rows_a == rows_b
    # north.md proposes SSSS, but the actual E3 at indices 36..38 ends at
    # (-25,0). Index 38 points east and still has the proposed low signal.
    north = "NNNN" if g.offset == 1 else "SSSE"
    assert "".join(map(heading, a+b)) == {"fixed": "WEEW", "north": north}.get(name, "SSSS")

    # Compare enumeration on the full induced graph with the proposed factorisation.
    m = d//2
    forced = {edge(c[m], leaf) for c, leaf in zip(g.bridges, g.leaves)}
    for c in g.bridges:
        for i in [*range(1, m, 2), *range(m+1, d, 2)]:
            forced.add(edge(c[i], c[i+1]))
    cycles = [[edge(u, v) for u, v in pairwise(c)] for c in [g.middle, *g.outer]]
    predicted = {frozenset(forced).union(*choices)
                 for choices in product(*[(c[::2], c[1::2]) for c in cycles])}
    found = list(movements(adj, points))
    assert len(found) == len(predicted) == 8 and set(found) == predicted
    assert frozenset.intersection(*found) == forced
    assert all({v for e in cover for v in e} == points and len(cover)*2 == len(points)
               for cover in found)

    def record(marks, expected):
        counts = Counter(tuple(e in cover for e in marks) for cover in found)
        four = [counts[key] for key in product((False, True), repeat=2)]
        assert four == expected
        return dict(marks=marks, headings="".join(map(heading, marks)),
                    uses=[four[0], four[1]+four[2], four[3]], joint=four)

    return dict(name=name, period=g.period, index=g.offset, per_time=len(points)//2,
                contacts=len(contacts), site_types=len(rows_a), contact_types=len(contacts)//2,
                grant="north" if name == "north" else "axis and unsigned turn",
                movements=len(found), forced=len(forced), impossible=len(contacts-set().union(*found)),
                A=record(a, [2, 2, 2, 2]), B=record(b, [4, 0, 0, 4]))


if __name__ == "__main__":
    assert __debug__
    results = [check(g) for g in drawings()]
    key = dict(
        coordinates="(x,y), east +x, south +y, even sum earlier. Each step is [earlier,later].",
        order="A left then right, B first then second half. Index starts at zero within each period.",
        counts="uses by total 0,1,2. joint by mark indicators 00,01,10,11. Two copies per type.",
        correction="In north, B step 38 points east. All four north signals are low.")
    lines = [f'  "{field}": {json.dumps(value)}' for field, value in key.items()]
    cases_text = ",\n".join("    " + json.dumps(row) for row in results)
    lines.append('  "cases": [\n' + cases_text + '\n  ]')
    print("{\n" + ",\n".join(lines) + "\n}")

"""Two tests of finite local decisions. Run python3 -ISB waiting.py > waiting.json.

Only time roles and multisets enter the record refinement. Coordinates, the
projections, distances and complete movements belong to the examiner.
"""

import json
from collections import Counter
from itertools import pairwise


def role(p):
    return sum(p) % 2  # even is early


def step(p, q):
    return (q, p) if role(p) else (p, q)


def grid(walks, links=()):
    """Recover every axial contact, then check against the specified traces."""
    sites = {p for walk in walks for p in walk}
    graph = {(x, y): sites.intersection(((x-1, y), (x+1, y), (x, y-1), (x, y+1)))
             for x, y in sites}
    intended = [step(*e) for walk in walks for e in pairwise(walk)]
    intended.extend(step(*e) for e in links)
    actual = {(p, q) for p in sites if not role(p) for q in graph[p]}
    assert actual == set(intended) and len(actual) == len(intended)
    assert 2 * sum(map(role, sites)) == len(sites)
    return graph


def movements(graph):
    """Branch on all partners of the first still uncovered site, in either role."""
    stack = [(set(graph), set())]
    while stack:
        free, chosen = stack.pop()
        if not free:
            yield chosen
            continue
        p = min(free)
        for q in graph[p] & free:
            stack.append((free - {p, q}, chosen | {step(p, q)}))


def inspect(graph, middle, witness=None):
    count = uses = 0
    found = False
    for choice in movements(graph):
        count += 1
        uses += middle in choice
        found |= choice == witness
    assert count and (witness is None or found)
    return dict(sites=len(graph), steps=sum(map(len, graph.values())) // 2,
                movements=count, using_middle=uses)


def histories(base, graph, project, ends, middle):
    """Test the projection and read after each full round of site updates."""
    assert set(project) == set(graph)
    assert all(role(p) == role(q) for p, q in project.items())
    for p in graph:
        local = Counter(project[q] for q in graph[p])
        target = Counter(base[project[p]])
        assert local <= target and target.total() - local.total() == (p in ends)
    distance = {p: 0 for p in ends}
    queue = list(ends)
    for p in queue:
        for q in graph[p]:
            if q not in distance:
                distance[q] = distance[p] + 1
                queue.append(q)
    limit = min(distance[p] for p in middle)
    a, b = ({p: role(p) for p in g} for g in (base, graph))
    for h in range(limit + 2):
        # No label numbers are shared across rounds. Within each round the
        # two graphs use one dictionary of exact descriptions, including repeats.
        assert all((b[p] == a[project[p]]) == (h <= distance[p]) for p in graph)
        if any(b[p] != a[project[p]] for p in middle):
            assert h == limit + 1
            return dict(equal_through=h-1, first_difference=h)
        labels = {}

        def update(g, old):
            new = {}
            for p, neighbours in g.items():
                record = old[p], tuple(sorted(old[q] for q in neighbours))
                new[p] = labels.setdefault(record, len(labels))
            return new

        a, b = update(base, a), update(graph, b)
    raise AssertionError("Middle records did not separate")


MIDDLE = ((0, 0), (0, 1))


def path(square, cycle, k):
    line = [(x, 0) for x in range(-2*k, 2*k)]
    graph = grid([line])
    project = {p: cycle[p[0] % 4] for p in line}
    middle = step(*line[2*k-1:2*k+1])
    assert tuple(map(project.get, middle)) == MIDDLE
    record = histories(square, graph, project, [line[0], line[-1]], middle)
    assert record["first_difference"] == 2*k
    witness = {step(*e) for e in zip(line[::2], line[1::2])}
    counts = inspect(graph, middle, witness)
    assert (counts["movements"], counts["using_middle"]) == (1, 0)
    return dict(k=k, **counts, **record)


def rail(m, y, period):
    x = -6*m
    points = [(x, y)]
    for move in period * (2*m):
        x += move == "R"
        y += (move == "D") - (move == "U")
        points.append((x, y))
    return points


def ladder(joined, perimeters, m):
    rails = [rail(m, 0, "RRURRRRD"), rail(m, 1, "DRRRRURR")]
    rungs = [((6*j, 0), (6*j, 1)) for j in range(-m, m+1)]
    graph = grid(rails, rungs)
    assert len(graph) == 32*m + 2
    project = {p: cycle[i % 8] for row, cycle in zip(rails, perimeters)
               for i, p in enumerate(row)}
    assert tuple(map(project.get, MIDDLE)) == MIDDLE
    ends = [p for row in rails for p in (row[0], row[-1])]
    record = histories(joined, graph, project, ends, MIDDLE)
    assert record["first_difference"] == 8*m + 1
    witness = {MIDDLE}
    for row in rails:
        for part in (row[:8*m], row[8*m+1:]):
            assert len(part) == 8*m
            witness.update(step(*e) for e in zip(part[::2], part[1::2]))
    counts = inspect(graph, MIDDLE, witness)
    assert (counts["movements"], counts["using_middle"]) == (2*m+1, 1)
    return dict(m=m, **counts, **record)


def main():
    cycle = [(0, 0), (1, 0), (1, 1), (0, 1)]
    square = grid([cycle + cycle[:1]])
    perimeters = [
        [(0, 0), (-1, 0), (-2, 0), (-2, -1), (-2, -2), (-1, -2), (0, -2), (0, -1)],
        [(0, 1), (1, 1), (2, 1), (2, 2), (2, 3), (1, 3), (0, 3), (0, 2)]]
    joined = grid([c + c[:1] for c in perimeters], [MIDDLE])
    yes, no = inspect(square, MIDDLE), inspect(joined, MIDDLE)
    assert (yes["movements"], yes["using_middle"]) == (2, 1)
    assert (no["movements"], no["using_middle"]) == (4, 0)
    sizes = (1, 2, 4, 8, 16)
    return dict(
        read="Depth zero gives the two time roles. Each round retains the old "
             "site record and the multiset of neighbouring records. Read both "
             "ends in time order after the indicated number of rounds.",
        check="All axial contacts checked. Projections preserve the incident "
              "multisets except at rail or path ends. All complete movements "
              "enumerated separately. Counts using the specified step are "
              "for the square edge, path centre, sole crossing or middle rung.",
        square=yes, paths=[path(square, cycle, k) for k in sizes],
        joined_perimeters=no, ladders=[ladder(joined, perimeters, m) for m in sizes])


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))

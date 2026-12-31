"""Two investigator checks for the moving-square proposals at a84b6dc.

Run python3 -ISB census.py > census.json. All 2n labelled points are present.
Internally early points are 0..n-1 and late points n..2n-1. Each edge is
stored early first. All graphs and subsets are visited in increasing size.
"""

import json
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial


def subsets(edges):
    edges = sorted(edges)
    for size in range(len(edges) + 1):
        yield from map(frozenset, combinations(edges, size))


def complete_graph(n):
    return frozenset(product(range(n), range(n, 2 * n)))


def assignments(n):
    return [frozenset(enumerate(p)) for p in permutations(range(n, 2 * n))]


def link(a, b):
    return (a, b) if a < b else (b, a)


def neighbours(n, graph):
    adj = [set() for _ in range(2 * n)]
    for a, b in graph:
        adj[a].add(b)
        adj[b].add(a)
    return adj


def pairs(n, edges):
    return [[a, b - n] for a, b in sorted(edges)]


def movements(n, choices):
    return sorted([b - n for a, b in sorted(m)] for m in choices)


def reduce_lines(n, graph, marks, pins=()):
    """Visit each incidence pair once. Keep individual parallel lines and loops."""
    adj = neighbours(n, graph)
    keep = {v for v, row in enumerate(adj) if len(row) != 2}
    keep.update(pins)
    keep.update(v for mark in marks for v in mark)
    unseen = set(graph)

    def follow(a, b, stops):
        while True:
            unseen.remove(link(a, b))
            if b in stops:
                return b
            a, b = b, next(iter(adj[b] - {a}))

    lines = []
    for v in sorted(keep):
        for w in sorted(adj[v]):
            edge = link(v, w)
            if edge in unseen:
                end = follow(v, w, keep)
                lines.append((v, end, edge if edge in marks else None))
    circles = 0
    while unseen:
        a, b = min(unseen)
        follow(a, b, {a})
        circles += 1
    return {v: v < n for v in sorted(keep)}, lines, circles


def solve_lines(roles, lines, circles):
    """No original graph or lengths. A returning line contributes twice at v."""
    counts = Counter()
    for bits in product((0, 1), repeat=len(lines)):
        load = dict.fromkeys(roles, 0)
        selected = set()
        for (v, w, mark), bit in zip(lines, bits):
            load[v] += bit
            load[w] += bit if roles[v] != roles[w] else 1 - bit
            if bit and mark is not None:
                selected.add(mark)
        if all(x == 1 for x in load.values()):
            counts[frozenset(selected)] += 2 ** circles
    return counts


def marked_census():
    n = 3
    pool = assignments(n)
    totals = Counter()
    features = Counter()
    first = None
    for graph in subsets(complete_graph(n)):
        direct = [m for m in pool if m <= graph]
        totals["graphs"] += 1
        totals["legal_graphs"] += bool(direct)
        for marks in subsets(graph):
            roles, lines, circles = reduce_lines(n, graph, marks)
            ends = [link(v, w) for v, w, mark in lines if mark is None]
            features["parallel_unmarked"] += len(ends) != len(set(ends))
            features["returning"] += any(v == w for v, w in ends)
            features["free_circle"] += bool(circles)
            incident = {v for a, b, _ in lines for v in (a, b)}
            features["isolated"] += bool(roles.keys() - incident)
            got = solve_lines(roles, lines, circles)
            want = Counter(m & marks for m in direct)
            # Each key gives the present marks. All other marks are absent.
            # Missing keys have zero multiplicity, including on illegal graphs.
            totals["graph_mark_pairs"] += 1
            totals["legal_pairs"] += bool(direct)
            totals["patterns_including_zeros"] += 2 ** len(marks)
            totals["patterns_present"] += len(want)
            totals["completions"] += want.total()
            totals["distribution_mismatches"] += got != want
            if got != want and first is None:
                differing = [k for k in got.keys() | want.keys() if got[k] != want[k]]
                key = min(differing, key=sorted)
                first = dict(graph=pairs(n, graph), marks=pairs(n, marks),
                             present=pairs(n, key), direct=want[key], reduced=got[key])
    assert totals["graph_mark_pairs"] == 3 ** 9
    assert totals["patterns_including_zeros"] == 4 ** 9
    assert totals["completions"] == factorial(n) * 2 ** n * 3 ** (n * n - n)
    assert all(features.values())
    return dict(totals=totals, pairs_with_feature=features, first_mismatch=first)


def examples():
    n = 4
    pool = assignments(n)

    def checked(graph, marks):
        actual = solve_lines(*reduce_lines(n, graph, marks))
        assert actual == Counter(m & marks for m in pool if m <= graph)
        return actual

    early = [1, 3, 5, 7]

    def interval(late):
        return {(a, b) for a, b in complete_graph(n) if abs(early[a] - late[b - n]) == 1}

    steps = {}
    for late in ([0, 2, 4, 6], [2, 4, 6, 8]):
        graph = interval(late)
        mark = (early.index(3), n + late.index(4))
        assert mark in graph
        marks = frozenset([mark])
        counts = checked(graph, marks)
        steps["".join(map(str, late))] = dict(present=counts[marks], absent=counts[frozenset()])

    # Keep positions alone, ranking survivors left to right.
    late = [2, 4, 6, 8]
    graph = interval(late)
    positions = {}
    for destination in (4, 6):
        pins = [early.index(3), n + late.index(destination)]
        roles, lines, circles = reduce_lines(n, graph, set(), pins)
        order = sorted(roles, key=(early + late).__getitem__)
        ranks = {v: i for i, v in enumerate(order)}
        shape = dict(roles="".join("E" if roles[v] else "L" for v in order),
                     pins=[ranks[v] for v in pins], circles=circles,
                     lines=sorted(link(ranks[a], ranks[b]) for a, b, _ in lines))
        positions[destination] = dict(adjacent=tuple(pins) in graph, shape=shape)
    assert positions[4]["shape"] == positions[6]["shape"]
    assert positions[4]["adjacent"] and not positions[6]["adjacent"]

    def red_counts(graph, reds, labels):
        marks = frozenset(e for e in graph if e[0] in reds)
        counts = checked(graph, marks)
        possible = Counter()
        for selected, multiplicity in counts.items():
            destinations = sorted(labels[b - n] for a, b in selected)
            possible["".join(map(str, destinations))] += multiplicity
        return possible

    late = [0, 2, 4, 6]
    ring = {(a, b) for a, b in complete_graph(n) if (early[a] - late[b - n]) % 8 in (1, 7)}
    ladder = {(a, b) for a, b in complete_graph(n) if abs(a - (b - n)) <= 1}
    colours = dict(ring_15=red_counts(ring, {0, 2}, late),
                   ladder_RBRB=red_counts(ladder, {0, 2}, range(4)),
                   ladder_BRRB=red_counts(ladder, {1, 2}, range(4)))
    return dict(step_3_to_4=steps, early_3_and_late_position=positions,
                red_destination_pairs=colours)


def simple_cycles(n):
    """Every cycle in the complete graph, independent of the blocking rules."""
    cycles = set()
    for k in range(2, n + 1):
        for left in permutations(range(n), k):
            for right in permutations(range(n, 2 * n), k):
                cycles.add(frozenset((a, right[j]) for i, a in enumerate(left)
                                     for j in (i - 1, i)))
    return cycles


def is_cactus(graph, cycles):
    seen = set()
    for cycle in cycles:
        if cycle <= graph:
            if not seen.isdisjoint(cycle):
                return False
            seen.update(cycle)
    return True


def closure(n, graph):
    live = graph
    while True:
        adj = neighbours(n, live)
        block = set()
        for v, row in enumerate(adj):
            if len(row) == 1:
                w, = row
                block.update(link(w, x) for x in adj[w] - {v})
            for first in row:
                previous, current = v, first
                while current != v and len(adj[current]) == 2:
                    previous, current = current, next(iter(adj[current] - {previous}))
                if current == v:
                    block.update(link(v, x) for x in row - {first, previous})
        if not block:
            return live
        live = live - block


def expand_components(n, live):
    """Form the full product by walking each residual component once."""
    adj = neighbours(n, live)
    visited = set()
    result = {frozenset()}
    loops = 0
    for start, row in enumerate(adj):
        if start in visited:
            continue
        if len(row) == 1:
            end, = row
            if len(adj[end]) != 1:
                return None
            visited.update((start, end))
            options = [frozenset([link(start, end)])]
        elif len(row) == 2:
            walk = []
            a, b = start, min(row)
            while a not in visited:
                visited.add(a)
                walk.append(link(a, b))
                if len(adj[b]) != 2:
                    return None
                a, b = b, next(iter(adj[b] - {a}))
            if a != start or len(walk) % 2:
                return None
            options = [frozenset(walk[::2]), frozenset(walk[1::2])]
            loops += 1
        else:
            return None
        result = {m | option for m in result for option in options}
    return loops, result


def two_squares(n, graph, usable):
    """Test the predicted minimum shape using only direct movement evidence."""
    if n != 4 or len(graph - usable) != 2:
        return False
    (a, b), (c, d) = sorted(graph - usable)
    return a != c and b != d and usable == {
        (u, v) for u, v in complete_graph(n) if (u in (a, c)) != (v in (b, d))}


def closure_census(n):
    pool, cycles = assignments(n), simple_cycles(n)
    stats = Counter()
    by_loops, failures = Counter(), Counter()
    first_error = minimum = None
    for graph in subsets(complete_graph(n)):
        cactus = is_cactus(graph, cycles)
        direct = {m for m in pool if m <= graph}
        stats["graphs"] += 1
        stats["cactus_graphs"] += cactus
        if not direct:
            continue
        stats["legal"] += 1
        stats["legal_cactus"] += cactus
        stats["legal_non_cactus"] += not cactus
        stats["movements"] += len(direct)
        stats["cactus_movements"] += len(direct) if cactus else 0
        usable = set().union(*direct)
        live = closure(n, graph)
        extra = live - usable
        errors = []
        if usable - live:
            errors.append("valid edge lost")
        stats["films_losing_valid_edges"] += bool(usable - live)
        stats["cactus_false_survivor_films"] += bool(cactus and extra)
        stats["other_false_survivor_films"] += bool(not cactus and extra)
        stats["other_false_surviving_edges"] += len(extra) if not cactus else 0
        if cactus:
            if extra:
                errors.append("cactus false survivor")
            expanded = expand_components(n, live)
            if expanded is None:
                errors.append("wrong component shape")
            else:
                loops, predicted = expanded
                by_loops[loops] += 1
                if len(direct) != 2 ** loops:
                    errors.append("wrong product count")
                if predicted != direct:
                    errors.append("wrong movement set")
            stats["cactus_failure_films"] += bool(errors)
        elif extra:
            failures[len(graph)] += 1
        if errors and first_error is None:
            first_error = dict(graph=pairs(n, graph), live=pairs(n, live),
                               movements=movements(n, direct), errors=errors)
        if extra:
            if minimum is None:
                minimum = dict(points=2 * n, steps=len(graph), films=0,
                               two_squares_with_disjoint_crossings=0, unchanged=0,
                               graph=pairs(n, graph), blocked=pairs(n, graph - live),
                               false_survivors=pairs(n, extra), movements=movements(n, direct))
            if len(graph) == minimum["steps"]:
                minimum["films"] += 1
                minimum["two_squares_with_disjoint_crossings"] += two_squares(n, graph, usable)
                minimum["unchanged"] += live == graph
    assert stats["graphs"] == 2 ** (n * n)
    assert stats["movements"] == factorial(n) * 2 ** (n * n - n)
    return dict(n=n, totals=stats, cactus_films_by_remaining_cycles=by_loops,
                other_false_survivor_films_by_steps=failures, first_error=first_error,
                smallest_false_survivor=minimum)


if __name__ == "__main__":
    report = dict(marked=marked_census(), examples=examples(),
                  closure=[closure_census(n) for n in range(1, 5)],
                  labels="Census pairs [early, late] use zero-based indices on each side. "
                         "Movements list late indices in early order. Ladder columns start at 0.")
    print(json.dumps(report, sort_keys=True, indent=2))

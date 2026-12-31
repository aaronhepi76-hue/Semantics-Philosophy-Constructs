"""Examiner's reconstruction of the comparisons in scope.md and local.md.

The masks, time roles and (where applicable) common marks specify the films.
A displacement, a walk, a movement and the projection labels below belong
only to the examiner. No starting point or projection label is broadcast.
"""
from collections import Counter
from itertools import permutations
import json
from math import factorial


def occupied(rows, x0=0, y0=0):
    return {(x0+x, y0+y) for y, row in enumerate(rows)
            for x, char in enumerate(row) if char == '#'}


def turn(x, y, dx, dy):
    """Corner, horizontal side first, then around to the starting corner."""
    corners = [(x, y), (x+dx, y), (x+dx, y+dy), (x, y+dy)]
    if abs(dx) == abs(dy) == 1:
        return corners
    assert abs(dx) == abs(dy) == 2
    return [v for a, b in zip(corners, corners[1:] + corners[:1])
            for v in (a, ((a[0]+b[0])//2, (a[1]+b[1])//2))]


def point(v):
    return '(%d,%d)' % v


def step(e):
    return ' -> '.join(map(point, e))


def contacts(points, parity):
    early = sorted(v for v in points if sum(v) % 2 == parity)
    late = sorted(points.difference(early))
    assert len(early) == len(late)
    edges = {(a, b) for a in early for b in late
             if abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1}
    return early, late, edges


def neighbours(v, edges):
    for a, b in edges:
        if v == a or v == b:
            yield b if v == a else a, (a, b)


def projection(points, early, edges, marks, circuits, linked):
    # Build the proposed abstract graph independently of the induced contacts.
    roots = 'pq' if linked else 'p'
    types = {r+str(i) for r in roots for i in range(4)}
    first = {'p0', 'p2'} | ({'q1', 'q3'} if linked else set())
    abstract = {(a, b) for a in first for b in types-first if a[0] == b[0]}
    if linked:
        abstract.add(('p0', 'q0'))
    tagged = {('p0', 'p1')} if marks else set()

    # Lay each circuit over its named four-cycle, winding twice for length 8.
    image = {}
    for root, path in circuits:
        for i, v in enumerate(path):
            assert v not in image
            image[v] = root + str(i % 4)
    assert image.keys() == points
    assert Counter(image.values()) == Counter({t: 2 for t in types})

    # Compare at every point, without merging equal reports into a set.
    def reports(v, steps, marked, label):
        return Counter((label[w], e in marked) for w, e in neighbours(v, steps))

    identity = {t: t for t in types}
    for v, t in image.items():
        assert (v in early) == (t in first)
        assert reports(v, edges, marks, image) == reports(t, abstract, tagged, identity)
    pairs = Counter((image[a], image[b], (a, b) in marks) for a, b in edges)
    assert pairs == Counter({(a, b, (a, b) in tagged): 2 for a, b in abstract})
    return image


def movements(early, late, edges, marks):
    """Try every bijection directly, irrespective of cycles and marks."""
    ways = []
    uses = Counter()
    counts = Counter()
    tried = 0
    for destinations in permutations(late):
        tried += 1
        chosen = list(zip(early, destinations))
        if all(e in edges for e in chosen):
            hits = sum(e in marks for e in chosen)
            counts[hits] += 1
            uses.update(chosen)
            ways.append(dict(marked=hits, steps=list(map(step, chosen))))
    assert tried == factorial(len(early)) and ways
    return dict(bijections_tried=tried, movements=len(ways),
                by_mark_count={k: counts[k] for k in range(len(marks)+1)},
                all_movements=ways), uses


def four_steps(points, edges):
    paths = []
    for v in sorted(points):
        for w, _ in sorted(neighbours(v, edges)):
            path = [v, w]
            for _ in range(3):
                (onward,) = [z for z, _ in neighbours(path[-1], edges) if z != path[-2]]
                path.append(onward)
            paths.append(path)
    assert len(paths) == 2 * len(points)
    example, = [p for p in paths if p[:2] == [(0, 0), (1, 0)]]
    return dict(walks=len(paths), returns=sum(p[0] == p[-1] for p in paths),
                example=list(map(point, example)))


def inspect(points, parity, marks, circuits, linked=False):
    early, late, edges = contacts(points, parity)
    assert len(marks) == 2 and marks <= edges
    image = projection(points, early, edges, marks, circuits, linked)
    result, uses = movements(early, late, edges, marks)
    assert all(uses[e]*2 == result['movements'] for e in marks)
    # List both copies of each point and each step for a separate check.
    result.update(
        early_sum='odd' if parity else 'even',
        marked_steps=list(map(step, sorted(marks))),
        point_copies={t: sorted(point(v) for v in points if image[v] == t)
                      for t in sorted(set(image.values()))},
        step_copies={},
        impossible=list(map(step, sorted(edges-uses.keys()))))
    for a, b in sorted(edges):
        name = image[a] + ' -> ' + image[b]
        if (a, b) in marks:
            name += ' marked'
        result['step_copies'].setdefault(name, {})[step((a, b))] = uses[a, b]
    if linked:
        assert {frozenset(e) for e in edges-uses.keys()} == {
            frozenset({(-1, 0), (0, 0)}), frozenset({(2, 2), (3, 2)})}
    else:
        assert not result['impossible']
        projection(points, early, edges, set(), circuits, linked)
        assert all(sum(1 for _ in neighbours(v, edges)) == 2 for v in points)
        result['without_marks'] = four_steps(points, edges)
    return result


def comparisons():
    squares = inspect(occupied(['##..##', '##..##']), 0,
                      {((0, 0), (1, 0)), ((4, 0), (5, 0))},
                      [('p', turn(x, 0, 1, 1)) for x in (0, 4)])
    middle = turn(0, 0, 2, 2)
    opposite = {((0, 0), (1, 0)), ((2, 2), (1, 2))}
    perimeter = inspect(occupied(['###', '#.#', '###']), 0, opposite, [('p', middle)])
    assert squares['without_marks']['returns'] == 16
    assert perimeter['without_marks']['returns'] == 0

    shape = occupied(['##.....', '#####..', '..#.#..', '..#####', '.....##'], -2, -1)
    left, right = turn(-1, 0, -1, -1), turn(3, 2, 1, 1)
    outside = {((-1, 0), (-2, 0)), ((3, 2), (4, 2))}
    film_a = inspect(shape, 1, outside, [('p', left), ('p', right), ('q', middle)], True)
    film_b = inspect(shape, 0, opposite, [('q', left), ('q', right), ('p', middle)], True)
    for a, b in [(squares, perimeter), (film_a, film_b)]:
        assert a['by_mark_count'][1] > 0 and b['by_mark_count'][1] == 0
        for film in a, b:
            assert film['by_mark_count'][0] and film['by_mark_count'][2]
    assert film_a['movements'] == film_b['movements'] == 8
    return dict(
        key=['Each step goes from early to late. Coordinates increase right and down.',
             'p0 and p2 are early. In the connected case q1 and q3 are also early.',
             'Each step entry gives its number of uses over all complete movements.',
             'Step names and point labels belong to the examiner. The two marks are alike.',
             'Without marks, walks take four steps without immediate reversal.'],
        two_squares=squares, eight_step_perimeter=perimeter,
        connected_A=film_a, connected_B=film_b)


if __name__ == '__main__':
    print(json.dumps(comparisons(), indent=2))

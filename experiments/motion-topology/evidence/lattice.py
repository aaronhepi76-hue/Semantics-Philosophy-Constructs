"""Check induced two-picture shapes. Run with python3 -ISB lattice.py."""

from collections import Counter
from functools import cache
from itertools import combinations, product
import json


@cache
def neighbours(p):
    x, y = p
    return frozenset(((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))


def parity(p):
    return sum(p) % 2


def shapes(limit):
    """Connected, balanced, minimum degree two, up to translation only.

    Queue occupied points from the lexicographically first site (0,0).
    Processing a site settles ALL its undecided neighbours simultaneously.
    The branch for any target shape is forced by membership in that shape.
    """
    root = (0, 0)

    def expand(queue, occupied, empty, i, room):
        if i == len(queue):
            if room[0] == room[1]:
                yield occupied
            return
        p = queue[i]
        near = neighbours(p)
        undecided = sorted(q for q in near - occupied - empty if q > root)
        need = max(0, 2 - len(near & occupied))
        colour = 1 - parity(p)
        capacity = min(len(undecided), room[colour])
        for size in range(need, capacity + 1):
            left = list(room)
            left[colour] -= size
            for chosen in combinations(undecided, size):
                new_empty = empty.union(undecided).difference(chosen)
                yield from expand(queue + chosen, occupied.union(chosen),
                                  new_empty, i + 1, left)

    yield from expand((root,), frozenset([root]), frozenset(), 0, [limit - 1, limit])


def orbit(shape):
    """All distinct placements after translation to minimum point (0,0)."""
    variants = set()
    for swap, a, b in product((False, True), (-1, 1), (-1, 1)):
        points = [(a * y, b * x) if swap else (a * x, b * y) for x, y in shape]
        x0, y0 = min(points)
        variants.add(tuple(sorted((x - x0, y - y0) for x, y in points)))
    return variants


def movements(early, adjacent, used=frozenset()):
    """All assignments on the initial graph, in order of early points."""
    if not early:
        yield ()
        return
    p = early[0]
    for q in sorted(adjacent[p] - used):
        for rest in movements(early[1:], adjacent, used | {q}):
            yield ((p, q),) + rest


def endpoints(p, q):
    return (p, q) if parity(p) == 0 else (q, p)


def at_rest(initial):
    """Add all blocks at the end of a round. Edges point early to late."""
    adjacent = {p: set(qs) for p, qs in initial.items()}
    while True:
        blocks = set()
        for p, options in adjacent.items():
            assert options
            if len(options) == 1:
                q, = options
                blocks.update(endpoints(q, r) for r in adjacent[q] - {p})
            elif len(options) >= 3:
                # Degree-two starts have no competing edge on return.
                for first in options:
                    previous, current = p, first
                    while len(adjacent[current]) == 2:
                        following, = adjacent[current] - {previous}
                        previous, current = current, following
                    if current == p:
                        blocks.update(endpoints(p, r) for r in options - {first, previous})
        if not blocks:
            return {(p, q) for p in adjacent if parity(p) == 0 for q in adjacent[p]}
        for p, q in blocks:
            adjacent[p].remove(q)
            adjacent[q].remove(p)


def on_cycle(step, live):
    """Look for a path between the two ends after deleting just this step."""
    p, q = step
    seen = {p}
    while q not in seen:
        before = len(seen)
        for a, b in live - {step}:
            if a in seen or b in seen:
                seen.update((a, b))
        if len(seen) == before:
            return False
    return True


def examine(points):
    shape = frozenset(points)
    adjacent = {p: neighbours(p) & shape for p in points}
    assert min(map(len, adjacent.values())) >= 2
    early = [p for p in points if parity(p) == 0]
    assert 2 * len(early) == len(points)
    initial = {(p, q) for p in early for q in adjacent[p]}
    choices = list(movements(early, adjacent))
    if not choices:
        return None
    possible = set().union(*choices)
    live = at_rest(adjacent)
    assert possible <= live <= initial
    impossible = sorted(live - possible)
    return dict(initial_links=len(initial), live_links=len(live),
                movements=len(choices), impossible_survivors=impossible,
                impossible_on_live_cycles=[e for e in impossible if on_cycle(e, live)])


def rectangle(width, x0, y0):
    return {(x0 + x, y0 + y) for x in range(width) for y in range(5 - width)}


def illustration(points):
    """Display the chosen placement. Recompute early direction in these coordinates."""
    width = max(x for x, y in points) + 1
    height = max(y for x, y in points) + 1
    rows = [''.join('#' if (x, y) in points else '.' for x in range(width))
            for y in range(height)]
    return dict(rows=rows, **examine(sorted(points)))


def census():
    limit = 7
    fixed = {n: set() for n in range(1, limit + 1)}
    for shape in shapes(limit):
        group = fixed[len(shape) // 2]
        points = tuple(sorted(shape))
        assert points not in group
        group.add(points)
    records = []
    first = None
    witnesses = set()
    cyclical = set()
    for n, remaining in fixed.items():
        translated_count = len(remaining)
        counts = Counter()
        while remaining:
            variants = orbit(next(iter(remaining)))
            assert variants <= remaining
            remaining -= variants
            points = min(variants)
            counts['free'] += 1
            record = examine(points)
            if record is None:
                continue
            counts['legal'] += 1
            unchanged = record['initial_links'] == record['live_links']
            counts['legal_at_rest_initially'] += int(unchanged)
            if record['impossible_survivors']:
                counts['failures_after_rules'] += 1
                counts['failures_at_rest_initially'] += int(unchanged)
                if record['impossible_on_live_cycles']:
                    counts['failures_with_impossible_step_on_live_cycle'] += 1
                    cyclical.add(points)
                if first is None:
                    first = n
                if n == first:
                    witnesses.add(points)
        records.append(dict(earlier=n, fixed=translated_count, **{
            key: counts[key] for key in ('free', 'legal', 'legal_at_rest_initially',
                                         'failures_after_rules', 'failures_at_rest_initially',
                                         'failures_with_impossible_step_on_live_cycle')
        }))
    assert first == 6 and len(witnesses) == 3
    smallest = []
    for a, b in ((2, 2), (2, 3), (3, 3)):
        width = 5 - a
        points = rectangle(width, 0, 0) | rectangle(5 - b, width, a - 1)
        witnesses.remove(min(orbit(points)))
        record = illustration(points)
        assert record['initial_links'] == record['live_links'] == 15
        assert len(record['impossible_survivors']) == 1 and record['movements'] == 9
        smallest.append(dict(contacting_side_lengths=(a, b), **record))
    higher = rectangle(2, 0, 2) | set(product(range(1, 4), range(3)))
    assert cyclical == {min(orbit(higher))}
    example = illustration(higher)
    assert example['live_links'] == 19 and example['movements'] == 12
    assert len(example['impossible_on_live_cycles']) == 2
    return dict(scope='Connected induced square lattice shapes of minimum degree two '
                      'with equal parity counts. Every site required once. Even sum earlier.',
                units='Fixed counts translations once. Free and all subsequent counts '
                      'also identify rotations and reflections. Reversal of time is implicit.',
                key='Rows use # for occupied, . for empty. Coordinates (x, y) start at '
                    'zero, increasing to the right and down. Steps go from early to late.',
                counts=records, first_failure=first, smallest=smallest,
                first_failure_on_a_live_cycle=example)


if __name__ == '__main__':
    print(json.dumps(census(), indent=2))

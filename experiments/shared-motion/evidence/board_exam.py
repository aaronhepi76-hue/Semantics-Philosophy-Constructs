"""Independent examiner for the square films in agenda/common-motion.

Run python3 -ISB board_exam.py and compare stdout with board_exam.json.
The board fixes the contacts, with y increasing down the page. For each
earlier parity, retain all placements and try every bijection on balanced
connected inputs. Compare the resulting movements to the sum, axis, leaf
and contact predictions. A missed pair at an impossible contact or even
one wrong value at any contact refutes the corresponding prediction.

The three arrival comparisons were specified in scope.md and axes.md.
They test a different relation. Coordinates, movements, their union and
these selected pairs are available to the examiner. No recipient is run.
"""

import json
from collections import Counter
from itertools import combinations, permutations, product


HEADINGS = {(1, 0): 'E', (-1, 0): 'W', (0, 1): 'S', (0, -1): 'N'}
BOARD = tuple(product(range(4), repeat=2))


def displacement(s, t):
    return (t[0] - s[0], t[1] - s[1])


def axis(d):
    return 'H' if d[0] else 'V'


def connected_component(root, neighbours):
    seen = {root}
    todo = [root]
    while todo:
        for v in neighbours[todo.pop()] - seen:
            seen.add(v)
            todo.append(v)
    return seen


def leaf_test(sites, edges):
    """Remove all current leaf pairs simultaneously, keeping their steps."""
    active = set(sites)
    paired = set()
    while active:
        incident = {u: set() for u in active}
        for edge in edges:
            s, t = edge
            if s in active and t in active:
                incident[s].add(edge)
                incident[t].add(edge)
        assert all(incident.values())
        forced = {next(iter(group)) for group in incident.values() if len(group) == 1}
        if not forced:
            break
        removed = {v for edge in forced for v in edge}
        assert len(removed) == 2 * len(forced)
        active -= removed
        paired.update(forced)
    return paired, not active


def list_movements(early, late):
    """Use an independent Manhattan distance check on each bijection."""
    return [frozenset(zip(early, image)) for image in permutations(late)
            if all(abs(x - u) + abs(y - v) == 1
                   for (x, y), (u, v) in zip(early, image))]


def totals(points):
    return tuple(map(sum, zip(*points)))


def compare(early, late, movements):
    sites = early + late
    edges = {(s, t): displacement(s, t) for s in early for t in late
             if displacement(s, t) in HEADINGS}
    uses = Counter(edge for movement in movements for edge in movement)
    assert uses.keys() <= edges.keys()
    possible = {v: set() for v in sites}
    for s, t in uses:
        possible[s].add(t)
        possible[t].add(s)
    reachable = {s: connected_component(s, possible) for s in early}
    axes = {v: {axis(displacement(v, u)) for u in possible[v]} for v in sites}

    # Each dictionary records the departure at every earlier site and
    # the arrival at every later site in a single complete movement.
    steps = [{v: edges[e] for e in m for v in e} for m in movements]
    fixed = displacement(totals(early), totals(late))
    for move in steps:
        assert totals(move[v] for v in early) == fixed
    uniform = [len(set(move.values())) == 1 for move in steps]
    common = any(uniform)
    unique = len(movements) == 1
    assert common == all(uniform) == (sum(c * c for c in fixed) == len(early) ** 2)
    assert not common or unique
    assert common == (len({axis(edges[e]) for e in uses}) == 1)
    paired, exhausted = leaf_test(sites, edges)
    assert all(paired <= m for m in movements)
    assert exhausted == unique
    assert common == (exhausted and len({axis(edges[e]) for e in paired}) == 1)

    counts = Counter(legal=1, contacts=len(edges), movements=len(movements),
                     uniform=int(common), unique=int(unique))
    required = set()
    for e, d in edges.items():
        s, t = e
        pairs = {(move[s], move[t]) for move in steps}
        counts['distinct_pairs_summed_over_contacts'] += len(pairs)
        assert ((d, d) in pairs) == bool(uses[e])
        equalities = {a == b for a, b in pairs}
        different = equalities == {False}
        assert different == axes[s].isdisjoint(axes[t])
        if different:
            required.add(e)
        for move, m in zip(steps, movements):
            a, b = move[s], move[t]
            if a == (-b[0], -b[1]):
                # Check the two-edge exchange directly against the list.
                v = (s[0] + a[0], s[1] + a[1])
                r = (t[0] - b[0], t[1] - b[1])
                swapped = (m - {(s, v), (r, t)}) | {e, (r, v)}
                assert swapped in movements and axis(a) != axis(d)
                counts['opposite_pair_occurrences'] += 1
        if uses[e]:
            assert not different
            counts['compulsory' if uses[e] == len(movements) else 'variable'] += 1
            continue
        counts['impossible'] += 1
        assert t not in reachable[s]
        departures = {displacement(s, u) for u in possible[s]}
        arrivals = {displacement(u, t) for u in possible[t]}
        assert pairs == set(product(departures, arrivals))
        assert all((a == b) == (axis(a) == axis(b)) for a, b in pairs)
        if axes[s].isdisjoint(axes[t]):
            expected, kind = {False}, 'always_different'
        elif axes[s] == axes[t] and len(axes[s]) == 1:
            expected, kind = {True}, 'always_equal'
        else:
            expected, kind = {True, False}, 'optional'
        assert equalities == expected
        counts['impossible_' + kind] += 1

    # Exchange of the two quantifiers changes the question.
    assert (not common) == all(any(move[s] != move[t] for s, t in edges) for move in steps)
    assert common == (not required and all(len(a) == 1 for a in axes.values()))
    counts['with_fixed_difference'] = int(bool(required))
    counts['nonuniform_without_fixed_difference'] = int(not common and not required)
    return counts, steps


def survey():
    results = {p: Counter() for p in (0, 1)}
    neighbours = {s: {t for t in BOARD if displacement(s, t) in HEADINGS} for s in BOARD}
    for size in range(1, len(BOARD) + 1):
        for sites in combinations(BOARD, size):
            occupied = set(sites)
            graph = {s: neighbours[s] & occupied for s in sites}
            if len(connected_component(sites[0], graph)) != size:
                continue
            for parity, counts in results.items():
                counts['connected'] += 1
                early = tuple(s for s in sites if sum(s) % 2 == parity)
                late = tuple(t for t in sites if sum(t) % 2 != parity)
                if len(early) != len(late):
                    continue
                counts['balanced'] += 1
                movements = list_movements(early, late)
                if movements:
                    checked, _ = compare(early, late, movements)
                    counts.update(checked)
    assert results[0] == results[1]
    for c in results.values():
        assert c['contacts'] == c['compulsory'] + c['variable'] + c['impossible']
        assert c['impossible'] == (c['impossible_always_different'] +
                                   c['impossible_always_equal'] + c['impossible_optional'])
        assert c['legal'] == (c['uniform'] + c['with_fixed_difference'] +
                              c['nonuniform_without_fixed_difference'])
    return {'even_earlier': results[0], 'odd_earlier': results[1]}


def arrival_examples():
    square = tuple(product(range(2), repeat=2))
    rectangle = tuple(product(range(3), range(2)))
    extension = square + ((2, 0), (3, 0))
    examples = {}
    for name, sites, u, v in (
            ('diagonal_square', square, (1, 0), (0, 1)),
            ('filled_three_by_two', rectangle, (1, 0), (2, 1)),
            ('square_with_extension', extension, (1, 0), (3, 0))):
        early = tuple(s for s in sites if sum(s) % 2 == 0)
        late = tuple(t for t in sites if sum(t) % 2 == 1)
        counts, steps = compare(early, late, list_movements(early, late))
        pairs = sorted(HEADINGS[m[u]] + HEADINGS[m[v]] for m in steps)
        shared = sorted({a for a, b in pairs} & {b for a, b in pairs})
        if name == 'diagonal_square':
            assert pairs == ['EW', 'NS'] and counts['variable'] == 4
            assert not counts['uniform'] and not counts['with_fixed_difference']
        elif name == 'filled_three_by_two':
            assert shared == ['E'] and pairs == ['ES', 'NS', 'WE']
            assert not any(a == b for a, b in pairs)
        else:
            assert pairs == ['EE', 'NE'] and counts['impossible_optional'] == 1
        examples[name] = dict(later_sites_in_order=(u, v), headings_per_movement=pairs,
                              common_in_separate_lists=shared,
                              fixed_difference_contacts=counts['impossible_always_different'])
    return examples


def middle_contacts():
    """Two paths from axes.md, with the same impossible middle contact."""
    early = ((0, 0), (2, 0))
    examples = {}
    for name, end, expected in [('straight', (3, 0), 'EE'), ('bent', (2, 1), 'SE')]:
        late = ((1, 0), end)
        counts, steps = compare(early, late, list_movements(early, late))
        assert counts['unique'] and counts['impossible'] == 1
        assert counts['uniform'] == (name == 'straight')
        assert counts['with_fixed_difference'] == (name == 'bent')
        move, = steps
        pair = HEADINGS[move[early[1]]] + HEADINGS[move[late[0]]]
        assert pair == expected
        examples[name] = dict(last_site=end, departure_then_arrival=pair)
    return examples


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    print(json.dumps({'board_4_by_4': survey(),
                      'middle_contact_even_earlier': middle_contacts(),
                      'simultaneous_even_earlier': arrival_examples()}, indent=2, sort_keys=True))

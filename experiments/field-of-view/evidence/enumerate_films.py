"""Check the complete small-camera claims in agenda/field-of-view/theory.md.

Run with python3 -ISB enumerate_films.py. Only this examiner sees both pictures
and the proposed thresholds. Every ordered pair of binary pictures is supplied,
including blank ones. Take all paths touching the camera in either exposure,
with arbitrary overlaps and unmeasured exterior. A single contrary ordered
pair or an incorrectly predicted named witness stops the check.

A family assigns each earlier bright site either no request or one eligible
velocity. Ignore the empty family. Multiple sites can select the same velocity.
'joint' includes singles. 'multiple' requires at least two sites. All assignment
counts are restricted to compatible picture pairs at that k. Each ordered pair
contributes once to the corresponding film count if any such assignment fails.
Named examples are separate from the census. Within each example, proper
subsets are counted once per parent family. The all-diagonal selections overlap
the unrestricted ring selections. Counts across these tests must not be added.
"""

from collections import Counter
from itertools import combinations, product
import json
from math import prod


STEPS = tuple(product((-1, 0, 1), repeat=2))  # row, column
BIT = {v: 1 << i for i, v in enumerate(STEPS)}
NW, N, NE, W, REST, E, SW, S, SE = STEPS
BITS = tuple(BIT.values())
COUNT = 1 << len(STEPS)
BUDGETS = range(1, 10)
SUPERSETS = tuple(tuple(g | b for b in BITS if not g & b) for g in range(COUNT))


def union(items):
    result = 0
    for item in items:
        result |= item
    return result


class Camera:
    def __init__(self, rows, cols):
        self.sites = tuple(product(range(rows), range(cols)))
        self.old = {s: 1 << i for i, s in enumerate(self.sites)}
        self.new = {s: b << len(self.sites) for s, b in self.old.items()}
        # Every potentially visible path begins inside this one-cell halo.
        self.rays = {}
        for dr, dc in STEPS:
            footprints = []
            for r, c in product(range(-1, rows + 1), range(-1, cols + 1)):
                visible = self.old.get((r, c), 0) | self.new.get((r+dr, c+dc), 0)
                if visible:
                    footprints.append(visible)
            self.rays[BIT[dr, dc]] = footprints

    def reconstruct(self, picture):
        # Use every path whose visible endpoints are bright. For a palette g
        # of allowed velocities their maximal union is the largest attainable
        # subpicture. It contains any jointly requested eligible paths in g.
        projected = {b: union(p for p in rays if p & picture == p)
                     for b, rays in self.rays.items()}
        images = [0] * COUNT
        for g in range(1, COUNT):
            b = g & -g
            images[g] = images[g ^ b] | projected[b]

        # Least budget for the whole photo pair with g reserved. Success at
        # exactly g is cheapest. Otherwise try each one-velocity extension.
        cost = [10] * COUNT  # 10 denotes impossible even with all nine
        for g in reversed(range(COUNT)):
            if images[g] == picture:
                cost[g] = g.bit_count()
            elif SUPERSETS[g]:
                cost[g] = min(cost[t] for t in SUPERSETS[g])
        choices = {s: tuple(b for b in BITS if projected[b] & pixel)
                   for s, pixel in self.old.items() if pixel & picture}
        return choices, cost

    def expose(self, earlier, later):
        picture = union(self.old[s] for s in earlier) | union(self.new[s] for s in later)
        return self.reconstruct(picture)


def assignments(choices):
    """Count assignments by the exact union of requested velocities."""
    counts = {0: 1}
    for opts in choices.values():
        enlarged = counts.copy()  # no request at this site
        for g, n in counts.items():
            for b in opts:
                enlarged[g | b] = enlarged.get(g | b, 0) + n
        counts = enlarged
    del counts[0]
    singles = Counter(b for opts in choices.values() for b in opts)
    return counts, singles


# A second count works directly from coordinates, without tracing the rays.
# Each bit in a set of palettes represents one of the 512 velocity sets. Their
# order makes the first available bit a witness of minimum cardinality.
ORDER = sorted(range(COUNT), key=int.bit_count)
INCLUDES = [sum(1 << i for i, p in enumerate(ORDER) if p & g == g)
            for g in range(COUNT)]
MEETS = [sum(1 << i for i, p in enumerate(ORDER) if p & g)
         for g in range(COUNT)]
WITH_BIT = {b: [g for g in ORDER if g & b] for b in BITS}


def cross_check(camera, picture, choices, cost, counts):
    """Check every reserved budget and its exact assignment multiplicity."""
    old = {p for p, t in camera.old.items() if t & picture}
    new = {p for p, t in camera.new.items() if t & picture}
    available = INCLUDES[0]
    allowed = {}
    for sites, targets, sign in ((old, new, 1), (new, old, -1)):
        for r, c in sites:
            options = 0
            for dr, dc in STEPS:
                q = r + sign*dr, c + sign*dc
                if q not in camera.old or q in targets:
                    options |= BIT[dr, dc]
            available &= MEETS[options]
            if sign == 1:
                allowed[r, c] = options
    assert allowed == {x: sum(opts) for x, opts in choices.items()}
    for g, price in enumerate(cost):
        witnesses = available & INCLUDES[g]
        first_bit = (witnesses & -witnesses).bit_length() - 1
        assert price == (ORDER[first_bit].bit_count() if witnesses else 10)

    # Count all ways to assign velocities drawn from g, including skips.
    # Subtract the ways missing each velocity to obtain exact unions.
    exact = [prod(1 + (mask & g).bit_count() for mask in allowed.values())
             for g in range(COUNT)]
    for b, masks in WITH_BIT.items():
        for g in masks:
            exact[g] -= exact[g ^ b]
    assert exact[0] == 1
    assert counts == {g: n for g, n in enumerate(exact) if g and n}


def census(h, w):
    camera = Camera(h, w)
    total = 1 << (2 * h * w)
    rows = {k: Counter(failed_single=0, failed_multiple=0) for k in BUDGETS}
    for picture in range(total):
        choices, cost = camera.reconstruct(picture)
        counts, singles = assignments(choices)
        cross_check(camera, picture, choices, cost, counts)
        first = max(1, cost[0])
        if first > 9:
            continue
        one, several = set(), set()
        for g, n in counts.items():
            # Repetition of one velocity at several sites is still multiple.
            a = singles[g]
            for k in range(max(first, g.bit_count()), 10):
                row = rows[k]
                row['single'] += a
                row['multiple'] += n - a
                if cost[g] > k:
                    row['failed_single'] += a
                    row['failed_multiple'] += n - a
                    if a:
                        one.add(k)
                    if n > a:
                        several.add(k)
        for k in range(first, 10):
            row = rows[k]
            row['possible'] += 1
            row['films_failing_single'] += k in one
            row['films_failing_multiple'] += k in several
            row['films_failing_joint'] += k in one or k in several

    for k, row in rows.items():
        row['k'] = k
        row['impossible'] = total - row['possible']
        for prefix in ('', 'failed_'):
            row[prefix+'joint'] = row[prefix+'single'] + row[prefix+'multiple']
        all_inputs = h == 1 or (h == 2 and k >= 2)
        single_fails = (k == 1 and w >= 2) or (k == 2 and h == 2 and w >= 3)
        threshold = min(w, 4) if h == 1 else min(2*w, 7)
        assert (row['possible'] == total) == all_inputs, (h, w, row)
        assert bool(row['films_failing_single']) == single_fails, (h, w, row)
        assert bool(row['films_failing_joint']) == (k < threshold), (h, w, row)
        assert bool(row['failed_joint']) == (k < threshold), (h, w, row)
    return dict(shape=[h, w], ordered_pairs=total, by_k=list(rows.values()))


def family_mask(requests):
    return union(BIT[v] for _, v in requests)


def check_families(label, film, k, families, minimal=False):
    """Verify failing examples and count all nonempty proper subsets per family."""
    choices, cost = film
    assert cost[0] <= k, label
    checked = Counter()
    passed = Counter()
    failures = 0
    for requests in families:
        g = family_mask(requests)
        assert 0 < len(requests) == len({x for x, _ in requests}), label
        assert all(BIT[v] in choices[x] for x, v in requests), label
        assert g.bit_count() <= k < cost[g], (label, k, requests, cost[g])
        failures += 1
        for n in range(1, len(requests)):
            for subset in combinations(requests, n):
                works = cost[family_mask(subset)] <= k
                checked[n] += 1
                passed[n] += works
                if minimal:
                    assert works, (label, k, requests, subset)
    assert failures > 0
    return dict(case=label, k=k, base_cost=cost[0],
                failed_assignments=failures,
                proper_tested_by_size=checked, proper_passed_by_size=passed)


def sharp_cases():
    records = []
    for height, later, requests in (
        (4, [(3, 0), (3, 1)], [((3, 0), REST), ((2, 1), S)]),
        (3, [(i, 1) for i in range(3)], [((0, 1), S), ((1, 1), REST), ((2, 1), N)]),
    ):
        field = Camera(height, 2)
        film = field.expose(field.sites, later)
        choices, cost = film
        label = 'pair_with_spare' if height == 4 else 'triple_after_all_three_pairs'
        record = check_families(label, film, 3, [requests], minimal=True)
        record['requested_velocities'] = family_mask(requests).bit_count()
        assert record['requested_velocities'] == len(requests)
        # Distinguish all eligible choices on this film from the selected family.
        singles = [(x, b) for x, opts in choices.items() for b in opts]
        pairs = [a | b for (x, a), (y, b) in combinations(singles, 2) if x != y]
        record['film_singles'] = len(singles)
        record['film_failed_singles'] = sum(cost[b] > 3 for _, b in singles)
        record['film_pairs'] = len(pairs)
        record['film_failed_pairs'] = sum(cost[g] > 3 for g in pairs)
        assert record['film_failed_singles'] == 0
        assert (record['film_failed_pairs'] == 0) == (height == 3)
        records.append(record)
    return records


def strip_cases():
    records = []
    for h, w in ((1, 2), (1, 4), (2, 2), (2, 3), (3, 3)):
        field = Camera(h, w)
        later = [p for p in field.sites if p[1] > 0]
        film = field.expose(field.sites, later)
        records.append(check_families(f'k1_{h}x{w}', film, 1, [[(p, REST)] for p in later]))

    for width in (3, 4, 6):
        field = Camera(1, width)
        end = ((0, width-1), E)
        film = field.expose(field.sites, [])
        records.append(check_families(f'dark_1x{width}', film, 2,
                                      [[((0, 0), W), end]], minimal=True))
        if width >= 4:
            film = field.expose(field.sites, [(0, 0)])
            records.append(check_families(f'left_1x{width}', film, 3,
                                          [[((0, 0), REST), ((0, 1), W), end]], minimal=True))

    field = Camera(2, 2)
    for k, later, group in (
        (2, (0, 1), [((0, 1), REST), ((1, 1), E)]),
        (3, (1, 1), [((1, 1), REST), ((1, 0), S), ((0, 1), E)]),
    ):
        film = field.expose(field.sites, [later])
        records.append(check_families('2x2', film, k, [group], minimal=True))

    field = Camera(3, 2)
    film = field.expose(field.sites, [(1, 1)])
    pool = [((1, 1), REST), ((0, 0), N), ((2, 0), S), ((0, 1), NE), ((2, 1), SE)]
    records.append(check_families('3x2', film, 2, [pool[:1]]))
    for k in (3, 4, 5):
        records.append(check_families('3x2', film, k, combinations(pool, k)))

    for height in (4, 5, 7):
        field = Camera(height, 2)
        film = field.expose(field.sites, [p for p in field.sites if p[0] >= 3])
        pool = [((0, 0), N), ((2, 0), S), ((3, 0), REST),
                ((0, 1), E), ((1, 1), NE), ((2, 1), SE)]
        for k in range(2, 7):
            records.append(check_families(f'{height}x2', film, k, combinations(pool, k)))
    return records


def ring_cases():
    records = []
    for h, w, r, c in ((3, 3, 1, 1), (4, 5, 1, 2), (5, 5, 2, 2)):
        field = Camera(h, w)
        pool = [((r+i, c+j), (i, j)) for i, j in STEPS if (i, j) != REST]
        dark = {site for site, _ in pool}
        film = field.expose(field.sites, [p for p in field.sites if p not in dark])
        diagonal = union(BIT[v] for v in (NW, NE, SW, SE))
        label = f'ring_{h}x{w}'
        for k in range(3, 9):
            records.append(check_families(label, film, k, combinations(pool, k)))
            if k >= 4:
                selected = (q for q in combinations(pool, k)
                            if family_mask(q) & diagonal == diagonal)
                records.append(check_families(label+'_all_diagonals', film, k, selected,
                                              minimal=True))
    return records


def large_single_cases():
    records = []
    for k, w, later in ((3, 3, [(0, 1)]), (4, 4, [(1, 0), (1, 3)])):
        field = Camera(3, w)
        film = field.expose(field.sites, later)
        records.append(check_families(f'stay_3x{w}', film, k, [[(p, REST)] for p in later]))
    for k in range(5, 9):
        field = Camera(3, 3*k + 3)
        earlier = [(1, 1 + 3*i) for i in range(k)] + [(1, 3*k), (1, 3*k+1)]
        cases = 0
        for steps in combinations([v for v in STEPS if v != REST], k):
            if E not in steps:
                continue
            later = [(1+dr, 1+3*i+dc) for i, (dr, dc) in enumerate(steps)]
            later += [(1, 3*k+1), (1, 3*k+2)]
            film = field.expose(earlier, later)
            check_families('long_strip', film, k, [[((1, 3*k+1), REST)]])
            cases += 1
        records.append(dict(case='long_strip', k=k, width=3*k+3, failed_assignments=cases))
    return records


def main():
    fields = [(1, w) for w in range(1, 7)] + [(2, 2), (2, 3)]
    result = dict(sharp_cases=sharp_cases(), strips=strip_cases(), rings=ring_cases(),
                  large_singles=large_single_cases(), census=[census(*shape) for shape in fields])
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

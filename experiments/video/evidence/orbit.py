"""Test the per-case orbit rule and proposed collisions of merged answers.

Before testing: the two hand predictions are in agenda/video/two-dark-sites.md
at 50548d6. Treat the camera, wrap, two distinct allowed displacements per
case, arbitrary subsets of their paths, positive overlap and three complete
images as supplied. The observer has no assignment labels. At time 3 compare
reports against the prefix's T, F and eligible marked paths within each case.
Only after filtering combine time-4 destinations of a potential mark at
q=(1,0) in M. This calculation returns enabled locations only. The delivery test in
neighbor.py treats a zero payload as an actual mark on a separate enable wire.

Refutations: any discrepancy with direct histories on a relative cycle, or
with maximal-coverage recomputation on the named films. A difference on a
single contact, or no difference on the proposed double losses, would defeat
the corresponding hand witness. Also try using each single test independently,
and dropping earlier coverage while keeping the orbit test. These are tests
of mathematical sufficiency, not evidence about an implemented route.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import prod
import json

FULL = 0xffff
Q = 1
V = tuple((x, y) for y in (-1, 0, 1) for x in (-1, 0, 1))
PAIRS = tuple(combinations(range(9), 2))
SITES = tuple(1 << i for i in range(16))


def bits(m):
    while m:
        yield m & -m
        m &= m - 1


def orbit_check(d, n):
    """One coset, in v's frame at time 3. Index i means base + i*(w-v).
    k views back an assignment (a,b) lights a OR rotate(b,-k).
    Every possible history on this coset is one of the 4**d assignments.
    Different cosets cannot share an earlier sample or a path.
    """
    size = 1 << d
    whole = size - 1
    histories = defaultdict(list)
    for a, b in product(range(size), repeat=2):
        prefix = tuple(a | (((b | (b << d)) >> (k % d)) & whole) for k in range(1, n + 1))
        histories[prefix].append((a, b))
    counts = Counter()
    for group in histories.values():
        T, F = 0, whole
        a0 = b0 = 0
        for a, b in group:
            T |= a | b
            F &= a | b
            a0 |= a
            b0 |= b
        if n >= d:
            assert F == T
        counts['optional_sites'] += (T ^ F).bit_count()
        for D, P in product(range(size), repeat=2):
            # No histories give None. An actual empty assignment gives (0,0).
            actual = None
            for a, b in group:
                if (a | b) & D or P & ~(a | b):
                    continue
                old_a, old_b = actual or (0, 0)
                actual = (old_a | a, old_b | b)
            singles = not (F & D or P & (D | ~T))
            possible = singles and (D & T).bit_count() <= 1
            prediction = (a0 & ~D, b0 & ~D) if possible else None
            assert actual == prediction, (d, n, group, D, P)
            counts['single_tests_wrong'] += singles and actual is None
    return dict(order=d, complete_views=n, assignments=size**2, legal_prefixes=len(histories),
                all_dark_lit_reports=len(histories) * size**2, **counts)


def move(i, v, t):
    x, y = V[v]
    return (i % 4 + t*x) % 4 + 4*((i // 4 + t*y) % 4)


def shift(mask, v, t):
    return sum(1 << move(b.bit_length()-1, v, t) for b in bits(mask))


def prepare(H, movie, gaps=(0, 0, 0)):
    # Project suppliers to their time-3 sites. A gap overrides its image bit.
    origins = {v: 0 for v in H}
    T = F = 0
    needs = {(t, b): 0 for t, image in enumerate(movie) for b in bits(image & ~gaps[t])}
    for v, i in product(H, range(16)):
        past = [(t, 1 << move(i, v, t-1)) for t in range(3)]
        if all((movie[t] | gaps[t]) & b for t, b in past):
            origins[v] |= 1 << i
            z = 1 << move(i, v, 2)
            T |= z
            for e in past:
                if e in needs:
                    needs[e] |= z
    for C in needs.values():
        if not C:
            return None
        if C.bit_count() == 1:
            F |= C
    cycles = set()
    for i in range(16):
        j = i
        cycle = 0
        while not (cycle >> j) & 1:
            cycle |= 1 << j
            j = move(move(j, H[1], 1), H[0], -1)
        cycles.add(cycle)
    mark = tuple(v for v in H if origins[v] & (1 << Q))
    return T, F, mark, sorted(cycles), sorted(set(needs.values()))


def answer(H, state, D, P, method):
    if state is None:
        return None
    T, F, mark, cycles, needs = state
    if P & (D | ~T) or D & F:
        return None
    if method == 'cycles' and any((D & T & c).bit_count() > 1 for c in cycles):
        return None
    if method == 'needs' and any(C & ~D == 0 for C in needs):
        return None
    return tuple(v for v in mark if not (D >> move(Q, v, 2)) & 1)


def coverage(movie, D, P, gaps=(0, 0, 0), cases=PAIRS):
    """Recompute maximal masks anchored at M from scratch, with the reports."""
    lit = tuple(frame & ~g for frame, g in zip(movie, gaps)) + (P,)
    allowed = tuple(frame | g for frame, g in zip(movie, gaps)) + (FULL ^ D,)
    paths = []
    views = []
    for v in range(9):
        m = FULL
        for t, mask in enumerate(allowed):
            m &= shift(mask, v, 1-t)
        paths.append(m)
        views.append(tuple(shift(m, v, t-1) for t in range(4)))
    return {H: tuple(v for v in H if paths[v] & (1 << Q)) for H in cases
            if all((views[H[0]][t] | views[H[1]][t]) & L == L for t, L in enumerate(lit))}


def by_coset(H, film, gaps=(0, 0, 0)):
    """Direct complete histories without a 2**32 search.

    A coset at t=3 has positions c+(t-3)v at time t, the same for w.
    Enumerate both masks on each such part. Independent choices of matching
    masks across the parts give exactly the complete assignments of H.
    """
    v, w = H
    dx, dy = (V[w][i]-V[v][i] for i in (0, 1))
    remaining = FULL
    factors = []
    while remaining:
        start = (remaining & -remaining).bit_length()-1
        row = [4*((start//4 + j*dy) % 4) + (start + j*dx) % 4 for j in range(4)]
        c = sum(1 << i for i in set(row))
        remaining &= ~c
        fields = [shift(c, v, t-3) & ~gaps[t] for t in range(3)]
        masks = [0]
        for bit in bits(c):
            masks += [m | bit for m in masks]
        groups = []
        views = {u: {m: tuple(shift(m, u, t-3) for t in range(3)) for m in masks}
                 for u in H}
        for a, b in product(masks, repeat=2):
            if all((views[v][a][t] | views[w][b][t]) & f == film[t] & f
                   for t, f in enumerate(fields)):
                marks = tuple(u for u, m in ((v, a), (w, b)) if views[u][m][1] & (1 << Q))
                groups.append((a | b, marks))
        if not groups:
            return None
        factors.append((c, groups))
    return factors


def assignment_reader(factors):
    @lru_cache(None)
    def local(i, D, P):
        marks = None
        for landing, paths in factors[i][1]:
            if not (landing & D or P & ~landing):
                if marks is None:
                    marks = set()
                marks.update(paths)
        return marks

    def read(D, P):
        possible = set()
        for i, (c, _) in enumerate(factors):
            paths = local(i, D & c, P & c)
            if paths is None:
                return None
            possible.update(paths)
        return tuple(sorted(possible))
    return read


def predictions(states, D, P, method):
    results = {}
    for H, state in states.items():
        r = answer(H, state, D, P, method)
        if r is not None:
            results[H] = r
    return results


def merge(results):
    if not results:
        return None
    return sum(1 << move(Q, v, 3) for v in set().union(*results.values()))


def show(mask):
    return 'conflict' if mask is None else f'{mask:04x}'


def describe(results, focus):
    return dict(destinations=show(merge(results)), cases=len(results),
                mark_velocities=sorted(set().union(*results.values())),
                partners=sorted(w for H, mark in results.items() if focus in mark
                                for w in H if w != focus))


def contacts():
    yield 'blank', 0, 0
    for z in SITES:
        yield 'dark', z, 0
        yield 'lit', 0, z
        yield 'contradiction', z, z
    for a, b in combinations(SITES, 2):
        yield 'DD', a | b, 0
        yield 'LL', 0, a | b
        yield 'DL', a, b
        yield 'DL', b, a


def check_pair(pair, target, focus, expected):
    films = [tuple(int(i, 16) for i in film.split()) for film in pair]
    states = [{H: prepare(H, film) for H in PAIRS} for film in films]
    readers = []
    counts_by_case = []
    for film in films:
        factors = {H: f for H in PAIRS if (f := by_coset(H, film)) is not None}
        readers.append({H: assignment_reader(f) for H, f in factors.items()})
        counts_by_case.append(Counter(prod(len(a) for _, a in f) for f in factors.values()))
    counts = defaultdict(Counter)
    differences = {}
    examples = {}
    for kind, D, P in contacts():
        tally = counts[kind]
        tally['tested'] += 1
        actual = []
        for j in range(2):
            gold = coverage(films[j], D, P)
            actual_assignments = {H: r for H, read in readers[j].items()
                                  if (r := read(D, P)) is not None}
            assert gold == actual_assignments, (pair, j, D, P)
            for method in ('cycles', 'needs'):
                assert gold == predictions(states[j], D, P, method), (pair, j, D, P, method)
            shortcut = predictions(states[j], D, P, 'singles')
            tally[f'single_tests_wrong_{j}'] += merge(gold) != merge(shortcut)
            assert gold or kind != 'blank'
            if kind == 'contradiction':
                assert not gold
            actual.append(gold)
        x, y = map(merge, actual)
        if x != y:
            assert kind in ('DD', 'LL', 'DL')
            tally['different_conflicts' if None in (x, y) else 'different_destinations'] += 1
            if kind == 'DD':
                differences[show(D)] = [show(x), show(y)]
        if kind in ('blank', 'dark', 'lit'):
            tally[show(x)] += 1
        if not P and D in (0, target, *bits(target)):
            examples[show(D)] = [describe(r, focus) for r in actual]
    assert differences[show(target)] == expected
    return dict(films=pair, counts=counts, different_dark_pairs=differences, examples=examples,
                partners_of_mark_velocity=focus,
                viable_cases_by_assignment_count_before_contacts=counts_by_case)


def same_gaps():
    """Stronger incomplete-coverage control after finding the simple gap example.
    Keep H, the sampling mask, T, F and eligible q paths fixed. Change only X.
    Bits in the gaps are unexamined. Compare all reports up to two contacts.
    """
    H = (4, 5)
    gaps = (0, 0x0040, 0x0030)
    films = [(X, 0xffbf, 0xffcf) for X in (0xffdf, 0xffbf)]
    a, b = states = [prepare(H, film, gaps) for film in films]
    assert a[:4] == b[:4]
    readers = [assignment_reader(by_coset(H, film, gaps)) for film in films]
    differences = {}
    for kind, D, P in contacts():
        outputs = []
        for film, state, read in zip(films, states, readers):
            truth = coverage(film, D, P, gaps, (H,))
            assert read(D, P) == truth.get(H) == answer(H, state, D, P, 'needs')
            outputs.append(show(merge(truth)))
        if outputs[0] != outputs[1]:
            assert kind == 'DD'
            differences[show(D)] = outputs
    assert differences == {'0030': ['0003', 'conflict'], '0060': ['conflict', '0003']}
    return dict(H=H, gaps=list(map(show, gaps)), films=[list(map(show, f)) for f in films],
                T=show(a[0]), F=show(a[1]), eligible=a[2], different_dark_pairs=differences)


def scope_controls():
    # With only k=1,2 complete, the dark hole at k=1 already removes
    # one of the two crossings. The reciprocal one would need k=3.
    H = (4, 5)
    film = (0, FULL, 0xff7f)
    gaps = (FULL, 0, 0)
    D = 0x0090
    state = prepare(H, film, gaps)
    assert answer(H, state, D, 0, 'cycles') is None
    truth = coverage(film, D, 0, gaps, (H,))
    assert truth == {H: (4, 5)}
    assert assignment_reader(by_coset(H, film, gaps))(D, 0) == truth[H]
    two = dict(H=H, observed_M_Y=list(map(show, film[1:])), dark=show(D),
               T=show(state[0]), F=show(state[1]), cycle_prediction='conflict',
               actual=show(merge(truth)))

    # An extra velocity may supply the old light which excludes two losses.
    # Construct the masks explicitly at time 3, taking every non-dark site.
    assert not coverage((FULL,)*3, D, 0, cases=(H,))
    triple = (4, 5, 7)
    for t in range(3):
        covered = 0
        for v in triple:
            covered |= shift(FULL ^ D, v, t-3)
        assert covered == FULL
    three = dict(H=triple, full_X_M_Y=True, dark=show(D),
                 time_3_mask_per_velocity=show(FULL ^ D), viable=True)
    return dict(two_complete_views=two, three_velocities=three)


def missing_coverage():
    movie = (FULL,) * 3
    H = (4, 5)
    D = 0x0090
    gaps = (0x0010, 0, 0x0080)
    complete = prepare(H, movie)
    partial = prepare(H, movie, gaps)
    assert complete[:4] == partial[:4]
    assert set(complete[4]) - set(partial[4]) == {D}
    assert answer(H, partial, D, 0, 'cycles') is None
    expected = {H: (4, 5)}
    assert coverage(movie, D, 0, gaps, (H,)) == expected
    assert answer(H, partial, D, 0, 'needs') == expected[H]
    for g in [(0, 0, 0), (gaps[0], 0, 0), (0, 0, gaps[2])]:
        assert not coverage(movie, D, 0, g, (H,))
    return dict(H=H, dark=show(D), omit_from_full=list(map(show, gaps)),
                T=show(partial[0]), F=show(partial[1]), eligible=partial[2],
                complete='conflict', either_one_gap='conflict',
                both_gaps=show(merge(expected)), cycle_prediction='conflict')


if __name__ == '__main__':
    report = dict(
        convention='16-bit hex, bit 4*y+x. Velocity 3*(dy+1)+(dx+1). Mark at (1,0) in M.',
        cycles=[orbit_check(d, n) for d, n in [(2, 3), (4, 3), (4, 4), (3, 2), (5, 4)]],
        missing_coverage=missing_coverage(), same_gaps=same_gaps(), controls=scope_controls(),
        destination=check_pair(['ffff ffff ffff', 'fff7 ffff ffff'], 0x1040, 8, ['7077', '6037']),
        conflict=check_pair(['e0e3 f0f3 f0f3', 'f0e3 f0f3 e0f3'], 0x2020, 4, ['0002', 'conflict']))
    print(json.dumps(report, indent=2, sort_keys=True))

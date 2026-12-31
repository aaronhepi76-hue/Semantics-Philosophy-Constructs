"""Check explicit lower bounds from range.md, dense.md and range-controls.md.

The designer supplies n, two ordered visits, lit targets 0 and 1, collision-free
unit steps, and (except for one comparison) k. These examples and predictions
were known before testing. Build the prescribed histories, then independently
search assignments of sources to destinations for their complete pictures.
An illegal step, missing target, visible difference, changed promised picture,
wrong multiplicity or missing reversal refutes that witness. This checks
constructed examples, not all histories or any use of a record by Ada.

Run python3 -ISB extend.py > extend.json
"""

import json
from collections import Counter


def pictures(moves):
    return {a for a, b in moves}, {b for a, b in moves}


def assignments(n, old, new):
    # Search only the supplied pictures. No assumption about path or cycle counts.
    choices = {i: {(i - 1) % n, (i + 1) % n} & new for i in old}

    def search(sources, destinations):
        if not sources:
            assert not destinations
            yield ()
            return
        i = min(sources, key=lambda x: len(choices[x] & destinations))
        for j in choices[i] & destinations:
            for tail in search(sources - {i}, destinations - {j}):
                yield ((i, j),) + tail

    return {tuple(sorted(m)) for m in search(old, new)}


def agreement(n, moves):
    arrivals = {b: (b - a) % n for a, b in moves}
    assert set(arrivals.values()) <= {1, n - 1}
    verdict = arrivals[0] == arrivals[1]
    crossings = sum({a, b} == {0, 1} for a, b in moves)
    assert verdict == (crossings == 1)
    return verdict


def check(n, k, moves, multiplicity=1):
    old, new = pictures(moves)
    assert len(moves) == len(old) == len(new) == k
    assert old | new <= set(range(n)) and {0, 1} <= new
    possible = assignments(n, old, new)
    assert tuple(sorted(moves)) in possible and len(possible) == multiplicity
    return {agreement(n, m) for m in possible}


def hidden(n, r):
    return {i for i in range(n) if min(i, n - i, abs(i - 1), n - abs(i - 1)) > r}


def differences(x, y):
    a, b = pictures(x)
    c, d = pictures(y)
    return a ^ c, b ^ d


def reversal(n, k, x, y):
    assert check(n, k, x).isdisjoint(check(n, k, y))
    a, b = ({j: i for i, j in m} for m in (x, y))
    assert a[0] != b[0] and a[1] == b[1] == 0


def pair(n, start, stop, old_parity=1):
    # Consecutive edges on an unrolled alternating path [start, stop).
    assert (stop - start) % 2 == 0
    return [(i % n, (i + 1) % n) if i % 2 == old_parity
            else ((i + 1) % n, i % n) for i in range(start, stop, 2)]


def local(n, k):
    x = pair(n, 1 - k, k - 1) + [(0, 1)]
    y = pair(n, 2 - k, k) + [(0, 1)]
    reversal(n, k, x, y)
    da, db = differences(x, y)
    changed = {n + 1 - k, k - 1}
    assert (da, db) == ((set(), changed) if k % 2 else (changed, set()))
    for r in range(k - 2):
        assert changed <= hidden(n, r)
    return x, y


def fixed_last(n, k, r):
    # Extra old ends beyond [-r, r+1]. The target at new 0 has even parity.
    left, right = -r - 1 - r % 2, r + 3 - r % 2
    period = 2 * n if n % 2 else n
    # Skip the first vertex of the odd remaining path. On odd rings the
    # resulting pairs include the edge from column n to column n+1.
    spare = pair(n, right + 2, left + period)
    if not n % 2:
        spare += pair(n, 0, n - 2, old_parity=0)
    spare.remove((0, 1))
    common = [(0, 1)] + spare[:k - r - 3]
    x = pair(n, left, right) + common
    y = pair(n, left + 1, right + 1) + common
    reversal(n, k, x, y)
    da, db = differences(x, y)
    assert not db and da == {left % n, right % n} <= hidden(n, r)
    assert da - hidden(n, r + 1)
    return x, y


def full_cycle(n, k):
    common = [(i, i + 1) for i in range(0, 2 * k - n, 2)]
    x, y = (common + [(i, (i + s) % n) for i in range(1, n, 2)]
            for s in (1, -1))
    assert pictures(x) == pictures(y) and agreement(n, x) != agreement(n, y)
    for m in (x, y):
        assert check(n, k, m, 4 if k == n else 2) == {True, False}
    if k == n:
        assert all(b == (a + 1) % n for a, b in x)
        assert all((b, a) in y for a, b in y)


def possible_sets(n, k):
    q = n // 2
    gap = hidden(n, q - 2)
    assert gap == {q, q + 1}
    visible = pair(n, q + 2, n + q, old_parity=0)
    visible.sort(key=lambda move: move[1] != 1)
    common = visible[:k - q]
    x = common + [(i, (i + 1) % n) for i in range(1, n, 2)]
    y = common + pair(n, q + 2, n + q) + pair(n, q, q + 2, old_parity=0)
    assert check(n, k, x, 2) == {True, False} and len(check(n, k, y)) == 1
    assert differences(x, y) == (gap, gap)
    for r in range(q - 1):
        assert gap <= hidden(n, r)
    # The whole final picture resolves which missing old square was lit
    # on each cycle. Check this reconstruction on both witnesses.
    for m in (x, y):
        old, new = pictures(m)
        for i in gap:
            missing = (sum(j % 2 != i % 2 for j in new)
                       - sum(j % 2 == i % 2 for j in old - gap))
            assert missing == int(i in old)


def unknown_count(n):
    q = n // 2
    gap = hidden(n, q - 1)
    assert gap == {q + 1}
    shift = [(i, (i + 1) % n) for i in range(n)]
    edges = pair(n, q + 2, n + q + 1)
    swaps = edges + [(j, i) for i, j in edges]
    assert check(n, n, shift, 2) == {True}
    assert check(n, n - 1, swaps) == {False}
    assert differences(shift, swaps) == (gap, gap)
    for r in range(q):
        assert gap <= hidden(n, r)


def controls():
    x = [(0, 1), (1, 0), (2, 3), (5, 4), (6, 7)]
    y = [(0, 1), (7, 0), (1, 2), (3, 4), (6, 5)]
    assert check(8, 5, x) == {False} and check(8, 5, y) == {True}
    for m in (x, y):
        assert sorted(i for edge in m for i in edge) == [0, 0, 1, 1, 2, 3, 4, 5, 6, 7]
    a = [(0, 1), (1, 2), (3, 4), (5, 6), (7, 0)]
    b = [(0, 1), (7, 6), (1, 0), (3, 2), (4, 5)]
    c = [(0, 1), (5, 6), (7, 0), (1, 2), (4, 5)]
    assert check(8, 5, a, 2) == {False, True}
    assert check(8, 5, b) == {False} and check(8, 5, c) == {True}
    assert differences(a, b) == (hidden(8, 2), hidden(8, 2))
    assert differences(b, c) == ({3, 5}, set()) and {3, 5} <= hidden(8, 1)
    exchange = [(0, 1), (1, 0)]
    still = [(0, 0), (1, 1)]
    assert pictures(exchange) == pictures(still) and check(7, 2, exchange) == {False}
    assert tuple(still) not in assignments(7, *pictures(still))


def example(moves):
    return dict(old=sorted(pictures(moves)[0]), new=sorted(pictures(moves)[1]),
                moves=sorted(moves), agree=agreement(7, moves))


def main():
    counts = Counter()
    controls()
    for n in range(7, 33):
        q = n // 2
        for k in range(3, (n + 1) // 2 + 1):
            local(n, k)
            counts['local_pairs'] += 1
            counts['local_radii'] += k - 2
        for k in range(2, n if n % 2 else n - 1):
            for r in range(min(k - 2, q - 1 if n % 2 else q - 2)):
                fixed_last(n, k, r)
                counts['fixed_last_pairs_by_radius'] += 1
        if n % 2:
            unknown_count(n)
            counts['unknown_count_pairs'] += 1
            counts['unknown_count_radii'] += q
        else:
            for k in range(q + 1, n + 1):
                full_cycle(n, k)
                counts['ambiguous_complete_pictures'] += 1
                if k <= n - 2:
                    possible_sets(n, k)
                    counts['different_answer_set_pairs'] += 1
                    counts['different_answer_set_radii'] += q - 1
    examples = {name: [example(m) for m in pair_of_films]
                for name, pair_of_films in [('local', local(7, 3)),
                                            ('fixed_last', fixed_last(7, 3, 0))]}
    print(json.dumps(dict(n_inclusive=[7, 32], counts=counts, controls_passed=True,
                          n7_k3_r0=examples), sort_keys=True, separators=(',', ':')))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled.')
    main()

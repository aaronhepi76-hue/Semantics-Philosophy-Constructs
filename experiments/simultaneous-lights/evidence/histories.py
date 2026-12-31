"""Count physical histories first. No assignment or step sign is input to a field."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json


def bits(positions):
    return sum(1 << j for j in positions)


def picture(n, mask):
    return ''.join('#' if mask >> j & 1 else '.' for j in range(n))


def films(n, k):
    """Each legal physical history exactly once, retaining both directions of swaps."""
    for start in combinations(range(n), k):
        a = bits(start)
        for steps in product((-1, 1), repeat=k):
            end = tuple((j + step) % n for j, step in zip(start, steps))
            if len(set(end)) == k:
                yield a, bits(end), dict(zip(end, steps))


def verdicts(n, k):
    """(A,B) -> [number of possible histories, bit set for number of crossings at 01]."""
    by_picture = defaultdict(lambda: [0, 0])
    for a, b, arrival in films(n, k):
        rec = by_picture[a, b]
        rec[0] += 1
        if b & 3 == 3:
            crossing = int(arrival[0] == -1) + int(arrival[1] == 1)
            assert (arrival[0] == arrival[1]) == (crossing == 1)
            rec[1] |= 1 << crossing
    return dict(by_picture)


def relation(counts):
    """Bit 1 means opposition possible, bit 2 agreement possible."""
    return int(bool(counts & 5)) + (counts & 2)


def radius(n, records, complete_second=False):
    """Exact sets per complete film, then equality of those sets within each view."""
    all_sites = (1 << n) - 1
    for r in range(n // 2 + 1):
        window = bits({j % n for j in range(-r, 2 + r)})
        visible = all_sites if complete_second else window
        seen = {}
        for a, b, answer in records:
            key = a & window, b & visible
            if seen.setdefault(key, answer) != answer:
                break
        else:
            return r
    raise AssertionError("Even full pictures disagree about a set of permitted answers")


def ranges(n, k, table):
    half, odd = divmod(n, 2)
    eligible = [(a, b, relation(c)) for (a, b), (num, c) in table.items() if c]
    unique = [(a, b, r) for a, b, r in eligible if table[a, b][0] == 1]
    ambiguous = sum(1 for _, _, r in eligible if r == 3)
    assert bool(ambiguous) == (not odd and k > half)
    assert (ambiguous == len(eligible)) == (not odd and k >= n - 1)
    found = [radius(n, eligible, full) for full in (False, True)]
    compact = [radius(n, unique, full) for full in (False, True)] if unique else None
    if odd:
        bound = min(k - 2, half - 1) if k < n else 0
        expected = [bound, bound]
    elif k <= half:
        expected = [k - 2] * 2
    elif k <= n - 2:
        expected = [half - 1, half - 2]
    else:
        expected = [0, 0]
    assert found == expected, (n, k, found, expected)
    if k <= n - 2 + odd:
        assert compact == [min(k - 2, half - 2 + odd)] * 2, (n, k, compact)
    else:
        assert compact is None
    return dict(lights=k, eligible=len(eligible), ambiguous=ambiguous, unique=len(unique),
                physical=None if ambiguous else found[0], possible_sets=found,
                unique_only=compact), eligible



def seen_h(n, a, b, weights):
    return sum(w for i, w in enumerate(weights) for p in (a, b) if p & (1 << i))


def local_tests(n, k, table, counts, collisions):
    q = n // 2
    distance = [min(abs(j), abs(j - 1), abs(n - j)) for j in range(n)]
    colours = [1 if d % 2 == 0 else -1 for d in distance]
    for (a, b), (_, possible) in table.items():
        if not possible:
            continue
        if n % 2:
            actual = seen_h(n, a, b, colours)
            assert 0 <= actual <= 4 and actual % 2 == 0
            assert possible == 1 << (actual // 2)
            counts['two_colour_films'] += 1
        for cap in range(2, (n + 1) // 2 + 1):
            weights = [s * max(cap - 1 - d, 0) for s, d in zip(colours, distance)]
            total = seen_h(n, a, b, weights)
            guess = int(total > cap) + int(total > 3 * cap - 3)
            if k <= cap:
                assert possible == 1 << guess, (n, k, cap, a, b, total, possible)
                counts['local_tests'] += 1
                counts[f'local_crossings_{guess}'] += 1
            elif possible != 1 << guess:
                counts['over_capacity_conflicts'] += 1
                if possible != 5 and possible.bit_count() == 1:
                    collisions.setdefault('beyond_cap', dict(n=n, k=k, cap=cap, T=total,
                                          guessed=guess, needed=possible.bit_length() - 1,
                                          film=[picture(n, p) for p in (a, b)]))


def examples():
    def mask(digits):
        return bits(int(c) for c in digits)

    result = {}
    table = verdicts(8, 5)
    for a, b in [('01357','01246'), ('01347','01256'), ('01457','01256'),
                 ('01256','01347'), ('01367','01245')]:
        p = mask(a), mask(b)
        num, possible = table[p]
        result[a + '/' + b] = [num, relation(possible)]
    assert list(result.values()) == [[2, 3], [1, 1], [1, 2], [1, 1], [1, 2]]
    # The two last examples lose time information at the pair, even with both endpoints lit.
    assert [int(i in '01256') + int(i in '01347') for i in '01234567'] == [
           int(i in '01367') + int(i in '01245') for i in '01234567']
    # If staying is allowed, 01 -> 01 can be an exchange or two stationary places.
    signs = {dirs for dirs in product((-1, 0, 1), repeat=2)
             if {(i + d) % 7 for i, d in enumerate(dirs)} == {0, 1}}
    assert signs == {(0, 0), (1, -1)}
    return result


def test():
    counts, limits, collisions = Counter(), {}, {}
    for n in range(7, 12):
        all_views, rows = [], []
        for k in range(n + 1):
            table = verdicts(n, k)
            counts['all_legal_pictures'] += len(table)
            counts['all_histories'] += sum(num for num, _ in table.values())
            if k < 2:
                continue
            row, eligible = ranges(n, k, table)
            rows.append(row)
            all_views.extend(eligible)
            counts['eligible_pictures'] += len(eligible)
            counts['eligible_histories'] += sum(num for num, mask in table.values() if mask)
            local_tests(n, k, table, counts, collisions)
        pooled = radius(n, all_views)
        if n % 2:
            assert pooled == n // 2
        limits[n] = dict(per_k=rows, unknown_k_exact_sets=pooled)
    assert collisions
    return dict(counts=counts, limits=limits, cases=examples(), contrary=collisions)


if __name__ == '__main__':
    print(json.dumps(test(), indent=2, sort_keys=True))

"""Integer waits for the contact-6 transition in agenda/return-after-time.

From this directory run python3 -ISB clock.py >clock.json
The transition is supplied. The tests concern the ordinary repetition only.
R and K are boundary indices of the first strict crossings on the intact
and B-missed histories. The response occurs in the round after the index.
All table entries and inputs in the polynomial calculation are doubled.
"""

from collections import Counter
from fractions import Fraction
from itertools import accumulate, product
import json


# AB, AC, AS, BC, BS, CS after the transition, before the first retention.
INTACT = (5, 3, 4, 5, 2, 2)
MISSED = (4, 3, 5, 3, 1, 2)
E = (2, 2, 4, 2, 4, 0)


def add(*polys):
    total = Counter()
    for poly in polys:
        total.update(poly)
    return {e: c for e, c in total.items() if c}


def shift(poly, k=0, m=1):
    return {e+k: m*c for e, c in poly.items() if m*c}


def formula(poly):
    result = ''
    for e, c in sorted(poly.items(), reverse=True):
        term = str(abs(c)) if abs(c) != 1 or e == 0 else ''
        term += 'r^' + str(e) if e > 1 else ('r' if e == 1 else '')
        result += (' + ' if c > 0 else ' - ') + term
    if not result:
        return '0'
    return ('-' if result[1] == '-' else '') + result[3:]


def value(poly, r):
    return sum(c * r**e for e, c in poly.items())


def sign(n):
    return (n > 0) - (n < 0)


# The polynomial is strictly increasing on positive arguments.
F = {25: 1, 24: 1, 23: 1, 22: 1, 0: -1}
LO, HI = Fraction(942, 1000), Fraction(943, 1000)


def root_sign(poly):
    # Interval bound before any reduction modulo F. No ties expected here.
    low = sum(c * (LO if c > 0 else HI)**e for e, c in poly.items())
    high = sum(c * (HI if c > 0 else LO)**e for e, c in poly.items())
    assert low > 0 or high < 0, (formula(poly), low, high)
    return sign(low)


def divide_by_F(poly):
    quotient = {}
    while poly:
        degree = max(poly)
        assert degree >= 25, formula(poly)
        quotient[degree-25] = poly[degree]
        poly = add(poly, shift(F, degree-25, -poly[degree]))
    return quotient


def ordinary(durations, start, test):
    table = [{0: c} for c in start]
    inputs, pulses = [], []
    for j, wait in enumerate(durations, 1):
        table = [shift(p, wait) for p in table]
        ab, ac, sa, bc, sb, _ = table
        x = add(ab, sb, shift(bc, m=-2))
        a = add(ab, sa, shift(ac, m=-2))
        b = int(test(x) > 0)
        g_input = add(bc, sb, shift(ab, m=-2), {0: 2*b + 1})
        g = int(test(g_input) > 0)
        assert test(a) > 0
        pulses.append((b, g))
        inputs.append([formula(p) for p in (x, a, g_input)])
        if j < len(durations):
            gains = (2, 2, 4, 2+2*b, 2+2*g, 0)
            table = [add(p, {0: gain}) for p, gain in zip(table, gains)]
    first = next(j for j, (_, g) in enumerate(pulses, 1) if g)
    assert pulses == [(int(j >= first and (j-first) % 2), int(j >= first))
                      for j in range(1, len(durations)+1)]
    return table, first, inputs


def algebraic(i):
    # i=1 is the all-positive test. i=0 keeps the same root and total.
    a, b = 25-i, 21-i
    waits = ((a, b, i, i+1), (b, a, i+1, i))
    assert 4 * HI**a < 1 and 4 * LO**b > 1 and 3 * HI**b < 1
    assert 4 * HI**(a+b) < 1
    records, tables = [], []
    for order, ds in enumerate(waits):
        table, R, intact = ordinary(ds, INTACT, root_sign)
        _, K, missed = ordinary(ds, MISSED, root_sign)
        assert (R, K) == (1, 1+order)
        records.append(dict(durations=ds, R=R, K=K, intact_inputs=intact,
                            missed_inputs=missed, intact_table=list(map(formula, table))))
        tables.append(table)
    diffs = [add(x, shift(y, m=-1)) for x, y in zip(*tables)]
    quotients = [divide_by_F(p) for p in diffs]
    assert quotients == [{i: e, i+1: -e} if e else {} for e in E]
    return dict(orders=records, table_difference_over_F=list(map(formula, quotients)))


def suffixes(ds):
    return tuple(reversed(tuple(accumulate(reversed(ds)))))


def zero_wait():
    rate = Fraction(1, 2)
    waits = ((3, 0, 0, 0, 0, 1, 1, 0, 0, 0), (3, 1, 0, 0, 0, 0, 0, 0, 1, 0))
    assert sorted(waits[0]) == sorted(waits[1])
    orders, tables = [], []
    for ds in waits:
        test = lambda p: sign(value(p, rate))
        table, R, _ = ordinary(ds, INTACT, test)
        _, K, _ = ordinary(ds, MISSED, test)
        assert R == K == 1
        tail = suffixes(ds)[1:]
        sums = [sum(rate**e for e in seq) for seq in (tail, tail[1::2])]
        assert sums == [Fraction(19, 4), 2]
        tables.append([str(value(p, rate)/2) for p in table])
        orders.append(dict(durations=ds, R=R, K=K, suffix_exponents=tail,
                           total_and_b_sums=list(map(str, sums))))
    assert tables[0] == tables[1]
    return dict(rate='1/2', orders=orders, intact_table=tables[0])


def sweep(m, n, max_length):
    """Exact rational tests. Group distinct orders rather than sampling pairs."""
    assert 0 < m < n
    num = [m**e for e in range(3*max_length+1)]
    den = [n**e for e in range(3*max_length+1)]
    counts, examples = Counter(), {}
    for label in ('total', 'multiset'):
        for key in ('equal_pairs', 'opposite_pairs', 'equal_and_opposite_pairs'):
            counts[label+'_'+key] = 0
    for N in range(1, max_length+1):
        first, same, phases = {}, Counter(), Counter()
        by_value, positive = {}, set()
        for ds in product(range(4), repeat=N):
            counts['lists'] += 1
            # Propagate all six intact entries and just the two missed
            # contrasts at scale 2*n**elapsed, before using any suffixes.
            ab, ac, sa, bc, sb, sc = INTACT
            u, v = -1, -4
            ma, mb, ms = MISSED[0], MISSED[3], MISSED[4]
            R = K = N+1
            elapsed = 0
            for j, d in enumerate(ds, 1):
                elapsed += d
                factor = num[d]
                ab, ac, sa = ab*factor, ac*factor, sa*factor
                bc, sb, sc = bc*factor, sb*factor, sc*factor
                u, v = u*factor, v*factor
                ma, mb, ms = ma*factor, mb*factor, ms*factor
                assert (u, v) == (ma+ms-2*mb, mb+ms-2*ma)
                x, z = ab+sb-2*bc, bc+sb-2*ab
                assert ab+sa > 2*ac
                scale = den[elapsed]
                b, h = x > 0, u > 0
                g_in, k_in = z+(2*b+1)*scale, v+(2*h+1)*scale
                g, k = g_in > 0, k_in > 0
                if g_in == 0:
                    counts['intact_ties'] += 1
                if k_in == 0:
                    counts['missed_ties'] += 1
                if g and R > N:
                    R = j
                if k and K > N:
                    K = j
                assert g == (3*num[elapsed] < scale) and k == (4*num[elapsed] < scale)
                assert b == (j > R and (j-R) % 2 == 1)
                assert h == (j > K and (j-K) % 2 == 1)
                if j < N:
                    ab, ac, sa = ab+2*scale, ac+2*scale, sa+4*scale
                    bc, sb = bc+(2+2*b)*scale, sb+(2+2*g)*scale
                    # Both contrasts are at twice the common denominator.
                    u, v = u+2*(k-2*h)*scale, v+2*(h+k)*scale
                    ma, mb, ms = ma+2*scale, mb+(2+2*h)*scale, ms+(2+2*k)*scale
                    if (m,n,ds,j)==(1,2,(3,0),1):
                        assert (u,v)==(15,12) and 2*scale==16

            T = elapsed
            tail = suffixes(ds)[1:]
            weights = [num[e]*den[T-e] for e in tail]
            total = sum(weights)
            if 0 not in ds:
                assert (T, total) not in positive
                positive.add((T, total))
                counts['positive_lists'] += 1
            silent = sum(weights[:R-1])
            excess = sum(weights[R::2])
            actual = (ab, ac, sa, bc, sb, sc)
            expected = tuple(t*num[T]+e*total+other for t, e, other in
                             zip(INTACT, E, (0, 0, 0, 2*excess, -2*silent, 0)))
            assert actual == expected
            alt = total - silent - 2*excess
            after = tail[R-1:]
            coeff = Counter()
            for j, e in enumerate(after):
                coeff[e] += (-1)**j
            # Descending powers, starting positive. A first difference
            # therefore has coefficient +1 or -1, even with repeated powers.
            terms = tuple((e, c) for e, c in coeff.items() if c)
            assert all(c == (-1)**j for j, (_, c) in enumerate(terms))
            assert sum(c*num[e]*den[T-e] for e, c in terms) == alt
            assert by_value.setdefault((T, alt), terms) == terms
            if K <= N:
                assert R <= K
                cut = 4*num[T]
                assert sum(w <= cut for w in weights[R-1:]) == K-R
                assert sum(c for e, c in terms if num[e]*den[T-e] <= cut) == (K-R) % 2
                counts['both_crossed'] += 1

            for label, key in [('total', T), ('multiset', tuple(sorted(ds)))]:
                group = (label, key, R)
                if K <= N:
                    parity = (K-R) % 2
                    counts[label+'_opposite_pairs'] += phases[group, 1-parity]
                    phases[group, parity] += 1
                table = group, actual
                phase = (K-R) % 2 if K <= N else None
                equal = same[table, phase]
                opposed = same[table, 1-phase] if phase is not None else 0
                counts[label+'_equal_pairs'] += equal + opposed
                counts[label+'_equal_and_opposite_pairs'] += opposed
                if table in first and label not in examples:
                    ds0, K0 = first[table]
                    examples[label] = dict(orders=[ds0, ds], R=R if R <= N else None,
                                           K=[k if k <= N else None for k in (K0, K)],
                                           intact_table=[str(Fraction(v, 2*den[T])) for v in actual])
                first.setdefault(table, (ds, K))
                same[table, phase] += 1
    assert counts['total_equal_and_opposite_pairs'] == 0
    return dict(rate=str(Fraction(m, n)), durations=[0, 1, 2, 3], lengths=[1, max_length],
                counts=counts, first_equal_pairs=examples)


def main():
    assert value(F, Fraction(93, 100)) < value(F, LO) < 0 < value(F, HI) < value(F, Fraction(95, 100))
    result = dict(pair_order='AB AC AS BC BS CS',
                  algebraic=dict(F=formula(F), interval=list(map(str, (LO, HI))),
                                 endpoint_signs=[-1, 1],
                                 units='Doubled table and inputs. Inputs x, a, g in rounds 2 through 5.',
                                 positive=algebraic(1), one_zero=algebraic(0)),
                  rational_example=zero_wait(),
                  sweep_scope='Every length in the range. Unordered pairs of distinct lists with common R. Null means no crossing by N.',
                  sweeps=[sweep(m, n, 8) for m, n in ((1, 2), (1, 3), (2, 3))])
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

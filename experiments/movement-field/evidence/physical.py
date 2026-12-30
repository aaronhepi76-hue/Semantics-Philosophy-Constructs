"""Independent movement-field replay. Run python3 -ISB physical.py."""
import json
from fractions import Fraction
from functools import cache
from itertools import combinations, product


def contact(state, high=(), intermediate=()):
    """Simultaneous ordinary contact. Keep immutable rows and their totals."""
    previous, table, totals = state
    degree = len(table) - 1
    firing = set(high)
    for i in intermediate:
        inputs = previous.difference((i,))
        load = sum(table[i][j] for j in inputs)
        if len(inputs) * totals[i] > degree * load:
            firing.add(i)
    pulses = frozenset(firing)
    if len(pulses) < 2:
        return pulses, table, totals
    increment = Fraction(1, len(pulses) - 1)
    rows = list(table)
    new_totals = list(totals)
    for i in pulses:
        row = list(table[i])
        for j in pulses:
            if i != j:
                row[j] += increment
        rows[i] = tuple(row)
        new_totals[i] += 1
    return pulses, tuple(rows), tuple(new_totals)


def groups(n, flat):
    H, B, C, L, Y = range(n, n + 5)
    D = n + 4
    if flat:
        for _ in range(n - 3):
            yield range(n)
    else:
        for i, j in combinations(range(n), 2):
            if 1 < j - i < n - 1:
                yield i, j
    for i in range(n):
        yield i, H, C
        yield i, B, L
        yield i, H
        yield i, B
        for _ in range(3):
            yield i, L
    for _ in range(D):
        yield H, C
    yield Y, H
    for _ in range(D // 2 - 1):
        yield tuple(i for i in range(n + 5) if i != B)


@cache
def prepared(n, flat):
    zero = (0,) * (n + 5)
    state = frozenset(), (zero,) * (n + 5), zero
    for group in groups(n, flat):
        state = contact(state, group)
    return contact(state)


def schedule(n, film, omit):
    H, B, C, L, Y = range(n, n + 5)
    a, b, c, d = film
    for high in ((a, H), (b, B), (c, C), (d,) if omit else (d, H)):
        yield high, ()
    yield (), ()
    yield (H, C), ()
    for _ in range(n - 1):
        yield (H,), range(n)
    yield (), ()
    yield (B,), ()
    yield (), range(n)
    yield (), (C,)
    yield (L,), (Y,)
    yield (), ()
    yield (L,), ()
    yield (H,), (Y,)


def stages(n, film, flat=False, omit=False):
    """Yield (pulses, square table) at the prepared clear and each contact."""
    state = prepared(n, flat)
    yield state[:2]
    for high, intermediate in schedule(n, film, omit):
        state = contact(state, high, intermediate)
        yield state[:2]


def check_preparation(n, flat):
    H, B, C, L, Y = range(n, n + 5)
    D = n + 4
    m = D // 2 - 1
    w = Fraction(m, D - 1)
    pulses, table, totals = prepared(n, flat)
    assert not pulses
    assert totals == tuple(map(sum, table))
    assert totals == (D + m,) * n + (
        2*n + D + 1 + m, 2*n, n + D + m, 4*n + m, 1 + m)
    helper_pairs = {(H, C): Fraction(n, 2) + D, (B, L): Fraction(n, 2),
                    (H, Y): 1}
    visual_helper = (Fraction(3, 2), Fraction(3, 2), Fraction(1, 2),
                     Fraction(7, 2), 0)
    for i in range(n + 5):
        assert table[i][i] == 0
        for j in range(i + 1, n + 5):
            if j < n:
                x = Fraction(n - 3, n - 1) if flat else int((i-j) % n not in (1, n-1))
            elif i < n:
                x = visual_helper[j - n]
            else:
                x = helper_pairs.get((i, j), 0)
            if B not in (i, j):
                x += w
            assert table[i][j] == table[j][i] == x, (n, flat, i, j)


def cases(n):
    for a, c, u, v in product(range(n), range(n), (-1, 1), (-1, 1)):
        film = (a, (a+u) % n, c, (c+v) % n)
        if len(set(film)) == 4:
            yield film, u, u == v


def check_case(n, film, u, agree, flat, omit):
    H, B, C, L, Y = range(n, n + 5)
    a, b, c, d = film
    if flat:
        visit = [b, c] if n <= 6 else [b]
        write = n <= 6
    else:
        end = n if omit else (u * (d-a)) % n
        visit = [(a + k*u) % n for k in range(1, end)]
        write = omit or agree
    expect = [set(), {a,H}, {b,B}, {c,C}, {d} if omit else {d,H}, set(), {H,C}]
    expect += [{H,j} for j in visit] + [{H}] * (n - 1 - len(visit))
    expect += [set(), {B}, {c} if write else set(), {C} if write else set(),
               {L,Y} if write else {L}, set(), {L}, {H} if write else {H,Y}]
    base = prepared(n, flat)[1][Y]
    for k, (actual, predicted) in enumerate(zip(stages(n, film, flat, omit),
                                                 expect, strict=True)):
        pulses, table = actual
        label = n, film, flat, omit, k
        assert pulses == predicted, (label, pulses, predicted)
        yl = table[Y][L] - base[L]
        yh = table[Y][H] - base[H]
        assert yl == (k >= n + 10 and write), (label, yl)
        assert yh == (k == n + 13 and not write), (label, yh)
    return int(yl), int(yh)


def check(n):
    check_preparation(n, False)
    check_preparation(n, True)
    films = list(cases(n))
    assert len(films) == len({f for f, _, _ in films}) == 4*n*(n-3)
    assert sum(agree for _, _, agree in films) * 2 == len(films)
    summary = [n, len(films)]
    for flat, omit in ((False, False), (True, False), (False, True)):
        gains = [check_case(n, *case, flat, omit) for case in films]
        summary.extend(map(sum, zip(*gains)))
    return summary


if __name__ == "__main__":
    print(json.dumps({
        "columns": ["n", "films", "ordinary_YL", "ordinary_YH", "flat_YL",
                    "flat_YH", "omit_YL", "omit_YH"],
        "rows": [check(n) for n in range(5, 13)]
    }, separators=(",", ":")))

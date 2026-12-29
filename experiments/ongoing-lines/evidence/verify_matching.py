"""Check assignment and forced costs against complete permutations."""

import json
import sys
from itertools import permutations, product
from math import factorial
from pathlib import Path
from random import Random

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import matching


def enumerate_totals(rows):
    """List every complete choice without using potentials, arrows or paths."""
    n = len(rows)
    best = None
    winners = []
    through = [[None] * n for _ in range(n)]
    for choice in permutations(range(n)):
        total = 0
        for i, j in enumerate(choice):
            value = rows[i][j]
            if value is None:
                break
            total += value
        else:
            if best is None or total < best:
                best = total
                winners = []
            if total == best:
                winners.append(choice)
            for i, j in enumerate(choice):
                if through[i][j] is None or total < through[i][j]:
                    through[i][j] = total
    return (best, tuple(map(tuple, through))), winners


def cases():
    # All tables through order three, then all hole patterns of order four.
    # Weights i-j make every complete permutation tie in the latter family.
    for n in range(4):
        for entries in product((None, -1, 0, 1), repeat=n*n):
            yield tuple(entries[i*n:(i+1)*n] for i in range(n))
    for mask in range(1 << 16):
        yield [[i-j if mask & (1 << (4*i+j)) else None for j in range(4)]
               for i in range(4)]

    # Cancellation, a one-unit difference, a tie and a forced very large total.
    big = 1 << 8192
    for offset in (0, 1, 2):
        yield ((big, big + 1), (-big, -big + offset))
    yield ((big, None, 0), (None, big, None), (None, -big, big))
    yield ((-big, None, None), (None, -big, None), (None, None, -big))

    rng = Random(223)
    for n, count in ((5, 128), (6, 64), (7, 32), (8, 8)):
        for _ in range(count):
            yield [[rng.choice((None, None, -5, -1, 0, 1, 2, 9))
                    for _ in range(n)] for _ in range(n)]


def check_order():
    rows = ((2, 2, None, 4), (-1, -1, 0, None),
            (None, 3, 0, 0), (0, None, -2, -2))
    (best, through), winners = enumerate_totals(rows)
    orders = list(permutations(range(len(rows))))
    selected = set()
    for r, c in product(orders, repeat=2):
        moved = [[rows[i][j] for j in c] for i in r]
        expected = best, tuple(tuple(through[i][j] for j in c) for i in r)
        if matching.costs(moved) != expected:
            raise AssertionError(("order", r, c))
        choice = [None] * len(rows)
        for j, i in enumerate(matching._assignment(moved)):
            choice[r[i]] = c[j]
        selected.add(tuple(choice))
    if len(selected) < 2 or not selected.issubset(winners):
        raise AssertionError(("selected permutations", selected, winners))
    return len(orders)**2, len(selected)


def main():
    tables = trials = impossible = tied = tied_choices = 0
    for rows in cases():
        tables += 1
        trials += factorial(len(rows))
        expected, winners = enumerate_totals(rows)
        actual = matching.costs(rows)
        if actual != expected:
            raise AssertionError((rows, expected, actual))
        if not winners:
            impossible += 1
        elif len(winners) > 1:
            tied += 1
            # Supply every optimum as a starting assignment, including those
            # the tie-breaking rule might never produce in this input order.
            for choice in winners:
                owner = [None] * len(rows)
                for i, j in enumerate(choice):
                    owner[j] = i
                if matching._cycle_costs(rows, owner) != expected:
                    raise AssertionError(("tied optimum", rows, choice))
                tied_choices += 1
    orders, selected = check_order()
    print(json.dumps(dict(tables=tables, permutations=trials, impossible=impossible,
                          tied=tied, tied_choices=tied_choices, orders=orders,
                          distinct_choices_by_order=selected), sort_keys=True))


if __name__ == "__main__":
    main()

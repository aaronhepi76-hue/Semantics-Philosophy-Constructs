"""Reconstruct an examiner's preparation from blank, up to a uniform shift.

The examiner can force any group, then clear pulses with one empty contact.
The group counts below exclude that last empty contact. No schedule is expanded.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, lcm


def _shares(amount, scales):
    """Write amount / L as a signed sum of copies of 1/r."""
    # At each drop L_r -> L_(r-1), remove enough 1/r's to land on
    # the coarser grid. L_r/r and L_r/L_(r-1) are coprime.
    for r in range(len(scales) - 1, 1, -1):
        factor = scales[r] // scales[r - 1]
        if factor > 1:
            unit = scales[r] // r
            copies = amount * pow(unit, -1, factor) % factor
            if copies:
                yield r, copies
            amount = (amount - copies * unit) // factor
    if amount:
        yield 1, amount


def _decompose(target, degrees, scales):
    """Use whole pairs for the row totals and rectangles for the remainder."""
    n = len(degrees)
    groups = Counter()
    left = target.copy()

    def pair(i, j, copies):
        groups[i, j] += copies
        left[i, j] -= scales[-1] * copies

    for i in range(1, n):
        pair(0, i, degrees[i])
    half = degrees[0] - sum(degrees) // 2
    pair(0, 1, half)
    pair(0, 2, half)
    pair(1, 2, -half)

    rectangles = 0

    def eliminate(a, b, c, f):
        nonlocal rectangles
        amount = left[min(a, b), max(a, b)]
        if not amount:
            return
        rectangles += 1
        edges = ((a, b, 1), (a, c, -1), (f, b, -1), (f, c, 1))
        for i, j, sign in edges:
            left[min(i, j), max(i, j)] -= sign * amount
        outside = [i for i in range(n) if i not in (a, b, c, f)]
        for r, copies in _shares(amount, scales):
            fill = outside[:r - 1]
            for i, j, sign in edges:
                group = tuple(sorted([i, j] + fill))
                groups[group] += sign * copies

    for i, j in combinations(range(2, n), 2):
        eliminate(i, j, 0, 1)
    for i in range(3, n):
        eliminate(i, 0, 1, 2)
    if any(left.values()):
        raise ArithmeticError("rectangle decomposition left an edge")
    return {g: m for g, m in groups.items() if m}, rectangles


def certify(rows):
    """Check a nonnegative rational Q on the sufficient grid and report counts.

    Rejecting a table here does not in general establish unreachability.
    All returned counts refer to this construction, without any minimality claim.
    """
    n = len(rows)
    if n < 4 or any(len(row) != n for row in rows):
        raise ValueError("expected a square table on at least four sites")
    scales = [1]
    for r in range(1, n - 2):
        scales.append(lcm(scales[-1], r))
    grid = scales[-1]
    degrees = []
    for i, row in enumerate(rows):
        if row[i] or any(q != rows[j][i] for j, q in enumerate(row)):
            raise ValueError("expected symmetry and zero diagonal")
        if any(not isinstance(q, (int, Fraction)) or q < 0 for q in row):
            raise ValueError("expected nonnegative exact strengths")
        if any(grid % q.denominator for q in row):
            raise ValueError("strength outside the sufficient grid")
        total = sum(row)
        if total.denominator != 1:
            raise ValueError("nonintegral row sum")
        degrees.append(int(total))
    if sum(degrees) % 2:
        raise ValueError("nonintegral total over unordered links")
    target = {(i, j): int(rows[i][j] * grid)
              for i, j in combinations(range(n), 2)}
    groups, rectangles = _decompose(target, degrees, scales)

    # A negative copy is replaced by every other group of its size.
    # Thus each negative adds one complete layer to the signed schedule.
    layers = Counter()
    for group, count in groups.items():
        if count < 0:
            layers[len(group)] -= count
    signed, prepared = Counter(), Counter()
    present = defaultdict(Counter)
    for group, count in groups.items():
        k = len(group)
        if len(set(group)) != k or not 2 <= k <= n - 2 or count + layers[k] < 0:
            raise ArithmeticError("invalid pulse group or multiplicity")
        unit = grid // (k - 1)
        for edge in combinations(group, 2):
            signed[edge] += count * unit
            prepared[edge] += (count + layers[k]) * unit
            present[k][edge] += 1

    # Each edge belongs to C(n-2,k-2) groups of size k. Account for
    # the unlisted ones in bulk and check the shift via each site's row gain.
    row_gain = sum(c * comb(n - 1, k - 1) for k, c in layers.items())
    shift = Fraction(row_gain, n - 1)
    for k, copies in layers.items():
        for edge in target:
            missing = comb(n - 2, k - 2) - present[k][edge]
            if missing < 0:
                raise ArithmeticError("too many groups through one edge")
            prepared[edge] += missing * copies * (grid // (k - 1))
    for edge, wanted in target.items():
        if signed[edge] != wanted or prepared[edge] != wanted + shift * grid:
            raise ArithmeticError(f"reconstruction failed on {edge}")
    positive = sum(m for m in groups.values() if m > 0)
    forced = positive + sum(c * (comb(n, k) - 1) for k, c in layers.items())
    return dict(sites=n, grid_denominator=grid, rectangles=rectangles,
                signed_groups=len(groups), positive_copies=positive,
                negative_copies=sum(layers.values()), forced_groups=forced,
                corrections_by_size={str(k): layers[k] for k in sorted(layers)},
                uniform_shift=str(shift))


def _controls():
    # At eight visual places plus twelve helpers, the ideal W contrast
    # Va - Vc - ga + gc is 1/19. A uniform addition cancels in Q's contrast.
    grid = lcm(*range(1, 18))
    for v, g, a, c in product((0, 1), repeat=4):
        marked = v + g + a + c
        for k in range(max(2, marked), marked + 17):
            effect = Fraction((v - g) * (a - c), k - 1)
            if (effect * grid).denominator != 1:
                raise ArithmeticError("a permitted group escaped the contrast grid")
    if (Fraction(1, 19) * grid).denominator == 1:
        raise ArithmeticError("the contrast control did not separate")

    # A sixth of a rectangle on six sites needs both halves and thirds.
    def entry(i, j):
        if i == j:
            return Fraction()
        a = (1, -1, 0, 0, 0, 0)
        b = (0, 0, 1, -1, 0, 0)
        return 1 + Fraction(a[i] * b[j] + a[j] * b[i], 6)

    rows = tuple(tuple(entry(i, j) for j in range(6)) for i in range(6))
    receipt = certify(rows)
    # 1/6 = 1 - 1/2 - 1/3. Two negative groups of each size give
    # 2 * (4/2 + 6/3) per edge. The 15 pair pulses and four positive
    # larger groups are joined by 2 * (19 + 14) replacements.
    if receipt["uniform_shift"] != "8" or receipt["forced_groups"] != 85:
        raise ArithmeticError("six-site preparation differs from hand count")
    return receipt


if __name__ == "__main__":
    print(_controls())

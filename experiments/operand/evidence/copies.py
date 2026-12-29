"""Static check 1. A row is the old word followed by the record, as bits."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
import json


def majority(a, b, c):
    return (a & b) | (a & c) | (b & c)


def closed(rows):
    # A repeated row is itself the majority.
    return all(majority(a, b, c) in rows for a, b, c in combinations(rows, 3))


def subsets(width):
    universe = range(1 << width)
    for size in range(len(universe) + 1):
        for rows in combinations(universe, size):
            yield set(rows)


def extend(halves):
    """Add one old bit to four-column tables, still exhaustively.

    Each slice at a fixed first bit must itself be total and closed. A mixed
    triple lands in the slice contributing two rows. Test every possible third
    row against those pairs, then require compatibility in both directions.
    """
    slices = []
    for rows in halves:
        allowed = {c for c in range(16)
                   if all(majority(a, b, c) in rows for a, b in combinations(rows, 2))}
        slices.append((rows, allowed))
    for a, allow_a in slices:
        for b, allow_b in slices:
            if b <= allow_a and a <= allow_b:
                yield a | {16 + row for row in b}


def wires(rows, n, m):
    # Compare entire columns, including every form at the same old input.
    found = {}
    for j in range(m):
        for i in range(n):
            signs = {((row >> j) ^ (row >> (m + i))) & 1 for row in rows}
            if len(signs) == 1:
                found[j] = (i, signs.pop())
    return found


@cache
def readers(n, collisions, copied):
    # All binary answer tables. Reuse the comparison only when the actual
    # pairs sharing a form and the independently found copies both coincide.
    inputs = range(1 << n)
    missing = [(x, x ^ (1 << i)) for i in range(n) if i not in copied for x in inputs]
    for answer in product((0, 1), repeat=len(inputs)):
        recoverable = all(answer[x] == answer[y] for x, y in collisions)
        omitted_inessential = all(answer[x] == answer[y] for x, y in missing)
        assert recoverable == omitted_inessential, (n, collisions, copied, answer)


def inspect(rows, n, m):
    forms = [set() for _ in range(1 << n)]
    for row in rows:
        forms[row >> m].add(row & ((1 << m) - 1))
    assert all(forms)
    literals = wires(rows, n, m)
    copied = frozenset(i for i, sign in literals.values())
    groups = defaultdict(list)
    mask = sum(1 << i for i in copied)
    for x, available in enumerate(forms):
        groups[x & mask].append(available)
    assert all(set.intersection(*group) for group in groups.values()), rows

    # Seek a single simultaneous filling of the remaining positions
    # that works across all groups, regardless of the values copied.
    spare = ((1 << m) - 1) ^ sum(1 << j for j in literals)
    fillings = [{c & spare for c in available} for available in forms]
    assert set.intersection(*fillings), rows
    collisions = tuple((x, y) for x, y in combinations(range(len(forms)), 2)
                       if forms[x] & forms[y])
    readers(n, collisions, copied)
    return len(copied), len(set.union(*forms))


def survey(tables, n, m):
    counts = [0] * (min(n, m) + 1)
    least = [1 << m] * len(counts)
    for rows in tables:
        k, reachable = inspect(rows, n, m)
        assert k <= m and reachable >= 1 << k, rows
        counts[k] += 1
        least[k] = min(least[k], reachable)
    assert all(counts) and least == [1 << k for k in range(len(counts))]
    return dict(old=n, record=m, binary_answer_tables=1 << (1 << n), total_closed=sum(counts),
                by_distinct_inputs_copied=counts, fewest_reachable_forms=least)


def one_fetch(projections):
    # Hiding all other record bits preserves totality and majority. Allow
    # either directive its own arbitrary one-bit projection and decoder.
    successes = []
    for shift in (2, 0):
        wanted = [((x >> shift) & 3) in (1, 2) for x in range(16)]
        decoders = list(product((0, 1), repeat=2))
        good = sum(all(rule[row & 1] == wanted[row >> 1] for row in rows)
                   for rows in projections for rule in decoders)
        assert good == 0
        successes.append(good)
        # Two raw fetches suffice. A directly supplied answer would also
        # work in one fetch but fails the majority premise.
        read_two = [((x >> shift) & 1) ^ ((x >> (shift + 1)) & 1) for x in range(16)]
        assert read_two == wanted
        direct = {2 * x + d for x, d in enumerate(wanted)}
        assert not closed(direct) and all(row & 1 == wanted[row >> 1] for row in direct)
    return dict(projections=len(projections), decoders_per_projection=len(decoders),
                exact_by_selected_pair=successes)


def controls():
    extra = {int(f"{x}{y}{x}{y}{t}", 2) for x, y, t in product((0, 1), repeat=3)
             if t <= x}
    assert closed(extra) and inspect(extra, 2, 3) == (2, 6)
    assert wires(extra, 2, 3) == {2: (1, 0), 1: (0, 0)}
    constrained = {4 * x + 2 * y + t for x, y, t in product((0, 1), repeat=3)
                   if x <= t <= y}
    assert constrained == {0, 2, 3, 7} and closed(constrained)
    assert not wires(constrained, 2, 1)
    extremes = [{r & 1 for r in constrained if r >> 1 == x} for x in (0, 3)]
    assert extremes == [{0}, {1}]
    free = set(range(8))
    chosen = {4 * x + 2 * y + (x ^ y) for x, y in product((0, 1), repeat=2)}
    assert closed(free) and chosen < free and not closed(chosen)
    assert majority(0, 3, 5) == 1 and 1 not in chosen
    return dict(xy_xyt_where_t_le_x=sorted(f"{r:05b}" for r in extra),
                xyt_where_x_le_t_le_y=sorted(f"{r:03b}" for r in constrained),
                choosing_difference_from_free_t=sorted(f"{r:03b}" for r in chosen),
                missing_majority="001")


def main():
    direct = []
    shapes = []
    for width in (2, 3, 4):
        relations = [rows for rows in subsets(width) if closed(rows)]
        direct.append(dict(bits=width, subsets=1 << (1 << width), closed=len(relations)))
        for m in range(1, width):
            n = width - m
            total = [rows for rows in relations if len({r >> m for r in rows}) == 1 << n]
            shapes.append(survey(total, n, m))
            if width == 4:
                larger = extend(total)
                if m == 1:
                    larger = list(larger)
                    fetch = one_fetch(larger)
                shapes.append(survey(larger, n + 1, m))
    shapes.sort(key=lambda s: (s["old"], s["record"]))
    print(json.dumps(dict(direct=direct, shapes=shapes, single_fetch=fetch,
                          controls=controls()), indent=2))


if __name__ == "__main__":
    main()

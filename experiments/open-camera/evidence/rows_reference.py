"""Complete histories for theory.md §3 at 543003d, m=1, k=2.

Independent check of the proposed permissions on an open two-column camera.
Orientation, time order, positive union, the two velocity grants, the earlier
images and the marked point are given. Enumerate every subset of relevant
constant-velocity paths before testing new readings. Include both the one-image
experiment and a separate experiment adding a fully bright image at -2.

Predictions from the hand argument, before enumeration: no reading with fewer
than two dark sites separates the films. Two zeros in row 0 keep both films
possible but exclude rightward motion exactly when the old left site was lit.
A differing answer with fewer zeros, a conflict in this test, or an unchanged
mark would refute these predictions. Also check the proposed three-zero
minimal conflict. These are examiner's possibilities, with no claim about
how a recipient acquired the rules, retained a state or routed a signal.

Follow-up prompted by the first maps: list *all* minimal joint conflicts at
m=1, including any larger than the proposed triple. Compare every proper
subset to exclude a smaller conflict within a listed set. Check whether
adding the bright earlier exposure or a compatible positive reading can
change any answer in this particular family.

Replay with python3 -ISB rows_reference.py and compare to rows_reference.json.
"""

from collections import Counter
from itertools import product
import json


S, R, J = (0, 0), (1, 0), (1, 1)
Q = (0, 1)
DESTINATIONS = {(0, 1): 1, (1, 1): 2, (1, 2): 4}
PIXELS = tuple((x, y) for y in range(3) for x in range(2))
FULL = (1 << len(PIXELS)) - 1


def ray_traces(depth, velocities):
    """Name a ray by its velocity and its position at 0, even outside.

    Anchor at every in-frame event at every time, irrespective of brightness.
    Any omitted ray misses every observation and the mark. Removing those
    rays cannot change an answer, and any enumerated subset is finite.
    """
    rays = {(dx, dy, x + lag * dx, y + lag * dy)
            for dx, dy in velocities for lag in range(depth + 1)
            for x, y in PIXELS}
    traces = []
    for dx, dy, x, y in sorted(rays):
        movie = route = 0
        for lag in range(depth + 1):
            point = x - lag * dx, y - lag * dy
            if point in PIXELS:
                movie |= 1 << (6 * lag + PIXELS.index(point))
            if lag == 1 and point == Q:
                route = DESTINATIONS[x, y]
        traces.append((movie, route))
    return traces


def enumerate_histories(depth, velocities):
    """Branch on each whole path. Pool identical outcomes only at the leaves."""
    paths = ray_traces(depth, velocities)
    complete = (Counter(), Counter())
    all_bright = (1 << (6 * depth)) - 1
    prior = {all_bright ^ 1: 0, all_bright: 1}  # low bit at (0,0), time -1
    leaves = 0

    def visit(n, movie, routes):
        nonlocal leaves
        if n:
            trace, mark = paths[n - 1]
            visit(n - 1, movie, routes)
            visit(n - 1, movie | trace, routes | mark)
            return
        leaves += 1
        earlier = movie >> 6
        if earlier in prior:
            assert routes  # every requested history has a light at Q at -1
            complete[prior[earlier]][movie & FULL, routes] += 1

    visit(len(paths), 0, 0)
    assert leaves == 2 ** len(paths)
    return len(paths), leaves, complete


def contacts():
    """Little-endian ternary digits in row order. 0 unknown, 1 dark, 2 lit."""
    for digits in product(range(3), repeat=6):
        index = sum(d * 3**i for i, d in enumerate(digits))
        dark = sum(1 << i for i, d in enumerate(digits) if d == 1)
        lit = sum(1 << i for i, d in enumerate(digits) if d == 2)
        yield index, dark, lit


def answer(complete):
    """Retain each destination if any matching complete history realizes it."""
    result = [None] * (3**6)
    for index, dark, lit in contacts():
        routes = 0
        for image, marked in complete:
            if image & (dark | lit) == lit:
                routes |= marked
        assert result[index] is None
        result[index] = routes
    return result


def check(records):
    # Test the hand predictions only after constructing every answer.
    for case in ("SR", "SJ"):
        absent, present = (records[bit, case] for bit in (0, 1))
        for index, dark, _ in contacts():
            if dark.bit_count() < 2:
                assert absent[index] == present[index] != 0
    joint = [[a | b for a, b in zip(records[bit, "SR"], records[bit, "SJ"])]
             for bit in (0, 1)]
    row = 3**0 + 3**1
    assert [responses[row] for responses in joint] == [7, 5]
    triple = row + 3**3
    assert joint[1][triple] == 0
    for index, dark, lit in contacts():
        if not lit and not (dark & ~0b001011) and index != triple:
            assert joint[1][index] != 0
    return joint


def follow_up(records, joint):
    # Exhaust all proper subsets, without using the case-wise supplier bound.
    dark_sets = {dark: index for index, dark, lit in contacts() if not lit}
    assert len(dark_sets) == 64
    for row in records.values():
        for index, dark, _ in contacts():
            assert row[index] == row[dark_sets[dark]]
    minima = []
    for row in joint:
        dead = {dark for dark, index in dark_sets.items() if not row[index]}
        minima.append([[i for i in range(6) if dark & (1 << i)]
                       for dark in sorted(dead)
                       if not any(other != dark and other & dark == other
                                  for other in dead)])
    return {
        "minimal_joint_dark_sets_by_left_bit": minima,
        "distinct_routes_when_both_possible": sum(
            a != b and min(a, b) > 0 for a, b in zip(*joint)),
        "distinct_viability": sum(bool(a) != bool(b) for a, b in zip(*joint)),
    }


def main():
    maps, counts, comparisons = {}, {}, {}
    for depth in (1, 2):
        records = {}
        for case, velocities in (("SR", (S, R)), ("SJ", (S, J))):
            n, leaves, complete = enumerate_histories(depth, velocities)
            counts[f"{depth}-{case}"] = {
                "paths": n, "subsets": leaves,
                "matching_by_left_bit": [sum(c.values()) for c in complete],
                "next_images_by_left_bit": [len({i for i, _ in c}) for c in complete],
            }
            for bit in (0, 1):
                result = answer(complete[bit])
                records[bit, case] = result
                maps[f"{depth}-{bit}-{case}"] = "".join(format(m, "X") for m in result)
        comparisons[depth] = follow_up(records, check(records))
    for case in ("SR", "SJ"):
        for bit in (0, 1):
            assert maps[f"1-{bit}-{case}"] == maps[f"2-{bit}-{case}"]
    assert comparisons[1] == comparisons[2]
    result = {"counts": counts, "maps": maps, "joint_at_each_depth": comparisons[1]}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()

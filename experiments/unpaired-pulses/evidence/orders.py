"""Check the two reversal bounds in reports/before-a-row/limits.md.

The examiner knows every rise and every reporting wire. Each undirected
wire has one report, oriented by which switch rose first. For small layouts
classify a record by *all* rise orders yielding it, before looking for paths.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, pairwise, permutations, product
import json
from math import comb, factorial


LR, RL = (0, 1), (1, 0)


def orient(wires, order):
    rank = {v: i for i, v in enumerate(order)}
    return tuple((a, b) if rank[a] < rank[b] else (b, a) for a, b in wires)


def by_rises(n, wires):
    records = defaultdict(set)
    for order in permutations(range(n)):
        direction = LR if order.index(0) < order.index(1) else RL
        records[orient(wires, order)].add(direction)
    return records


def linear_order(n, arrows):
    """Remove sources. Include isolated switches and reject any cycle."""
    remaining = set(range(n))
    order = []
    while remaining:
        starts = remaining - {v for u, v in arrows if u in remaining}
        if not starts:
            return None
        first = min(starts)
        order.append(first)
        remaining.remove(first)
    return tuple(order)


def by_arrows(n, wires):
    """For larger examples try all signs and both possible extra constraints."""
    records = {}
    for arrows in product(*[(e, e[::-1]) for e in wires]):
        allowed = {d for d in (LR, RL) if linear_order(n, arrows + (d,))}
        if allowed:
            records[arrows] = allowed
    return records


def distances(arrows, *starts):
    steps = {v: 0 for v in starts}
    frontier = set(starts)
    distance = 0
    while frontier:
        distance += 1
        frontier = {v for u, v in arrows if u in frontier and v not in steps}
        steps.update(dict.fromkeys(frontier, distance))
    return steps


def undirected(wires):
    return wires + tuple((v, u) for u, v in wires)


@cache
def predicted(wires, left=0, right=1):
    """Compute the proposed cost for every choice of first separator."""
    both = undirected(wires)
    if (left, right) in both:
        return 1
    if right not in distances(both, left):
        return None
    splits = set()
    for middle in {u for u, v in both} - {left, right}:
        rest = tuple(e for e in both if middle not in e)
        a = distances(rest, left)
        if right in a:
            continue
        b = distances(rest, right)

        def part(nodes):
            keep = set(nodes) | {middle}
            return tuple((x, y) for x, y in wires if x in keep and y in keep)

        splits.add(predicted(part(a), left, middle) + predicted(part(b), middle, right))
    assert len(splits) <= 1, (wires, left, right, splits)
    return splits.pop() if splits else 2


def protected(wires, radius):
    d = distances(undirected(wires), 0, 1)
    return {i for i, e in enumerate(wires) if any(d.get(v, radius) < radius for v in e)}


def compare(wires, records, radius=1):
    """Check reach in every record. Count each opposite pair exactly once."""
    forced = {LR: [], RL: []}
    for arrows, allowed in records.items():
        routes = {(a, b) for a, b in (LR, RL) if b in distances(arrows, a)}
        assert routes == (allowed if len(allowed) == 1 else set()), (arrows, allowed)
        if len(allowed) == 1:
            forced[next(iter(allowed))].append(arrows)
    assert len(forced[LR]) == len(forced[RL])
    locked = protected(wires, radius)
    if radius == 1:
        assert locked == {i for i, e in enumerate(wires) if 0 in e or 1 in e}
    costs, preserving = Counter(), Counter()
    best = None
    for first, second in product(forced[LR], forced[RL]):
        changed = {i for i, e in enumerate(first) if e != second[i]}
        if len(changed) == 1:
            assert first[next(iter(changed))] == LR, (first, second)
        fixed = changed.isdisjoint(locked)
        # Among equally cheap examples show one preserving the ends if possible.
        if best is None or len(changed) < best[0] or (len(changed) == best[0] and fixed):
            best = (len(changed), first, second)
        costs[len(changed)] += 1
        if fixed:
            preserving[len(changed)] += 1
    assert min(costs, default=None) == predicted(wires), (wires, best, predicted(wires))
    return (len(forced[LR]), len(forced[RL])), costs, preserving, best


def all_layouts(n):
    potential = tuple(combinations(range(n), 2))
    legal = left = right = 0
    minima, changes, preserving = Counter(), Counter(), Counter()
    for count in range(len(potential) + 1):
        for wires in combinations(potential, count):
            records = by_rises(n, wires)
            assert records == by_arrows(n, wires), wires
            (lr, rl), costs, local, best = compare(wires, records)
            assert not local, (wires, local)
            minima[str(best[0]) if best else "disconnected"] += 1
            legal += len(records)
            left += lr
            right += rl
            changes.update(costs)
            preserving.update(local)
    assert minima.total() == 2 ** comb(n, 2)
    return dict(layouts=minima.total(), orders_per_layout=factorial(n),
                legal_records=legal, cyclic_records=3 ** len(potential) - legal,
                only_LR=left, only_RL=right, either=legal - left - right,
                layouts_by_minimum=dict(sorted(minima.items())),
                opposite_pairs=changes.total(), pairs_by_changes=dict(sorted(changes.items())),
                pairs_preserving_radius_1=preserving.total())


def show(sequence):
    return " ".join(map(str, sequence))


def witness(n, wires, first, second):
    orders = []
    for arrows, (a, b) in zip((first, second), (LR, RL)):
        order = linear_order(n, arrows)
        assert order and orient(wires, order) == arrows
        assert b in distances(arrows, a) and not linear_order(n, arrows + ((b, a),))
        orders.append(show(order))
    changes = [show(e) for i, e in enumerate(first) if e != second[i]]
    return dict(rise_orders_LR_then_RL=orders, reversed_arrows_in_LR=changes)


def cuts(n, arrows, internal):
    """Keep a smallest loss or internal cut admitting the opposite order."""
    candidates = range(2, n) if internal else arrows
    for size in range(len(candidates) + 1):
        for omit in combinations(candidates, size):
            if internal:
                remaining = tuple(e for e in arrows if set(e).isdisjoint(omit))
            else:
                remaining = tuple(e for e in arrows if e not in omit)
            if linear_order(n, remaining + (RL,)):
                return omit
    raise AssertionError(arrows)


def example(n, paths, expected):
    # Keep the wires in path direction as the reference record for the cuts.
    wires = tuple(sorted({e for path in paths for e in pairwise(path)}))
    records = by_arrows(n, wires)
    assert records[wires] == {LR}
    _, costs, local, (least, first, second) = compare(wires, records)
    losses, cut = cuts(n, wires, False), cuts(n, wires, True)
    assert (len(losses), least, len(cut)) == expected, (paths, losses, least, cut)
    return dict(paths_for_loss_and_cut=list(map(show, paths)),
                minimum_report_loss=len(losses), removed_arrows=list(map(show, losses)),
                minimum_internal_cut=len(cut), removed_switches=cut,
                opposite_pairs=costs.total(), pairs_preserving_radius_1=local.total(),
                minimum_preserving_radius_1=min(local, default=None),
                minimum_reversals_over_pairs=least,
                **witness(n, wires, first, second))


def two_paths(r):
    n = 4 * r + 2
    length = 2 * r + 1
    upper = (0, *range(2, length + 1), 1)
    lower = (0, *range(length + 1, n), 1)
    wires = tuple(pairwise(upper)) + tuple(pairwise(lower))
    middle = {r, length + r}
    outer = protected(wires, r)
    assert outer == set(range(len(wires))) - middle
    assert len(protected(wires, r + 1)) == len(wires)
    first = tuple(e if i < length or i in middle else e[::-1]
                  for i, e in enumerate(wires))
    second = tuple(e[::-1] if i in middle else e for i, e in enumerate(first))
    result = dict(switches=n, paths=list(map(show, (upper, lower))), all_pairs_checked=r <= 3,
                  protected_wires=len(outer), **witness(n, wires, first, second))
    assert len(result["reversed_arrows_in_LR"]) == predicted(wires) == 2
    if r <= 3:
        records = by_arrows(n, wires)
        _, costs, local, _ = compare(wires, records, r)
        assert local and set(local) == {2}
        result.update(opposite_pairs=costs.total(), pairs_preserving_radius=local.total(),
                      minimum_with_protection=min(local))
    return result


if __name__ == "__main__":
    cases = {n: all_layouts(n) for n in range(2, 6)}
    counts = ("layouts", "legal_records", "cyclic_records", "only_LR", "only_RL",
              "either", "opposite_pairs", "pairs_preserving_radius_1")
    print(json.dumps({
        "ends": {"L": 0, "R": 1},
        "totals_through_five": {k: sum(case[k] for case in cases.values()) for k in counts},
        "labelled_layouts_by_switch_count": cases,
        "ten_wire_line": example(11, [(0, *range(2, 11), 1)], (1, 10, 1)),
        "square": example(4, [(0, 2, 1), (0, 3, 1)], (2, 2, 2)),
        "shared_switch_4": example(7, [(0, a, 4, b, 1)
                                      for a, b in product((2, 3), (5, 6))], (2, 4, 1)),
        "two_paths_by_radius": {r: two_paths(r) for r in (1, 2, 3, 10)}
    }, indent=2))

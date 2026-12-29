"""Outside histories only. Replay with python3 -ISB resets.py > resets.json.

An arrow XY requires a release while X is high, then passage while Y is
low. Each gap between changes can contain finitely many distinct events.
Releases in the gap can all precede its passages. Reports can wait for any
delivery order. Endpoints L and R rise once, with independent levels.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
import json
from math import factorial


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def physical(sites, resets):
    """Enumerate every interleaving of actual rises, drops and second rises.

    In each gap a high source can release to every other switch. A pulse
    already sent survives a drop. Record all possible passages together,
    including through destinations that are low again. Any subset can
    be reported. Never pool the passages of different histories.
    """
    remaining = {x: 3 if x in resets else 1 for x in sites}
    total = sum(remaining.values())
    histories = defaultdict(set)

    def visit(steps, low, sent, passed, order):
        if not steps:
            histories[order].add(passed)
            return 1
        count = 0
        for x in sites:
            if remaining[x]:
                remaining[x] -= 1
                down = low ^ {x}
                released = sent | (set(sites) - down)
                now = {a + b for a in released for b in down if a != b}
                count += visit(steps - 1, down, released, passed | now,
                               order if x in resets else order + x)
                remaining[x] += 1
        return count

    count = visit(total, set(sites), set(), frozenset(), "")
    assert count == factorial(total) // (6 ** len(resets))
    # Drop dominated histories only within a single reliable rise order.
    maximal = [(order, p) for order, seen in histories.items() for p in seen
               if not any(p < q for q in seen)]
    return count, maximal


def prediction(sites, resets):
    unrestricted = {x + y for x, y in permutations(sites, 2)
                    if x in resets or y in resets}
    for order in permutations(x for x in sites if x not in resets):
        yield "".join(order), unrestricted | {x + y for x, y in combinations(order, 2)}


def interiors(reports, first, last, used=""):
    for x, y in reports:
        if x == first and y not in used:
            if y == last:
                yield set(used)
            else:
                yield from interiors(reports, y, last, used + y)


def check_cuts(reports, outcomes):
    ordinary = outcomes[()]
    if len(ordinary) != 1:
        return None
    direction, = ordinary
    paths = list(interiors(reports, *direction))
    assert paths
    costs = []
    for resets, possible in outcomes.items():
        opened = direction[::-1] in possible
        assert direction in possible
        assert opened == all(p.intersection(resets) for p in paths), (reports, resets)
        if opened:
            costs.append(len(resets))
    if direction in reports:
        assert not costs
        return "direct"
    # Enumerate families of paths, independently of the choice of reset sites.
    width = max(len(f) for f in subsets(paths)
                if len(set().union(*f)) == sum(map(len, f)))
    assert width == min(costs), (reports, paths, costs)
    return str(width)


def small(sites):
    tests = {}
    changes = Counter()
    for resets in subsets(sites[1:-1]):
        n, actual = physical(sites, resets)
        changes[len(resets)] += n
        tests[resets] = actual, list(prediction(sites, resets))

    wires = list(combinations(sites, 2))
    choices = [((), (x+y,), (y+x,), (x+y, y+x)) for x, y in wires]
    if len(sites) > 4:
        choices = [c[:3] for c in choices]
    totals = Counter()
    cuts = Counter()
    for record in product(*choices):
        reports = {xy for wire in record for xy in wire}
        totals["oriented" if all(len(w) <= 1 for w in record) else "two_way"] += 1
        outcomes = {}
        for resets, (actual, expected) in tests.items():
            measured = {o for o, passed in actual if reports <= passed}
            predicted = {o for o, allowed in expected if reports <= allowed}
            assert measured == predicted, (reports, resets, measured, predicted)
            totals["report_and_reset_sets"] += 1
            totals["feasible_reliable_orders"] += len(measured)
            outcomes[resets] = {"LR" if o.index("L") < o.index("R") else "RL"
                                for o in measured}
        if not outcomes[()] and any(outcomes.values()):
            totals["impossible_without_reset_but_possible_with_some_reset"] += 1
        cost = check_cuts(reports, outcomes)
        if cost:
            cuts[cost] += 1
    assert totals["oriented"] == 3 ** len(wires)
    return dict(sites=sites, change_orders_by_reset_count=changes, **totals,
                forced_either_direction_by_least_resets=cuts)


def history(sites, reports, resets, earlier):
    """Search a specified layout for a complete schedule of changes.

    Before a destination's final rise every reported source into it must
    have risen at least once. This suffices too. Release at the first high
    gap and pass in the low gap immediately before the final rise. Cache
    the remaining search by local change counts, with no path calculation.
    """
    limit = tuple(3 if x in resets else 1 for x in sites)
    incoming = [[sites.index(a) for a, b in reports if b == x] for x in sites]
    first = sites.index(earlier)

    @cache
    def finish(done):
        if done == limit:
            return ""
        for i, x in enumerate(sites):
            if done[i] == limit[i] or (x in "LR" and x != earlier and not done[first]):
                continue
            if done[i] + 1 == limit[i] and any(not done[j] for j in incoming[i]):
                continue
            suffix = finish(done[:i] + (done[i] + 1,) + done[i+1:])
            if suffix is not None:
                return x + suffix
        return None

    result = finish((0,) * len(sites))
    if result:
        # Replay the witness gap by gap, including releases that outlive a drop.
        low, sent, passed = set(sites), set(), set()
        for x in result:
            low ^= {x}
            sent.update(set(sites) - low)
            passed.update(a + b for a in sent for b in low if a != b)
        assert not low and passed.issuperset(reports)
        assert tuple(result.count(x) for x in sites) == limit
        assert (result.index("L") < result.index("R")) == (earlier == "L")
    return result


def example(text, predicted):
    wires = text.split()
    sites = "".join(sorted(set("".join(wires))))
    internal = sites.replace("L", "").replace("R", "")
    assert history(sites, wires, (), "L") and not history(sites, wires, (), "R")

    def minimum(items, resetting):
        for k in range(1, len(items) + 1):
            witnesses = {}
            for edit in combinations(items, k):
                reports = [w for w in wires if resetting or w not in edit]
                dropped = edit if resetting else ()
                result = history(sites, reports, dropped, "R")
                if result:
                    assert history(sites, reports, dropped, "L")
                    witnesses[" ".join(edit)] = result
            if witnesses:
                return dict(count=k, right_first_by_minimum_edit=witnesses)
        return dict(count=None)

    losses = minimum(wires, False)
    resets = minimum(internal, True)
    # All legal full orientations on this layout, including alternative
    # starting records. A deletion and a reset start from the listed record.
    forced = {"L": [], "R": []}
    for record in product(*[(w, w[::-1]) for w in wires]):
        orders = [x for x in "LR" if history(sites, record, (), x)]
        if len(orders) == 1:
            forced[orders[0]].append(record)
    # Break ties by keeping the listed starting record if possible, then
    # by disturbing the fewest reports touching the ends.
    def pair(a, b):
        changed = [x for x, y in zip(a, b) if x != y]
        outer = sum("L" in x or "R" in x for x in changed)
        return len(changed), a != tuple(wires), outer, a, b

    flips, _, outer, left, right = min(pair(a, b) for a in forced["L"] for b in forced["R"])
    assert (losses["count"], flips, resets["count"]) == predicted
    return dict(reports=text, losses=losses, resets=resets,
                opposite_pair=dict(count=flips, touching_ends=outer, left_first=" ".join(left),
                                   right_first=" ".join(right)))


def main():
    print(json.dumps({
        "small": [small("L" + "ABC"[:n] + "R") for n in range(4)],
        "two_way": "Additional records with both directions on at least one wire, through four sites.",
        "examples": {
            "direct_with_detour": example("LR LA AR", (2, 1, None)),
            "ten_wire_line": example("LA AB BC CD DE EF FG GH HI IR", (1, 10, 1)),
            "parallel": example("LA AR LB BR", (2, 2, 2)),
            "shared_middle": example("LA AM LB BM MC CR MD DR", (2, 4, 1)),
            "distant": example("LA AB BR CL CD RD", (1, 2, 1)),
        },
        "examples_key": (
            "Losses and resets open both orders from the listed record. "
            "Null means impossible. Each appearance of a site in a change "
            "order toggles it, starting low. Opposite pairs minimise reversals "
            "over all legal pairs on the layout."
        )
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

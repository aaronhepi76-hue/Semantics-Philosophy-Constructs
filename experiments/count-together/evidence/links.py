"""One step on even rings. Run python3 -ISB links.py and compare with links.json.

This is an examiner's positional calculation. The two views together give
every adjacent sum. Neither occupancy nor strength 2 is a constraint on the
alternative fields in the separation test. The old receiver is not used.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
import json


def separable(n, sites, low=None):
    """Try each possible first value. The sums then prescribe every other one."""
    field = [0] * n
    for i in sites:
        field[i] = 1 if i == low else 2
    sums = [field[i] + field[(i + 1) % n] for i in range(n)]
    fits = []
    for first in range(4):
        trial = [first]
        for total in sums[:-1]:
            trial.append(total - trial[-1])
        if trial[-1] + first == sums[-1] and all(0 <= x <= 3 for x in trial):
            fits.append(trial)
    return fits == [field]


def assignments(n, old):
    """Try all simultaneous steps, grouping injections by the resulting support."""
    by_support = defaultdict(list)
    for steps in product((-1, 0, 1), repeat=len(old)):
        arrival = tuple((x + step) % n for x, step in zip(old, steps))
        if len(set(arrival)) == len(old):
            by_support[tuple(sorted(arrival))].append(arrival)
    return by_support


def cycle_links(choices):
    """Find a matching independently. Return None if augmentation fails."""
    owner = {}

    def augment(u, seen):
        for v in choices[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in owner or augment(owner[v], seen):
                owner[v] = u
                return True
        return False

    for u in choices:
        if not augment(u, set()):
            return None
    assert set(owner.values()) == set(choices)
    assert all(v in choices[u] for v, u in owner.items())

    # An arrow u -> w means u can take w's assigned destination.
    # Include an eligible link if its current owner can get back to u.
    reach = {u: {owner[v] for v in row} for u, row in choices.items()}
    for w in choices:
        for u in choices:
            if w in reach[u]:
                reach[u].update(reach[w])
    return {(u, v) for u, row in choices.items() for v in row
            if u in reach[owner[v]]}


def sole_round(links):
    """Take all sole options on either side using the same starting degrees."""
    outgoing = Counter(u for u, v in links)
    incoming = Counter(v for u, v in links)
    forced = {(u, v) for u, v in links if outgoing[u] == 1 or incoming[v] == 1}
    old = {u for u, v in forced}
    new = {v for u, v in forced}
    assert len(old) == len(forced) == len(new)  # Only called on feasible steps.
    remaining = {(u, v) for u, v in links if u not in old and v not in new}
    return forced, remaining


def reductions(links):
    taken, left = sole_round(links)
    once = taken | left
    while taken and left:
        more, left = sole_round(left)
        if not more:
            break
        taken.update(more)
    return once, taken | left


def digits(sites):
    return "".join(map(str, sites))


def witness(n, old, maps, possible, rivals):
    """Expose one surplus link by changing just its opening amount to 1."""
    def show(links):
        return [f"{u}->{v}" for u, v in sorted(links)]

    extras = {name: links - possible for name, links in rivals.items()}
    result = {
        "destinations_in_old_site_order": sorted(map(digits, maps)),
        "possible": show(possible),
        "extra": {name: show(links) for name, links in extras.items()},
    }
    # Prefer a link that survives the most pruning, breaking ties by site.
    surplus = extras["repeated"] or extras["once"] or extras["local"]
    if not surplus:
        return result
    source, target = min(surplus)
    assert separable(n, old, low=source)

    def signs(links):
        return sorted({"above" if u == source else "equal" for u, v in links
                       if v == target})

    result["change_only_opening_to_1"] = {
        "source": source, "target": target,
        "signs": {name: signs(links) for name, links in
                  {"exact": possible, **rivals}.items()},
    }
    return result


def ring(n, hand_cases):
    rows = []
    first = {}
    examples = {}
    for k in range(1, n + 1):
        supports = [s for s in combinations(range(n), k) if separable(n, s)]
        # An independent description for uniform 2. The alternating change
        # of one unit in either direction is blocked by a zero of each parity.
        assert supports == [s for s in combinations(range(n), k)
                            if {i % 2 for i in range(n) if i not in s} == {0, 1}]
        counts = dict(supports=len(supports), pairs=len(supports)**2,
                      feasible=0, infeasible=0, assignments=0, possible_links=0,
                      local_extra_pairs=0, once_extra_pairs=0, repeated_extra_pairs=0)
        first_at_k = {}
        for old in supports:
            by_support = assignments(n, old)
            for new in supports:
                maps = by_support.get(new, ())
                choices = {u: [v for v in new if abs(u - v) in (0, 1, n - 1)]
                           for u in old}
                cycle = cycle_links(choices)
                assert (cycle is not None) == bool(maps), (n, old, new)
                if not maps:
                    counts["infeasible"] += 1
                    continue

                possible = {link for arrival in maps for link in zip(old, arrival)}
                assert cycle == possible, (n, old, new, cycle, possible)
                local = {(u, v) for u, row in choices.items() for v in row}
                once, repeated = reductions(local)
                assert possible <= repeated <= once <= local, (n, old, new)
                counts["feasible"] += 1
                counts["assignments"] += len(maps)
                counts["possible_links"] += len(possible)
                rivals = dict(local=local, once=once, repeated=repeated)
                key = f"{digits(old)}->{digits(new)}"
                for name, links in rivals.items():
                    if links != possible:
                        counts[name + "_extra_pairs"] += 1
                        first_at_k.setdefault(name, key)
                        first.setdefault(name, key)
                if key in first.values() or key in hand_cases:
                    examples[key] = witness(n, old, maps, possible, rivals)
        assert counts["feasible"] + counts["infeasible"] == counts["pairs"]
        rows.append(dict(k=k, **counts, first_extra=first_at_k))

    assert set(hand_cases) <= examples.keys()
    totals = {name: sum(row[name] for row in rows) for name in counts}
    return dict(n=n, totals=totals, by_k=rows, first_extra=first,
                hand_cases=hand_cases, witnesses=examples)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print(json.dumps({
        "scope": "Ordered pairs of equally large nonempty supports, all lights at 2. "
                 "Both fields must be unique among all fields with entries 0 through 3.",
        "comparison": "Enumeration and alternating cycles must agree on feasibility "
                      "and every possible link. Sole options are tested on feasible pairs "
                      "only, on both sides at once. No possible link may be lost.",
        "counts": "Assignments and possible links are summed over feasible pairs. "
                  "Extra pairs count steps retaining at least one impossible link, "
                  "locally, after one round, or at the fixed point.",
        "order": "First by k, then lexicographically by old and new support. "
                 "A string of digits lists sites. Arrows run from old to new.",
        "rings": [
            ring(6, ["0123->1234"]),
            ring(8, ["01245->01345"]),
            ring(10, ["01245->01345", "0123467->0134567"]),
        ],
    }, indent=2))

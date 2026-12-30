"""Check memory and routes two ways. Only the examiner compares histories.
Each history here is a partial assignment, irrespective of delivery order.
"""
import itertools as it
import json
import math

SITES = (0, 1, 2)
UNSET = -1
PINS = tuple(it.product((UNSET, 0, 1), repeat=3))
WORLDS = tuple(it.product((0, 1), repeat=3))
ARCS = tuple(it.permutations(SITES, 2))


def family():
    for mask in range(1, 1 << len(WORLDS)):
        yield tuple(w for j, w in enumerate(WORLDS) if mask >> j & 1)


# First calculation uses the proposed exclusions.
def entries(word):
    return frozenset((i, v) for i, v in enumerate(word) if v != UNSET)


def minimal_exclusions(worlds):
    allowed = [entries(w) for w in worlds]
    found = set()
    for part in sorted(map(entries, PINS), key=len):
        if not any(part <= row for row in allowed) and not any(q <= part for q in found):
            found.add(part)
    return frozenset(found)


def demands(excluded, budget, conflict):
    paths = set()
    for q in excluded:
        sites = {i for i, _ in q}
        if len(q) <= budget + 1:
            paths.update(it.permutations(sites, 2))
        if conflict and len(q) <= budget:
            paths.update((i, j) for i in sites for j in SITES if i != j)
    return paths


def paths_through(edges):
    paths = set(edges)
    for k in SITES:
        paths.update({(i, j) for i in SITES for j in SITES
                      if (i, k) in paths and (k, j) in paths})
    return paths


# Second calculation filters whole rows without using the exclusions.
# A local 1, 2 or 3 means only 0, only 1 or either. 0 means impossible.
def direct(worlds, budget, conflict):
    required = {}
    for pins in PINS:
        if len(pins) - pins.count(UNSET) > budget:
            continue
        rows = [w for w in worlds if all(
            v == UNSET or v == value for v, value in zip(pins, w))]
        if rows or conflict:
            required[pins] = tuple(sum(1 << v for v in {w[i] for w in rows})
                                   for i in SITES)
    return required


def ancestors(edges, target):
    seen, waiting = {target}, [target]
    while waiting:
        destination = waiting.pop()
        for i, j in edges:
            if j == destination and i not in seen:
                seen.add(i)
                waiting.append(i)
    return tuple(sorted(seen))


def same_view_conflict(required, target, visible):
    first = {}
    for pins, contents in required.items():
        key = tuple(pins[i] for i in visible)
        previous = first.setdefault(key, pins)
        if required[previous][target] != contents[target]:
            return previous, pins
    return None


def common_separator(one, other):
    return next((p for p, reply in one.items()
                 if p in other and reply != other[p]), None)


def networks():
    for mask in range(1 << len(ARCS)):
        edges = tuple(e for j, e in enumerate(ARCS) if mask >> j & 1)
        yield edges, paths_through(edges), [ancestors(edges, i) for i in SITES]


def run(budget, conflict):
    graphs = list(networks())
    before, required_links = [], {}
    accepted = equivalent = 0
    for worlds in family():
        answer = direct(worlds, budget, conflict)
        excluded = minimal_exclusions(worlds)
        fingerprint = frozenset(q for q in excluded if len(q) <= budget + 1)
        for earlier, old, old_fp in before:
            p = common_separator(answer, old)
            assert (p is None) == (fingerprint == old_fp), (worlds, earlier, budget, p)
            equivalent += p is None
        before.append((worlds, answer, fingerprint))
        needed = demands(excluded, budget, conflict)
        required_links[worlds] = needed
        collisions = {}
        for i in SITES:
            for mask in range(8):
                if mask >> i & 1:
                    visible = tuple(j for j in SITES if mask >> j & 1)
                    problem = same_view_conflict(answer, i, visible)
                    predicted = any(j == i and k not in visible for k, j in needed)
                    assert (problem is not None) == predicted, (worlds, i, visible, problem)
                    collisions[i, visible] = problem

        for edges, routes, visible in graphs:
            obstruction = any(collisions[i, visible[i]] is not None for i in SITES)
            assert (needed <= routes) == (not obstruction), (worlds, budget, edges)
            accepted += not obstruction
    distinct = len({fp for _, _, fp in before})
    if budget != 1:
        assert distinct == (27 if budget == 0 else 255)
    return dict(job="conflict" if conflict else "compatible", budget=budget,
                preparations=len(before), preparation_pairs=math.comb(len(before), 2),
                pairs_without_separator=equivalent, distinct_preparations=distinct,
                network_cases=len(graphs)*len(before), enough_networks=accepted,
                insufficient_networks=len(graphs)*len(before)-accepted,
                directed_paths_in_examples=controls(required_links, budget, conflict))


def controls(rules, b, conflict):
    parity = tuple(w for w in WORLDS if sum(w) % 2 == 0)
    equal = tuple(w for w in WORLDS if w[0] == w[1])
    single = tuple(w for w in WORLDS if w[0] == 0)
    assert rules[WORLDS] == set()
    assert rules[parity] == (set(ARCS) if b >= 2 else set())
    pair = {(0, 1), (1, 0)} if b >= 1 else set()
    if conflict and b >= 2:
        pair.update([(0, 2), (1, 2)])
    assert rules[equal] == pair
    assert rules[single] == ({(0, 1), (0, 2)} if conflict and b >= 1 else set())
    return {name: ["ABC"[a] + "->" + "ABC"[d] for a, d in sorted(rules[worlds])]
            for name, worlds in (("even", parity), ("A=B", equal),
                                 ("A always zero", single), ("free", WORLDS))}


if __name__ == "__main__":
    assert __debug__
    print(json.dumps([run(b, c) for b in range(4) for c in (False, True)], indent=2))

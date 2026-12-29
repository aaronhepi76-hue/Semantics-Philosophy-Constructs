"""Examiner's checks for agenda/one-or-two.md, order test 3. Run python3 -ISB patterns.py.

The supplied reports are positive, with no delay bounds. Each query starts
again with the full background. No answer to one query enters another.
"""

from collections import Counter
from graphlib import CycleError, TopologicalSorter
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from math import comb


RULES = ("closing", "sharing", "succession")


def line(k):
    """Primary reports P0 through Pk in their supplied layout."""
    middle = tuple((f"Y{i}", f"X{i+1}") for i in range(1, k))
    return (("L", "X1"),) + middle + ((f"Y{k}", "R"),)


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def schedule(primary, extra, rule=None, selected=()):
    """Return a compatible order or None. No marks or interval tests here.

    Each report needs its source up before its destination rises. Its two
    actions fit in the open gap unless we impose additional constraints on
    them. For succession, explicitly include both actions of every primary.
    """
    order = TopologicalSorter()
    merged = {f"Y{i}": f"X{i}" for i in selected} if rule == "sharing" else {}
    for u, v in primary + extra:
        order.add(merged.get(v, v), merged.get(u, u))
    if rule == "closing":
        # X <= Y admits a strict refinement. Split each tied pair X first,
        # Y second. Pairs are disjoint and all reports were already strict.
        for i in selected:
            order.add(f"Y{i}", f"X{i}")
    elif rule == "succession":
        for j, (u, v) in enumerate(primary):
            order.add(f"release{j}", u)
            order.add(f"passage{j}", f"release{j}")
            order.add(v, f"passage{j}")
        for i in selected:
            order.add(f"release{i}", f"passage{i-1}")
    else:
        assert rule == "sharing" or (rule is None and not selected)
    try:
        return tuple(order.static_order())
    except CycleError:
        return None


def stretches(k):
    return tuple(combinations_with_replacement(range(1, k + 1), 2))


def permissions(primary, extra, rule, spans):
    return {(a, b): schedule(primary, extra, rule, range(a, b + 1)) is not None
            for a, b in spans}


def interval_families(k):
    """Compare full vectors first. Only then encode the computed answers."""
    primary, spans = line(k), stretches(k)
    frequencies = {rule: Counter() for rule in RULES}
    canonical = {rule: set() for rule in RULES}
    for chosen in subsets(spans):
        exit_to_entrance = tuple((f"Y{j}", f"X{i}") for i, j in chosen)
        backwards = tuple((primary[j][1], primary[i-1][0]) for i, j in chosen)
        for extra in (exit_to_entrance, backwards):
            assert schedule(primary, extra) is not None, (k, extra)
        for rule in RULES:
            extra = backwards if rule == "succession" else exit_to_entrance
            answer = permissions(primary, extra, rule, spans)
            # Compare to the construction's prediction on this subset,
            # including subsets with redundant extra reports.
            for (a, b), possible in answer.items():
                predicted = not any(a <= i <= j <= b for i, j in chosen)
                assert possible == predicted, (k, rule, extra, a, b, possible)
            t = tuple(sum(not answer[a, b] for a in range(1, b + 1))
                      for b in range(1, k + 1))
            assert all(ok == (a > t[b-1]) for (a, b), ok in answer.items()), answer
            frequencies[rule][t] += 1
            # t(b) counts excluded beginnings at end b. Check that using
            # only its strict increases as extra reports realises every t.
            increases = tuple((n, b) for b, (old, n) in enumerate(zip((0,) + t, t), 1)
                              if n > old)
            if chosen == increases:
                canonical[rule].add(t)

    expected = {t for t in product(*(range(b + 1) for b in range(1, k + 1)))
                if tuple(sorted(t)) == t}
    assert len(expected) == comb(2*k + 2, k + 1) // (k + 2) == (2, 5, 14, 42)[k-1]
    for rule, records in canonical.items():
        assert records == expected, (k, rule, records ^ expected)
    counts = frequencies["closing"]
    assert set(counts) == expected and counts.total() == 2 ** len(spans)
    assert all(f == counts for f in frequencies.values())
    return {
        "k": k, "subsets_per_family": counts.total(), "stretches_per_subset": len(spans),
        "distinct_patterns": {rule: len(f) for rule, f in frequencies.items()},
        "strict_increase_constructions": len(canonical["closing"]),
        "subsets_per_t_for_each_rule": {"".join(map(str, t)): n
                                        for t, n in sorted(counts.items())},
    }


def check_orders(extra, answers, joint):
    """Check each three-connection example again by trying all 8! strict orders."""
    sites = "L X1 Y1 X2 Y2 X3 Y3 R".split()
    reports = (("L", "X1"), ("Y1", "X2"), ("Y2", "X3"), ("Y3", "R")) + extra
    possible = set()
    together = 0
    witnessed = False
    for order in permutations(sites):
        if any(order.index(u) > order.index(v) for u, v in reports):
            continue
        closing = {i for i in (1, 2, 3) if order.index(f"X{i}") < order.index(f"Y{i}")}
        if {1, 3} <= closing:
            together += 1
            witnessed |= order == joint
        for a, b in answers:
            if closing.issuperset(range(a, b + 1)):
                possible.add((a, b))
    assert possible == {span for span, ok in answers.items() if ok}, (extra, possible, answers)
    assert bool(together) == witnessed == (joint is not None), (extra, together, joint)
    return together


def three_connections():
    """The two examples in stretches.md and the four settings in revision 2."""
    primary, spans = line(3), stretches(3)
    first, second = ("Y3", "X1"), ("Y1", "X3")
    cases = []
    for fixed in ((), (("Y2", "X1"),)):
        options = ((first,), (first, second)) if not fixed else subsets((first, second))
        for optional in options:
            extra = fixed + optional
            assert schedule(primary, extra) is not None
            answers = permissions(primary, extra, "closing", spans)
            joint = schedule(primary, extra, "closing", (1, 3))
            together = check_orders(extra, answers, joint)
            blocked = [span for span, ok in answers.items() if not ok]
            assert blocked == ([(1, 2), (1, 3)] if fixed else [(1, 3)]), (extra, blocked)
            assert (joint is None) == (len(optional) == 2), (extra, joint)
            cases.append({
                "additional_reports": [f"{u} -> {v}" for u, v in extra],
                "contiguous": {f"[{a},{b}]": ok for (a, b), ok in answers.items()},
                "joint_1_and_3": joint is not None,
                "strict_rise_orders_for_joint": together,
                "joint_rise_order": " ".join(joint) if joint else None,
            })
    return {"primary": [f"{u} -> {v}" for u, v in primary], "closing_cases": cases}


def non_neighbours(k):
    primary, spans = line(k), stretches(k)
    pairs = tuple((i, j) for i, j in combinations(range(1, k + 1), 2) if j > i + 1)
    # Primary reports already include all adjacent forward arrows.
    base = (tuple((f"Y{i}", f"X{j}") for i, j in pairs)
            + tuple((f"Y{i+1}", f"X{i}") for i in range(1, k)))
    results = {}
    for rule in ("closing", "sharing"):
        vectors = set()
        for chosen in subsets(pairs):
            extra = base + tuple((f"Y{j}", f"X{i}") for i, j in chosen)
            assert schedule(primary, extra) is not None, (k, extra)
            answers = permissions(primary, extra, rule, spans)
            assert all(ok == (a == b) for (a, b), ok in answers.items()), (rule, extra, answers)
            failed = tuple(pair for pair in pairs if schedule(primary, extra, rule, pair) is None)
            assert failed == chosen, (k, rule, chosen, failed)
            vectors.add(failed)
        assert len(vectors) == 2 ** ((k - 1) * (k - 2) // 2)
        results[rule] = len(vectors)
    return {
        "k": k, "optional_reverse_reports": len(pairs), "backgrounds": 2 ** len(pairs),
        "contiguous_uses_allowed_in_each": "all singletons only",
        "distinct_pair_answers": results,
    }


def delayed(rule):
    primary = line(1)
    start, end = ("R", "L") if rule == "succession" else ("Y1", "X1")
    pairs = tuple(product(("A1", "A2", "A3"), ("B1", "B2", "B3")))
    current, vectors, examples = set(), set(), []
    for prefix in subsets(pairs):
        assert schedule(primary, prefix) is not None
        current.add(schedule(primary, prefix, rule, (1,)) is not None)
        failures = []
        for a, b in pairs:
            left, right = (start, a), (b, end)
            # Every extension starts from the same immutable prefix.
            for leg in (left, right):
                assert schedule(primary, prefix + (leg,), rule, (1,)) is not None, (
                    rule, prefix, leg)
            extra = prefix + (left, right)
            assert schedule(primary, extra) is not None, (rule, extra)
            if schedule(primary, extra, rule, (1,)) is None:
                failures.append((a, b))
        assert tuple(failures) == prefix, (rule, prefix, failures)
        vectors.add(tuple(failures))
        if prefix in ((), (("A2", "B3"),)):
            examples.append({"earlier": [f"{u} -> {v}" for u, v in prefix],
                             "blocked_alternatives": [f"{start} -> {a}, {b} -> {end}"
                                                      for a, b in failures]})
    assert current == {True} and len(vectors) == 512
    return {
        "later_reports": [f"{start} -> Ap", f"Bq -> {end}"],
        "prefixes": 2 ** len(pairs), "present_permissions": sorted(current),
        "alternatives_per_prefix": len(pairs), "either_leg_alone_always_allows": True,
        "distinct_response_vectors": len(vectors), "examples": examples,
    }


if __name__ == "__main__":
    print(json.dumps({
        "interval_families": [interval_families(k) for k in range(1, 5)],
        "three_connections": three_connections(),
        "non_neighbouring_pairs": [non_neighbours(k) for k in range(2, 7)],
        "delayed": {rule: delayed(rule) for rule in RULES},
    }, indent=2))

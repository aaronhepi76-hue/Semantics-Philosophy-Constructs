"""A rival that starts over at each sample. See agenda/one-or-two.md, rev. 3.

Give it the whole record of delivered arrows and source strengths, the possible
connections, the chosen requirement and the comparison with 2. It retains no
earlier permission or transported amount. With full access, any disagreement
with the settled local reads on consistent reports challenges the proposed
equivalence. Restricting access just at the test can separate the two routes.
"""

import json
from graphlib import CycleError, TopologicalSorter
from itertools import product


RULES = ("share", "close", "pulse")


def primary(k):
    return tuple(("L" if i == 0 else f"Y{i}", "R" if i == k else f"X{i+1}")
                 for i in range(k + 1))


def possible(line, reports, selected, rule):
    """Impose the selected requirements together on a fresh whole diagram."""
    if any(line[i - 1] not in reports or line[i] not in reports for i in selected):
        return False

    order = TopologicalSorter()
    if rule == "pulse":
        for arrow in reports:
            source, target = arrow
            order.add(("release", arrow), source)
            order.add(("passage", arrow), ("release", arrow))
            order.add(target, ("passage", arrow))
        for i in selected:
            order.add(("release", line[i]), ("passage", line[i - 1]))
    else:
        # For sharing, identify exactly the required rises. For closing,
        # any equality can be refined by putting X first. The weak demands
        # are disjoint and every other arrow is strict.
        merge = {f"Y{i}": f"X{i}" for i in selected} if rule == "share" else {}
        for u, v in reports:
            order.add(merge.get(v, v), merge.get(u, u))
        if rule == "close":
            for i in selected:
                order.add(f"Y{i}", f"X{i}")
        elif rule != "share":
            raise ValueError(rule)
    try:
        order.prepare()  # detects cycles, including a contracted self-loop
    except CycleError:
        return False
    return True


def predict(k, reports, levels, rule):
    """For each end, return the beginnings whose amounts can enter now.

    levels contains only delivered source strengths, keyed by beginning.
    A missing primary gate prevents the use even if another path exists.
    Inconsistent reports have no compatible order for any selection.
    """
    line = primary(k)
    return {b: tuple(a for a in range(1, b + 1)
                     if a in levels and possible(line, reports, range(a, b + 1), rule))
            for b in range(1, k + 1)}


def contrast(origins, levels):
    values = [levels[i] for i in origins]
    n, total = len(values), sum(values)
    sign = None if not n else (2 * n > total) - (2 * n < total)
    return dict(origins=origins, values=values, count=n, sum=total, sign=sign)


def sample(k, reports, levels, rule):
    return {b: contrast(origins, levels)
            for b, origins in predict(k, reports, levels, rule).items()}


def one():
    line = set(primary(1))
    extra = {
        "plain": set(),
        "X1-N": {("X1", "N")},
        "N-Y1": {("N", "Y1")},
        "X1-N-Y1": {("X1", "N"), ("N", "Y1")},
        "Y1-N": {("Y1", "N")},
        "N-X1": {("N", "X1")},
        "Y1-N-X1": {("Y1", "N"), ("N", "X1")},
        "R-L": {("R", "L")},
    }
    return {name: {r: sample(1, line | more, {1: 1}, r)[1] for r in RULES}
            for name, more in extra.items()}


def two():
    line = set(primary(2))
    left, right = ("Y2", "N"), ("N", "X1")
    a, mid, b = ("Y2", "A"), ("A", "B"), ("B", "X1")
    extra = {
        "plain": set(), "Y2-N": {left}, "N-X1": {right}, "Y2-N-X1": {left, right},
        "Y1-X1": {("Y1", "X1")}, "Y2-X2": {("Y2", "X2")},
        "X2-L": {("X2", "L")}, "R-L": {("R", "L")},
        "Y2-A-B-X1": {a, mid, b}, "reversed_middle": {a, ("B", "A"), b},
        "no_left": {mid, b}, "no_middle": {a, b}, "no_right": {a, mid},
        "middle_only": {mid},
    }
    levels = {1: 1, 2: 3}
    tests = {name: {r: sample(2, line | more, levels, r) for r in RULES}
             for name, more in extra.items()}
    varying = []
    for u, v in product((1, 3), repeat=2):
        sources = {1: u, 2: v}
        varying.append(dict(levels=sources, before=sample(2, line, sources, "close"),
                            after=sample(2, line | {left, right}, sources, "close")))
    # Only the rival's access at read time changes. No report is retracted.
    full = line | {left, right}
    views = {"all": full, "hide_N-X1": full - {right}, "hide_all": set(),
             "restore": full}
    return dict(cases=tests, vary_levels=varying,
                visible_at_test={name: sample(2, view, levels, "close")
                                 for name, view in views.items()})


def pair():
    line, levels = primary(3), {1: 1, 2: 3, 3: 1}
    fixed, out, back = ("Y2", "X1"), ("Y1", "X3"), ("Y3", "X1")
    first, second = ("Y3", "N"), ("N", "X1")
    extra = [
        {back}, {back, out},  # original two backgrounds
        {fixed}, {fixed, out}, {fixed, back}, {fixed, out, back},
        {fixed, out, first}, {fixed, out, second}, {fixed, out, first, second},
    ]
    cases = []
    for additions in extra:
        reports = set(line) | additions
        chosen = (1, 3)
        allow = all(i in levels for i in chosen) and possible(line, reports, chosen, "close")
        cases.append(dict(extra=sorted(additions), ends=sample(3, reports, levels, "close"),
                          joint=contrast(chosen if allow else (), levels)))
    return cases


def delayed():
    """Read each continuation against the unchanged prefix, never cumulatively."""
    line, levels = set(primary(1)), {1: 1}
    pairs = list(product(("A1", "A2", "A3"), ("B1", "B2", "B3")))
    records = {}
    for rule in RULES:
        start, end = ("R", "L") if rule == "pulse" else ("Y1", "X1")
        current, later = set(), []
        for mask in range(1 << len(pairs)):
            prefix = line | {p for bit, p in enumerate(pairs) if mask & (1 << bit)}
            current.add(predict(1, prefix, levels, rule)[1])
            result = 0
            for bit, (a, b) in enumerate(pairs):
                reports = prefix | {(start, a), (b, end)}
                if predict(1, reports, levels, rule)[1]:
                    result |= 1 << bit
            later.append(result)
        records[rule] = dict(before=[contrast(o, levels) for o in sorted(current)],
                             distinct=len(set(later)), readable_by_prefix=later)
    return dict(bits_low_to_high=pairs, branches=records,
                read_if_zero=contrast((), levels), read_if_one=contrast((1,), levels))


def main():
    evidence = dict(sample=2, sign="sample vs mean (-1, 0, 1), null for no comparison",
                    one=one(), two=two(), pair=pair(), delayed=delayed())
    print(json.dumps(evidence, separators=(",", ":"), sort_keys=True))


if __name__ == "__main__":
    main()

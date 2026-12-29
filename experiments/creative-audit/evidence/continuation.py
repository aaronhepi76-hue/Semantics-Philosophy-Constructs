"""Check continued use of a conditional answer and a second rule for source choice."""
from collections import Counter
from itertools import product
import sys


def advance(q, token):
    if token == ".":
        return q
    if token == "?":
        left = advance(q, "0")
        right = advance(q, "1")
        return tuple(a | b | c for a, b, c in zip(q, left, right))
    return tuple(frozenset((b == token, u and b == token) for _, u in possibilities)
                 for b, possibilities in zip("01", q))


def habits():
    start = (frozenset([(True, True)]),) * 2
    records = {start}
    while True:
        fresh = {advance(r, t) for r in records for t in ".01?"}
        if fresh == records:
            break
        records |= fresh
    assert len(records) == 14
    for bits, expected in [((0,), (4, 5)), ((1,), (4, 5)), ((0, 1), (13, 14))]:
        labels = {r: tuple(frozenset(u for l, u in r[b] if l) for b in bits)
                  for r in records}
        sizes = [len(set(labels.values()))]
        while True:
            groups = {}
            for r in records:
                key = labels[r], tuple(labels[advance(r, t)] for t in ".01?")
                labels_next = groups.setdefault(key, [])
                labels_next.append(r)
            if len(groups) == sizes[-1]:
                break
            sizes.append(len(groups))
            labels = {r: i for i, group in enumerate(groups.values()) for r in group}
        assert tuple(sizes) == expected
        print("Conditional only. Available selectors", bits, "at closure, then continuation", sizes)


def late():
    days = []
    allowed = {4, 5, 6}
    for d, source, gap in product(sorted(allowed), (0, 1), (1, 2, 3)):
        arrival = d + source*gap
        ages = arrival, arrival-gap
        days.append((source, ages))
    cases = Counter()
    decisions = Counter()
    for (_, a), (_, b), (source, c) in product(days, repeat=3):
        possible = [i for i, age in enumerate(c) if age in allowed]
        constrained = [i for i in possible if c[i] in a and c[i] in b]
        cases[len(constrained), len(possible)] += 16
        selection = constrained if len(constrained) == 1 else possible
        if len(selection) == 1:
            decisions["right" if source in selection else "wrong"] += 16
        else:
            assert len(possible) == 2 and len(constrained) != 1
            # With crossed items either can emit the given value.
            decisions["unsettled"] += 16
        if not constrained and len(possible) == 1:
            assert source in selection
    assert cases == {(0, 1): 49920, (0, 2): 19200, (1, 1): 12288, (1, 2): 11520, (2, 2): 384}
    assert decisions == {"right": 67968, "wrong": 5760, "unsettled": 19584}
    print("Number of constant sources, all sources and histories", sorted(cases.items()))
    print("Another procedure with the same obligation", sorted(decisions.items()))


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Keep assertions on.")
    habits()
    late()

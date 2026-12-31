"""Recover abstract contacts from role and step labels. No geometry in this module."""
from collections import Counter
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from local import canonical, number


def acquire(graph, labels, kinds, bound, *, literal=True):
    """Simulate the same operation at every site. Indices only address wires.

    A label begins with 0 (early) or 1 (late). A kind begins with a signed
    change measured early to late. Any remaining entries are extra grants.
    Return refinement histories and the table received at each site.
    """
    def rank(keys):
        return number(keys, graph, bound) if literal else canonical(keys)

    ranks = rank(labels)
    history = [ranks]
    for _ in range(bound):
        # A tied pair must occur as many times as it was received.
        reports = [tuple(sorted((kinds[k], ranks[v]) for v, k in row))
                   for row in graph]
        updated = rank(list(zip(ranks, reports)))
        history.append(updated)
        if updated == ranks:
            # The same input would produce exactly these ranks again.
            break
        ranks = updated
    else:
        raise ValueError('insufficient refinement bound')

    # Multiplicity stays INSIDE the row. Repeated copies of the whole row
    # reveal nothing about how many points supplied it.
    rows = list(zip(ranks, labels, reports))
    if literal:
        seen = [frozenset([row]) for row in rows]
        for _ in range(bound):
            new = [seen[u].union(*(seen[v] for v, _ in wires))
                   for u, wires in enumerate(graph)]
            if new == seen:
                break
            seen = new
        tables = [tuple(sorted(table)) for table in seen]
    else:
        # Examiner shortcut only on connected inputs.
        table = tuple(sorted(set(rows)))
        tables = [table for _ in graph]
    return history, tables


def rebuild(table):
    """Input is ONE received table. Neither site addresses nor the total enter."""
    labels = []
    degree = []
    for i, label, reports in table:
        assert i == len(labels)
        labels.append(label)
        degree.append(Counter(reports))

    # Solve the edge balance equations up to scale. The first class is a
    # reference for ratios, never a distinguished point in the input.
    ratios = [None for _ in table]
    ratios[0] = Fraction(1)
    pending = [0]
    while pending:
        i = pending.pop()
        for (kind, j), d in degree[i].items():
            e = degree[j][kind, i]
            assert e and labels[i][0] != labels[j][0]
            value = ratios[i] * d / e
            if ratios[j] is None:
                ratios[j] = value
                pending.append(j)
            else:
                assert ratios[j] == value
    assert None not in ratios
    scale = lcm(*(r.denominator for r in ratios))
    integers = [r.numerator * (scale // r.denominator) for r in ratios]
    divisor = gcd(*integers)
    counts = tuple(n // divisor for n in integers)

    # Every occurrence of a class uses the SAME abstract index order.
    # Position t in a list with each index repeated d times has index t//d.
    contacts = []
    for i, row in enumerate(degree):
        if labels[i][0] == 0:
            for (kind, j), d in row.items():
                e = degree[j][kind, i]
                assert counts[i] * d == counts[j] * e
                for t in range(counts[i] * d):
                    contacts.append(((i, t // d), (j, t // e), kind))
    return counts, tuple(sorted(contacts))

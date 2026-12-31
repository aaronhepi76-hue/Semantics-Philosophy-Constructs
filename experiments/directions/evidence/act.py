"""Local use of a stable table. Only the class, table and contact kind enter."""
from collections import Counter


def eligible(table):
    """Return triples (earlier class, kind, later class) in common order."""
    counts = {i: Counter(row) for i, _, row in table}
    return tuple((i, kind, j)
                 for i, label, _ in table if label[0] == 0
                 for (kind, j), n in sorted(counts[i].items())
                 if n == 1 and counts[j][kind, i] == 1)


def pairings(table):
    """Search on one received table. Include classes with no eligible step."""
    options = {i: [] for i, label, _ in table if label[0] == 0}
    late = {j for j, label, _ in table if label[0] == 1}
    for triple in eligible(table):
        options[triple[0]].append(triple)
    rows = tuple(options.values())

    def extend(chosen, free):
        if len(chosen) == len(rows):
            if not free:
                yield chosen
            return
        for triple in rows[len(chosen)]:
            j = triple[2]
            if j in free:
                yield from extend(chosen + (triple,), free - {j})

    if len(rows) == len(late):
        yield from extend((), late)


def announce(rank, table):
    """One identical report for all contacts, prepared before the pulse."""
    return rank, next(pairings(table), None)


def gate(earlier, later, kind, pulse):
    """Final operation on one contact. Silence if no pairing was found."""
    i, chosen = earlier
    j, other = later
    return int(pulse and chosen is not None and chosen == other
               and (i, kind, j) in chosen)


def broadcast(earlier, pulse):
    """Control with just an earlier-end output, identical on all its wires."""
    return int(pulse and earlier[1] is not None)

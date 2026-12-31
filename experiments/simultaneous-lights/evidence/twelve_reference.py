"""Fractional replay of the twelve-helper schedule using past pulse sets."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import lcm


def _edge(x, y):
    return (x, y) if x < y else (y, x)


def _visual(n):
    return tuple(f"V{i}" for i in range(n))


def offsets(n, rounded):
    """Return W = K - Q on every unordered pair, keyed in lexical order."""
    if n < 7:
        raise ValueError("the ring needs at least seven places")
    d = n + 11
    t, w = Fraction(1, d), Fraction(1, n - 3)
    visual = _visual(n)
    ordinary = visual + tuple("abghcpqMNRU")
    table = dict.fromkeys(combinations(sorted(ordinary), 2), Fraction(0))

    def put(x, y, value):
        table[_edge(x, y)] = Fraction(value)

    for i, j in combinations(range(n), 2):
        put(visual[i], visual[j], 4 if j - i in (1, n - 1) else -16)
    for i in visual:
        for h in "ab":
            put(i, h, t)
        put(i, "g", -t)
        put(i, "h", -2 * t)
        for h in "pq":
            put(i, h, 1)
        put(i, "M", Fraction(2, 3) + w - 4 - 8 * t)
        put(i, "N", -5 - 8 * t)
        put(i, "R", -11 * t / 2)
        put(i, "U", -7 * t)
    for i in "pq":
        put(i, "c", Fraction(1, 2))
    put("a", "c", Fraction(1, 2) - 2 * t)
    put("a", "h", 1 - 2 * t - 3 * (n - 3) * t)
    put("h", "R", -4 - t)
    put("M", "q", 1)
    put("M", "a", 1)
    put("N", "p", 1)
    put("N", "q", -1)
    put("N", "a", -1)
    for i in "MN":
        for j in "Uh":
            put(i, j, -t / 2)

    if rounded:
        grid = lcm(*range(1, d - 1))
        for pair, value in table.items():
            # Fraction rounds exact halfway cases to the even integer.
            table[pair] = Fraction(round(value * grid), grid)
        put("g", "R", -sum(table.values()))

    for i in ordinary:
        target = -2 * d if i == "h" else 0
        put(i, "L", target - sum(table[_edge(i, j)] for j in ordinary if i != j))
    return table


@lru_cache(maxsize=2)
def _initial(n, rounded):
    table = offsets(n, rounded)
    k = int(max(table.values())) + 1
    loads = {pair: k - value for pair, value in table.items()}
    totals = {}
    for (i, j), load in loads.items():
        for site in (i, j):
            totals[site] = totals.get(site, 0) + load
    means = {site: total / (n + 11) for site, total in totals.items()}
    return loads, means


def _replay(n, rounded, prefix, contacts):
    loads, means = _initial(n, rounded)
    history = list(prefix)

    def drive(site, previous):
        arrivals = previous.difference((site,))
        arriving_load = sum(loads[_edge(site, j)] for j in arrivals)
        gains = 0
        for group, _ in history:
            if len(group) > 1 and site in group:
                # Each prior group gave the row one unit. Only its shares
                # on links to current arrivals enter the subtracted sum.
                gains += 1
                arriving_load += Fraction(len(arrivals & group), len(group) - 1)
        return len(arrivals) * (means[site] + Fraction(gains, n + 11)) - arriving_load

    for high, intermediate in contacts:
        previous = history[-1][0] if history else frozenset()
        drives = {i: drive(i, previous) for i in intermediate}
        active = frozenset(high).union(i for i, value in drives.items() if value > 0)
        history.append((active, drives))
    return tuple(history)


@lru_cache(maxsize=2)
def _before_sender(n, rounded, a, b):
    visual = _visual(n)

    def picture(bits, companion):
        return {companion} | {v for i, v in enumerate(visual) if bits & (1 << i)}

    # Each contact lists the forced and the intermediate sites in that order.
    return _replay(n, rounded, (), (
        (picture(a, "a"), ()), (picture(b, "b"), ()), ("a", ()), ("g", visual),
        ("b", ()), ("h", visual), ("g", ()), ("a", visual),
        ("", visual), ("c", "p"), ("a", ()), ("g", visual),
        ("h", ()), ("b", visual), ("", visual), ("c", "q"),
        ("b", ()), ("h", visual), ("c", "a"), ("c", ()),
        ("", "pqa"), ("c", "MN"),
    ))


def reference(n, rounded, a, b, source):
    """Replay masks a and b (bit 0 at V0) then one optional visual sender.

    Return all 28 pairs of active sites and exact intermediate drives.
    Copies keep caller edits separate from the cached first 22 contacts.
    """
    prefix = _before_sender(n, rounded, a, b)
    visual = _visual(n)
    later = {"R"}
    if source is not None:
        if not 0 <= source < n:
            raise ValueError("sender outside the ring")
        later.add(visual[source])
    visits = _replay(n, rounded, prefix, (
        (later, ()), ("U", "h"), ("", visual + ("M", "N")),
        ("c", visual), ("RhU", ()), ("", visual),
    ))
    return [(set(active), drives.copy()) for active, drives in visits]

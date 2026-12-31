"""Eight ordinary contacts with one entry per unordered link.

The fixed integer preparation is shared. Each run carries its own additions
to the links, row sums and last pulses. No motion history enters the field.
"""

from functools import lru_cache
from itertools import combinations
from math import lcm


def _pair(x, y):
    return (x, y) if x < y else (y, x)


@lru_cache(maxsize=16)
def _layout(n, cap, rival):
    if n < 3 or (cap is None and n % 2 == 0) or (cap is not None and cap < 2):
        raise ValueError("Need a ring, with odd size for two colours or a cap >= 2")
    sites = {kind: tuple(f"{kind}{i}" for i in range(n)) for kind in "VUSXEPJ"}
    visual, carry, send, echo, gap, lower, upper = sites.values()
    labels = ["H", *(x for group in sites.values() for x in group)]

    # Walk the path left after omitting a gap, starting at its second end.
    # Each entry is the distance to the closer end along that path.
    distances = [min(i, n - 1 - i) for i in range(n)]
    if cap is None:
        weights = [(-1) ** j for j in distances]
        lo, hi = 0, 2
    else:
        weights = [(-1) ** j * max(0, cap - 1 - j) for j in distances]
        lo, hi = cap, 3 * cap - 3
    bonus = 1 + 2 * sum(map(abs, weights))
    offsets = {}
    for i, e in enumerate(gap):
        offsets[_pair(visual[i], carry[i])] = 1
        offsets[_pair(send[i], echo[i])] = 1
        offsets[_pair(visual[i], echo[i])] = -3
        for gate, limit, sign in ((lower[i], lo, -1), (upper[i], hi, 1)):
            offsets[_pair("H", gate)] = -2 * bonus - limit
            offsets[_pair(e, gate)] = -sign if rival else sign
        for t, weight in enumerate(weights):
            j = (i + 1 + t) % n
            endpoint = int(distances[t] == 0)
            offsets[_pair(e, send[j])] = endpoint - 1
            offsets[_pair(e, visual[j])] = endpoint
            for gate in (lower[i], upper[i]):
                offsets[_pair(gate, carry[j])] = weight
                offsets[_pair(gate, visual[j])] = weight + bonus * endpoint

    magnitude = dict.fromkeys(labels, 0)
    balance = dict.fromkeys(labels, 0)
    for pair, weight in offsets.items():
        for x in pair:
            magnitude[x] += abs(weight)
            balance[x] += weight
    base = 3 + max(magnitude.values())
    # Forcing a pair once adds exactly one unit. Store the repeat count
    # directly for every pair, then start the film with empty pulses.
    q = {edge: base - offsets.get(edge, 0) for edge in combinations(sorted(labels), 2)}
    for x in labels:
        eta = -2 if x in visual else int(x in gap and not rival)
        q[x, "Z"] = base + balance[x] + eta

    d = len(labels)  # Z is the additional site
    unit = lcm(*range(1, d + 1))
    totals = dict.fromkeys([*labels, "Z"], 0)
    for (x, y), count in q.items():
        totals[x] += count * unit
        totals[y] += count * unit
    return sites, q, totals, d, unit


def prepared(n, cap, rival):
    """Return a fresh map of all distinct unordered pairs to unscaled Q."""
    return _layout(n, cap, rival)[1].copy()


def witness(n, cap, rival, a, b, source):
    """Return (active, drives, gains) at each visit for two picture masks.

    Site i is bit i. Use cap=None for two colours, rival=True for the H
    contact, source=None for no subsequent pulse. Gains are cumulative in
    units of 1/L, drives in units of 1/(d L), where L = lcm(1,...,d).
    """
    sites, q, initial, d, unit = _layout(n, cap, rival)
    totals = initial.copy()
    gains = {}
    history = []

    def contact(forced=(), intermediate=()):
        old = history[-1][0] if history else set()
        drives = {}
        for x in intermediate:
            incoming = 0
            for y in old:
                if x != y:
                    edge = _pair(x, y)
                    incoming += unit * q[edge] + gains.get(edge, 0)
            drives[x] = (len(old) - (x in old)) * totals[x] - d * incoming

        active = set(forced)
        active.update(x for x, drive in drives.items() if drive > 0)
        if len(active) > 1:
            change = unit // (len(active) - 1)
            for edge in combinations(sorted(active), 2):
                x, y = edge
                gains[edge] = gains.get(edge, 0) + change
                totals[x] += change
                totals[y] += change
        history.append((active, drives, gains.copy()))

    def picture(mask):
        return {x for i, x in enumerate(sites["V"]) if mask & (1 << i)}

    contact(picture(a))
    contact(picture(b) | {"H"}, sites["U"])
    contact({"H"}, sites["P"] + sites["J"])
    contact({"H"} if rival else sites["S"], sites["E"])
    contact()
    contact(() if source is None else (sites["S"][source],))
    contact(intermediate=sites["E"] + sites["X"])
    contact(intermediate=sites["V"])
    return history

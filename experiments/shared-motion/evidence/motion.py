"""Uniform operations on an occupied contact network. No coordinates or movements.

Site and contact indices route messages. A common size bound K is per time.
An axis is represented by a one-hot bit, or only a straight/bent comparison
is supplied for each two occurrences at a site. Codes 1 and 2 in the second
case refer to the focal contact here, never to a shared direction name.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from local import incidence, permissions, spread


def endpoint_messages(graph, live, *, axes=None, meetings=None):
    """At each incidence send a copy of the set relative to the contact there."""
    assert (axes is None) != (meetings is None)
    output = []
    for u, row in enumerate(graph):
        if axes is not None:
            mask = 0
            for _, i in row:
                if live >> i & 1:
                    mask |= axes[i]
            output.append({i: mask for _, i in row})
        else:
            heard = {}
            for _, i in row:
                mask = 0
                for _, j in row:
                    if live >> j & 1:
                        # Comparison with the focal contact itself gives straight.
                        mask |= 1 if i == j or meetings[u][i, j] else 2
                heard[i] = mask
            output.append(heard)
    return output


def retain(links, at):
    """A distinct register at each contact. No later access to site records."""
    return tuple((at[s][i], at[t][i]) for i, (s, t) in enumerate(links))


def compare(records):
    """This binary response does not consult the possible bit for this contact."""
    return tuple(a & b == 0 for a, b in records)


def describe(records, live):
    """Optional annotation restricted to the impossible contacts."""
    return tuple('possible' if live >> i & 1 else
                 'different' if not a & b else
                 'equal' if a == b and a.bit_count() == 1 else 'optional'
                 for i, (a, b) in enumerate(records))


def common(graph, records, bound):
    """A common output at every site. Allow only singleton local sets and
    require agreement across every wire. An uncovered site fails as well.
    """
    bad = [a.bit_count() != 1 or a != b for a, b in records]
    flags = [any(bad[i] for _, i in row) for row in graph]
    return tuple(not x for x in spread(graph, flags, bound, largest=True))


def forced(size, links, K):
    """Parallel leaf removal. Return only pairs forced before the common time."""
    waiting = [True]*size
    graph = incidence(size, links)
    paired = 0
    for _ in range(2*K):
        offers = []
        for u, row in enumerate(graph):
            available = [i for v, i in row if waiting[u] and waiting[v]]
            offers.append(available[0] if len(available) == 1 else None)
        following = waiting.copy()
        for i, (s, t) in enumerate(links):
            if offers[s] == i or offers[t] == i:
                assert following[s] and following[t]
                paired |= 1 << i
                following[s] = following[t] = False
        if waiting == following:
            break  # repeating an unchanged state cannot make another offer
        waiting = following
    return paired


def from_possible(size, links, K, live, **grants):
    """Second calculation. May be tested with a permission mask in isolation."""
    graph = incidence(size, links)
    held = retain(links, endpoint_messages(graph, live, **grants))
    return dict(held=held, required=compare(held), cases=describe(held, live),
                whole=common(graph, held, 2*K))


def from_leaves(size, links, K, **grants):
    """Whole displacement through leaf removal alone. No permission input."""
    paired = forced(size, links, K)
    graph = incidence(size, links)
    reports = retain(links, endpoint_messages(graph, paired, **grants))
    return common(graph, reports, 2*K), paired


def full(size, links, K, **grants):
    """Start from the original contacts. The integer law is for square grids."""
    live, times = permissions(size, links, K)
    regular = from_possible(size, links, K, live, **grants)
    alternative, paired = from_leaves(size, links, K, **grants)
    return dict(**regular, leaf=alternative, paired=paired, timing=times)


def read(conditions, pulse):
    """A new common stimulus after the receiving conditions have formed."""
    return tuple(bool(pulse and value) for value in conditions)

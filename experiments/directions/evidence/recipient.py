"""Compare marked-source ranks and run two conditional permission calculations."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from local import incidence, spread, refine, permissions


def variation(size, links, opened, marks):
    """An edge sees the incident choices at its earlier end. The mark set
    gives identical membership bits. Order of traversal is immaterial.
    """
    graph = incidence(size, links, opened)
    flags = {}
    for i in marks:
        flags[i] = (0 if not opened >> i & 1 else
                    2 if len(graph[links[i][0]]) == 1 else 1)
    return flags


def compare(size, links, kinds, marks, opened, bound, *, literal=True, equalise=False, settings=None):
    """Local operation up to the first latch or to the two distinct signals.
    Only the examiner ever applies equalise. Fast mode is a table check only.
    """
    assert len(marks) == 2 and marks[0] != marks[1]
    n = size//2
    graph = incidence(size, links)
    flags = variation(size, links, opened, marks)

    def extreme(values, high=True):
        if literal:
            seen = spread(graph, values, bound, largest=high)
            assert len(set(seen)) == 1
            return seen[0]  # the common value, equal at all sites
        return (max if high else min)(values)

    statuses = [extreme([int(any(flags.get(i) == k for _, i in row)) for row in graph])
                for k in (0, 1, 2)]
    if not statuses[1]:
        return bool(statuses[0] and statuses[2]), 'fixed', {}
    if statuses[0] or statuses[2]:
        return True, 'one variable', {}
    if extreme([int(sum(i in flags for _, i in row) == 2) for row in graph]):
        return True, 'shared end', {}
    stages = refine(size, n, links, kinds, bound, allowed=opened, omit=marks, literal=literal,
                    **(settings or {}))
    values = stages[-1]
    marked = [x < n and any(i in flags for _, i in row) for x, row in enumerate(graph)]
    least = extreme([v if yes else bound for v, yes in zip(values, marked)], False)
    most = extreme([v if yes else -1 for v, yes in zip(values, marked)])
    assert 0 <= least <= most < bound
    diagnostics = dict(
        first_difference=next((t for t, vs in enumerate(stages)
                               if len({vs[links[j][0]] for j in marks}) > 1), None),
        source_ranks=[[vs[links[j][0]] for j in marks] for vs in stages])
    if least == most or equalise:
        return True, 'equal reports', diagnostics
    roles = {values[links[i][0]]: i for i in marks}
    return None, (roles[least], roles[most]), diagnostics


def receiver(size, links, kinds, marks, K, *, equalise=False, settle=permissions, settings=None):
    """No coordinates, actual movement list or restriction mask is an input."""
    opened, first = settle(size, links, K)
    answer, case, audit = compare(size, links, kinds, marks, opened, 2*K,
                                  equalise=equalise, settings=settings)
    reports = []
    if answer is None:
        low, high = case
        output = []
        for drop, keep in [(low, high), (high, low)]:
            result, summary = settle(size, links, K, omitted=drop)
            reports.append(summary)
            values = [0]*size
            for j, (u, v) in enumerate(links):
                if j == keep and result >> j & 1:
                    values[u] = values[v] = 1
            output.append(spread(incidence(size, links), values, 2*K, True))
        latch = tuple(bool(a or b) for a, b in zip(*output))
        case = 'separate omissions'
    else:
        latch = (answer,)*size
    return latch, dict(base=first, kind=case, omissions=reports, **audit)


def read(latch, signal):
    """The read has access only to a retained bit at each point and the new stimulus."""
    return tuple(on and signal for on in latch)

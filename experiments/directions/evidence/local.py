"""Uniform local operations. Indices address wiring. No coordinates."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gates import Supply, sample


def incidence(size, links, mask=None):
    data = [[] for _ in range(size)]
    for i, (u, v) in enumerate(links):
        if mask is None or (mask >> i) & 1:
            data[u].append((v, i))
            data[v].append((u, i))
    return data


def spread(graph, initial, bound, largest=False):
    """One broadcast of the current extreme per contact and round.
    Global equality of two consecutive arrays only extends the fixed tail.
    """
    values = list(initial)
    assert len(values) == len(graph) <= bound
    choose = max if largest else min
    for _ in range(bound):
        result = [choose([values[u]]+[values[v] for v, _ in links])
                  for u, links in enumerate(graph)]
        if values == result:
            return values
        values = result
    return values


def number(keys, graph, bound):
    """Rank tuples by flooding one minimum at a time. The tuples are nonempty."""
    values = list(keys)
    assert all(row and row[0] >= 0 for row in values)
    dummy = (bound+100,)
    assert all(value < dummy for value in values)
    ranks = [-1]*len(graph)
    for j in range(bound):
        first = spread(graph, values, bound)
        # A whole sweep selecting no real tuple repeats until the common bound.
        if all(x == dummy for x in first):
            break
        for i, m in enumerate(first):
            if m != dummy and values[i] == m:
                values[i] = dummy
                ranks[i] = j
    assert min(ranks) >= 0
    return ranks


def canonical(keys):
    """Examiner substitute for an exact min flood on a connected graph."""
    ranks = {q: j for j, q in enumerate(sorted(set(keys)))}
    return [ranks[x] for x in keys]


def refine(size, early, links, kinds, bound, *, allowed=None, omit=(), literal=True):
    """Return the ranks after each refinement. Stage zero includes initial kinds.
    On omission calls assume disjoint variable marks. Retain original communication.
    """
    original = incidence(size, links)
    absent = set(omit)
    def assign(keys):
        if literal:
            return number(keys, original, bound)
        return canonical(keys)

    graph = incidence(size, links, allowed)
    labels = [(int(x >= early), tuple(sorted(kinds[i] for _, i in row if i in absent)))
              for x, row in enumerate(graph)]
    ranks = assign(labels)
    stages = [ranks]
    for _ in range(bound):
        keys = [(ranks[x], tuple(sorted((kinds[i], ranks[v]) for v, i in row if i not in absent)))
                for x, row in enumerate(graph)]
        output = assign(keys)
        stages.append(output)
        if ranks == output:
            # The old rank is the first key. Once unchanged, the next complete
            # refinement is the same function of exactly the same arguments.
            break
        ranks = output
    return stages


def permissions(size, links, K, omitted=None, D=4):
    """Delete the indicated mark(s) after eligibility was checked by the caller.
    Propagate singletons, then settle the residual graph by the permanent law.
    """
    n = size//2
    assert size == 2*n and n <= K
    live = (1 << len(links))-1
    if omitted is not None:
        live ^= 1 << omitted
    start = live
    for _ in range(2*K):
        graph = incidence(size, links, live)
        assert all(graph)
        force = [row[0][1] if len(row) == 1 else None for row in graph]
        # Each forced step reports to both ends. Each end closes competitors.
        remove = 0
        for x, row in enumerate(graph):
            for v, i in row:
                if force[v] == i:
                    for _, j in row:
                        if j != i:
                            remove |= 1 << j
        if not remove:
            break
        live &= ~remove
    active = [i for i in range(len(links)) if live >> i & 1]
    pairs = [(links[i][0], links[i][1]-n) for i in active]
    grant = Supply(K, min(K, D), True)
    settled = sample(n, pairs, grant)
    opened = sum(1 << i for j, i in enumerate(active) if settled['live'] >> j & 1)
    return opened, dict(initial=start, after_singles=live, permitted=opened,
                        settled=settled['settled'], allotted=settled['allotted'])

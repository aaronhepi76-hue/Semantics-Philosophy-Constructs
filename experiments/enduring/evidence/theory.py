"""Outside predictions from counts. States and contact indices start at zero."""
from itertools import combinations, product


def demand(word, n):
    net, need = [0] * n, [0] * n
    for x, y in word:
        net[x] += 1
        need[x] = max(need[x], net[x])
        net[y] -= 1
    return tuple(need)


def cuts(word, initial):
    counts = list(initial)
    yield tuple(counts)
    for x, y in word:
        assert counts[x] > 0
        counts[x] -= 1
        counts[y] += 1
        yield tuple(counts)


def stretches(word, least):
    """Positive pairs on the least stock mapped to states visited while alone."""
    at = list(cuts(word, least))
    paths = {}
    for i, (_, state) in enumerate(word):
        needs = set()
        for j in range(i + 1, len(word)):
            if at[j][state] != 1:
                break
            needs.add(state)
            x, y = word[j]
            if x == state:
                paths[i, j] = frozenset(needs)
                state = y
    return paths


def can_share(word, initial):
    """A single marked body can stay during another's turn only with company."""
    at = list(cuts(word, initial))
    for i, (_, state) in enumerate(word):
        options = {state}
        for j in range(i + 1, len(word)):
            x, y = word[j]
            if x in options:
                yield i, j
                if at[j][x] == 1:
                    options.remove(x)
                options.add(y)


def classify(word, n, k):
    least = demand(word, n)
    spare = k - sum(least)
    if spare < 0:
        return None
    forced = stretches(word, least) if spare == 0 else {}
    possible = set()
    for extra in product(range(spare + 1), repeat=n):
        if sum(extra) == spare:
            stock = tuple(d + e for d, e in zip(least, extra))
            possible.update(can_share(word, stock))
    assert forced.keys() <= possible
    return {pair: ('same' if pair in forced else
                   'open' if pair in possible else 'different')
            for pair in combinations(range(len(word)), 2)}


def settled_by(paths, least, extended, k):
    """Which past pairs are forced after a specific valid continuation?"""
    assert all(a <= b for a, b in zip(least, extended))
    assert sum(extended) <= k
    if sum(extended) < k:
        return set()
    return {pair for pair, states in paths.items()
            if all(extended[s] == least[s] for s in states)}


def can_settle_together(required, paths, remaining, spare, edges):
    """Can a nonempty collection of past pairs ever be forced positive?"""
    assert required and spare >= 0
    if not required <= paths.keys():
        return False
    if spare == 0:
        return True
    protected = set().union(*(paths[pair] for pair in required))
    if any(x != y and x not in protected for x, y in edges):
        return True
    free_returns = {x for x, y in edges if
                    x == y and x not in protected and remaining[x] == 0}
    return len(free_returns) >= spare

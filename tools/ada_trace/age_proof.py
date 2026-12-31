"""Proof certificates for the edit table. No model transitions.

The generator can be replaced. Its answers are accepted only when a
message for every context and an equally large incompatible set agree.
The browser checks both directly and also checks the first divisions.
"""
from itertools import product

POSITIONS = tuple(range(4, 10))
LATE = tuple(range(1, 7))


def groups(values=POSITIONS):
    """Propose first divisions, once overlap of windows excludes sharing."""
    if not values:
        yield ()
        return
    a, *rest = values
    for after in groups(rest):
        yield ((a,),) + after
        for i, group in enumerate(after):
            if group[0] - a >= 3:
                yield ((a,) + group,) + after[:i] + after[i+1:]


def conflict(left, right):
    return any(a != b and min(a, b) >= 0 for a, b in zip(left, right))


def covers(full, part):
    return all(a == b or b < 0 for a, b in zip(full, part))


def vertices(word):
    while word:
        bit = word & -word
        yield bit.bit_length() - 1
        word ^= bit


def assign(graph):
    """Exhibit a division. Never infer minimality from a greedy choice."""
    batches = []
    taken = [set() for _ in graph]
    todo = set(range(len(graph)))
    while todo:
        item = max(todo, key=lambda i: (len(taken[i]), graph[i].bit_count(), -i))
        todo.remove(item)
        for j in range(len(batches)):
            if j not in taken[item]:
                break
        else:
            j = len(batches)
            batches.append([])
        batches[j].append(item)
        for other in vertices(graph[item]):
            taken[other].add(j)
    return batches


def separated(graph, target):
    """Find a set whose every two members demand incompatible answers."""
    def find(available, here):
        if len(here) == target:
            return here
        if len(here) + available.bit_count() < target:
            return None
        # Disjoint batches with no internal edge bound the size still possible.
        unseen = available
        pairs = []
        batch = 0
        while unseen:
            left = unseen
            batch += 1
            while left:
                i = max(vertices(left), key=lambda j: (graph[j] & unseen).bit_count())
                unseen ^= 1 << i
                left &= unseen & ~graph[i]
                pairs.append((i, batch))
        for i, limit in reversed(pairs):
            if len(here) + limit < target:
                break
            available ^= 1 << i
            got = find(available & graph[i], here + [i])
            if got:
                return got
        return None
    return find((1 << len(graph)) - 1, [])


def extend(graph, apart):
    """Try to extend a lower witness into an equally small encoding."""
    assigned = [1 << i for i in apart]

    def visit(left):
        if not left:
            return True
        def choices(i):
            return [j for j, group in enumerate(assigned) if not group & graph[i]]
        i = min(vertices(left), key=lambda j: (len(choices(j)), -graph[j].bit_count(), j))
        for slot in choices(i):
            assigned[slot] ^= 1 << i
            if visit(left ^ (1 << i)):
                return True
            assigned[slot] ^= 1 << i
        return False

    if not visit(((1 << len(graph)) - 1) ^ sum(assigned)):
        raise ValueError('The two bounds do not meet. No claim of exactness.')
    return [list(vertices(mask)) for mask in assigned]

def proof(rows, kept, division):
    # Each profile lists required E,L answers for each possible final l.
    # -1 is outside that input's domain and is never an outcome.
    contexts = {}
    for j, part in enumerate(division):
        for s in kept:
            profile = []
            for l in LATE:
                possible = {rows[s, e, l] for e in part if (s, e, l) in rows}
                if len(possible) > 1:
                    raise ValueError('This first message cannot meet both requirements.')
                profile.append(next(iter(possible), -1))
            contexts.setdefault(tuple(profile), [j, s])
    # A restriction can always reuse a message serving the full profile.
    profiles = sorted(a for a in contexts if not any(a != b and covers(b, a) for b in contexts))
    graph = [sum(1 << j for j, b in enumerate(profiles) if conflict(a, b)) for a in profiles]
    earlier = batches = assign(graph)
    apart = separated(graph, len(batches))
    if apart is None:
        apart = next(w for k in range(len(batches)-1, 0, -1) if (w := separated(graph, k)))
        batches = extend(graph, apart)
    def words(parts):
        code = []
        for batch in parts:
            record = tuple(max(profiles[i][j] for i in batch) for j in range(len(LATE)))
            if not all(covers(record, profiles[i]) for i in batch):
                raise ValueError('Combined messages change an answer.')
            code.append(''.join('.' if value < 0 else str(value) for value in record))
        if not all(any(covers(tuple(-1 if t == '.' else int(t) for t in w), a)
                       for w in code) for a in contexts):
            raise ValueError('Uncovered early context.')
        return code
    result = dict(first=division, messages=words(batches), apart=[contexts[profiles[i]] for i in apart])
    if earlier is not batches:
        result["earlier"] = words(earlier)
    return result


def certify(grid):
    rows = {(s, e, l): 2 * int(u) + int(v) for s, e, l, u, v, _ in grid}
    kept = sorted({s for s, e, l in rows})
    possible = {(s, e, l) for s, e, l in product(kept, POSITIONS, LATE) if 1 <= e-l <= 3}
    if len(kept) != 23 or len(rows) != len(grid) or set(rows) != possible:
        raise ValueError('Revisit the support of the archived age comparison.')
    return [proof(rows, kept, g) for g in sorted(groups(), key=lambda x: (len(x), x))]

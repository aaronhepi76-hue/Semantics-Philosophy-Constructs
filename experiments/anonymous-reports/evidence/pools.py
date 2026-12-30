"""Binary totals by kind, with identical or disjoint pools of eligible places."""
from collections import Counter, deque


class _Circulation:
    def __init__(self, n):
        self.balance = [0] * n
        self.source, self.sink = n, n + 1
        self.out = [[] for _ in range(n + 2)]
        self.to = []
        self.room = []

    def arc(self, u, v, low, high):
        # Begin at the lower bound. Edge e ^ 1 undoes a change along e.
        self.balance[u] -= low
        self.balance[v] += low
        return self._pair(u, v, high - low)

    def _pair(self, u, v, capacity):
        e = len(self.to)
        self.out[u].append(e)
        self.out[v].append(e + 1)
        self.to.extend((v, u))
        self.room.extend((capacity, 0))
        return e

    def feasible(self):
        needed = 0
        for u, b in enumerate(self.balance):
            if b > 0:
                self._pair(self.source, u, b)
                needed += b
            elif b < 0:
                self._pair(u, self.sink, -b)
        while needed:
            # Whole-unit augmentations, including paths that undo earlier choices.
            via = {self.source: None}
            queue = deque([self.source])
            while queue and self.sink not in via:
                for e in self.out[queue.popleft()]:
                    v = self.to[e]
                    if self.room[e] and v not in via:
                        via[v] = e
                        queue.append(v)
            if self.sink not in via:
                return False
            u = self.sink
            while u != self.source:
                e = via[u]
                self.room[e] -= 1
                self.room[e ^ 1] += 1
                u = self.to[e ^ 1]
            needed -= 1
        return True

    def values(self, places):
        # Is there a return path for the permitted change at each place?
        # Ignore the temporary terminals and retain separate parallel edges.
        reachable = {}
        for e in places:
            forward = self.room[e]  # unused unit means the covered bit is 1
            change = e if forward else e ^ 1
            start, goal = self.to[change], self.to[change ^ 1]
            if start not in reachable:
                seen = {start}
                todo = [start]
                while todo:
                    for j in self.out[todo.pop()]:
                        v = self.to[j]
                        if self.room[j] and v < self.source and v not in seen:
                            seen.add(v)
                            todo.append(v)
                reachable[start] = seen
            yield 3 if goal in reachable[start] else 1 << forward


def solve(signals, zeros, returns):
    """Return (origin masks per receipt, value masks per place), or None on conflict.

    Bit i names place i, starting at 0. The two value bits name 0 and 1.
    The masks are separate possibilities and need not be attainable together.
    """
    returns = tuple(returns)  # Both the count pass and the origin pass need them.
    sizes = Counter(signals)
    if sizes.keys() - zeros.keys():
        raise ValueError("missing total for a signal kind")
    if any(not 0 <= n <= sizes[k] for k, n in zeros.items()):
        return None
    unused = (1 << len(signals)) - 1
    counts = {}
    for mask, bit in returns:
        if not mask:
            return None
        if bit not in (0, 1) or mask < 0 or mask >> len(signals):
            raise ValueError("invalid pool or report")
        if mask not in counts:
            if mask & unused != mask:
                raise ValueError("distinct pools must be disjoint")
            unused ^= mask
            counts[mask] = [0, 0]
        counts[mask][bit] += 1
    if unused:
        counts[unused] = [0, 0]

    start, end = 0, 1
    kinds = {k: i for i, k in enumerate(sizes, 2)}
    pools = {m: i for i, m in enumerate(counts, 2 + len(kinds))}
    flow = _Circulation(2 + len(kinds) + len(pools))
    total = sum(zeros.values())
    flow.arc(end, start, total, total)
    for k, u in kinds.items():
        flow.arc(start, u, zeros[k], zeros[k])
    for mask, u in pools.items():
        z, o = counts[mask]
        if z + o > mask.bit_count():
            return None
        flow.arc(u, end, z, mask.bit_count() - o)
    places = []
    for i, k in enumerate(signals):
        pool = next(u for mask, u in pools.items() if mask & (1 << i))
        places.append(flow.arc(kinds[k], pool, 0, 1))
    if not flow.feasible():
        return None
    values = tuple(flow.values(places))
    eligible = tuple(sum(1 << i for i, v in enumerate(values) if v & (1 << b))
                     for b in (0, 1))
    return tuple(mask & eligible[b] for mask, b in returns), values

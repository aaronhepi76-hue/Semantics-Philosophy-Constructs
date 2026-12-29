"""Ordered contacts with no common sequence delivered to the recipient.

Each inlet name is private to one ordered stream. A report has a local
index (zero based). No address of an external event appears in the input.
Only broad marks enter the construction. Empty participation is permitted.
"""
from itertools import combinations, product
from math import prod


def _moves(words, state, steps):
    # A possible event advances a nonempty set of equal next marks.
    matching = {}
    for i, j in enumerate(state):
        if j < len(words[i]):
            matching.setdefault(words[i][j], []).append(i)
    for group in matching.values():
        for size in range(1, len(group)+1):
            for indices in combinations(group, size):
                yield sum(steps[i] for i in indices), indices


def _compute(records, cap, requested=None):
    """Possible partner sets on all paths with at most cap events.

    Keys (i,j,k) ask where report j from i could meet a report from k.
    A None element means that k need not have delivered a partner yet.
    None instead of a dictionary signals a conflict. An optional projection
    costs less on longer records. It retains the entire placement condition.
    """
    if type(cap) is not int or cap < 0:
        raise ValueError("expected a nonnegative integer cap")
    n = len(records)
    if any(len(w) > cap for w in records):
        return None
    widths = [len(w)+1 for w in records]
    steps = [prod(widths[i+1:]) for i in range(n)]
    count = prod(widths)
    beyond = cap + 1
    front = [beyond] * count
    rear = [beyond] * count
    moves = [()] * count
    front[0] = rear[-1] = 0
    # The rightmost counter changes fastest. Every edge points forward.
    for cell, state in enumerate(product(*(range(width) for width in widths))):
        length = front[cell] + 1
        if length > cap:
            continue
        # No suffix can fit if even one inlet still needs too many events.
        if any(widths[i] - pos - 1 > cap + 1 - length for i, pos in enumerate(state)):
            continue
        outgoing = []
        for offset, indices in _moves(records, state, steps):
            dest = cell + offset
            if length < front[dest]:
                front[dest] = length
            outgoing.append((dest, indices))
        moves[cell] = outgoing
    if front[-1] > cap:
        return None

    keep = {}
    for cell in range(count-2, -1, -1):
        for dest, indices in moves[cell]:
            if rear[dest] + 1 < rear[cell]:
                rear[cell] = rear[dest] + 1
            if front[cell] + 1 + rear[dest] > cap:
                continue
            for i in indices:
                j = (cell // steps[i]) % widths[i]
                if requested is not None and requested[:2] != (i, j):
                    continue
                for k in (range(n) if requested is None else (requested[2],)):
                    if i != k:
                        partner = (cell // steps[k]) % widths[k] if k in indices else None
                        keep.setdefault((i, j, k), set()).add(partner)
    assert rear[0] == front[-1]
    return {key: frozenset(values) for key, values in keep.items()}


def possible(records, cap):
    return _compute(tuple(records), cap)


def partners(records, cap, i, j, k):
    if i == k or not (0 <= i < len(records) and 0 <= k < len(records)
                      and 0 <= j < len(records[i])):
        raise ValueError("expected a delivered contact and another inlet")
    key = (i, j, k)
    result = _compute(tuple(records), cap, key)
    return None if result is None else result[key]


class Receiver:
    """A live receiver stores its own mark lists and all current projections.

    It can recompute joint restrictions from these lists. A collection of
    separate partner sets is not a list of independently selectable pairs.
    """

    def __init__(self, cap):
        self.cap = cap
        self.words = {}
        self.indices = {}
        self.links = possible((), cap)

    def take(self, inlet, mark):
        for item in (inlet, mark):
            if type(item) is not str or not item:
                raise ValueError("expected an inlet name and a mark")
        if self.links is None:
            return
        self.indices.setdefault(inlet, len(self.indices))
        self.words[inlet] = self.words.get(inlet, ()) + (mark,)
        self.links = possible(self.words.values(), self.cap)

    def on(self, inlet, j, other):
        if self.links is None:
            return None
        if (type(j) is not int or j < 0 or j >= len(self.words.get(inlet, ()))
                or inlet == other):
            raise ValueError("expected a delivered contact and another inlet")
        if other not in self.indices:
            return frozenset({None})
        return self.links[self.indices[inlet], j, self.indices[other]]

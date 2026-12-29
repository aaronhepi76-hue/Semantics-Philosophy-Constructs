"""Continuing the switch law from connection entries alone.

None as a column denotes any still unencountered site, with a distinct copy
available to each line. None as a retained bit or a reserve means the one
permitted omission in truthful-only service. The integer K is signed.

Only the frozen Table persists. No old input stream or assignment survives.
"""
from dataclasses import dataclass

from matching import costs

OPEN = ("open",)
CONFLICT = ("conflict",)
ABSENT = ("absent",)


def name(text):
    if type(text) is not str or not text:
        raise ValueError("expected a name")


def pack(d, alarms, k, required, free, bits, links):
    def ordered(row):
        return tuple(sorted(row.items(), key=lambda x: x[0] or ""))
    lines = tuple((i, bits[i], ordered(links[i])) for i in sorted(bits))
    return Table(d, alarms, k, tuple(sorted(required)), tuple(sorted(free.items())), lines)


@dataclass(frozen=True, slots=True)
class Table:
    # d and alarms are the service definition. K=None is conflict.
    d: int
    alarms: bool
    K: int | None
    required: tuple = ()
    free: tuple = ()
    lines: tuple = ()

    def fields(self):
        return None if self.K is None else (self.K, self.required, self.free, self.lines)

    def answer(self, line):
        name(line)
        if self.K is None:
            return CONFLICT
        for i, _, entries in self.lines:
            if line == i:
                if len(entries) == 1 and entries[0][0] is not None:
                    return ("fixed", entries[0][0])
                return OPEN
        return ABSENT

    def take(self, event):
        """One completed event enters. The remainder is discarded after updating."""
        if type(event) is not tuple or not event:
            raise ValueError("expected one event")
        operation = event[0] == "move" and len(event) == 2
        if not operation and not (event[0] == "read" and len(event) == 3
                                  and type(event[2]) is int and event[2] in (0, 1)):
            raise ValueError("expected a reversal or delivered bit")
        token = event[1]
        name(token)
        if self.K is None:
            return self
        k, required, free = self.K, set(self.required), dict(self.free)
        bits = {i: last for i, last, _ in self.lines}
        links = {i: dict(entries) for i, _, entries in self.lines}
        if operation:
            if token not in required and token not in free:
                for row in links.values():
                    if None in row:
                        row[token] = row[None]
                free[token] = 0
            if token in required:
                if any(row.get(token, 0) is None for row in links.values()):
                    # On every admissible continuation this site remains occupied
                    # by the same line and cannot charge any further allowance.
                    return self
                k += 1
            else:
                free[token] += 1
            for row in links.values():
                if token in row:
                    row[token] += 1
            # The split of a fresh column preserves its old fresh alternative.
            return pack(self.d, self.alarms, k, required, free, bits, links)

        value = event[2]
        if token not in bits:
            bits[token] = value
            links[token] = {**free, None: 0}
            # A new line can always use a new site at no cost. Each optional
            # site is free in some assignment. Therefore every entry is viable.
            return pack(self.d, self.alarms, k, required, free, bits, links)
        if bits[token] is None or bits[token] == value:
            return self
        bits[token] = value
        k -= 1
        links[token] = {j: max(s - 1, 0) for j, s in links[token].items()}
        return reduce_table(self.d, self.alarms, k, required, free, bits, links)

    def after(self, events):
        state = self
        for event in events:
            state = state.take(event)
        return state


def begin(d=0, alarms=True):
    if type(d) is not int or d < 0 or type(alarms) is not bool:
        raise ValueError("expected nonnegative allowance and a service choice")
    return Table(d, alarms, d)


def reduce_table(d, alarms, k, required, free, bits, links):
    """Only a changed bit on an old line can restrict the possibilities."""
    known = sorted(required | free.keys())
    rows = sorted(links)
    m = len(rows)
    columns = known + [None] * m

    def weight(i, j):
        if j not in links[i]:
            return None
        s = links[i][j]
        if s is None:
            return 0
        return s - free.get(j, 0)

    square = [[weight(i, j) for j in columns] for i in rows]
    spare = [None if j in required else 0 for j in columns]
    square.extend(spare.copy() for _ in known)
    minimum, pin = costs(square)
    if minimum is None or minimum > k:
        return Table(d, alarms, None)
    spent = minimum == k

    def feasible(x):
        return x is not None and x <= k

    # First measure every connection under the old, common bound.
    for r, i in enumerate(rows):
        links[i] = {j: links[i][j] for col, j in enumerate(columns)
                    if feasible(pin[r][col])}
    newly = [j for col, j in enumerate(known)
             if j in free and not any(feasible(row[col]) for row in pin[m:])]
    for j in newly:
        k += free.pop(j)
        required.add(j)
    if spent and not alarms:
        for i in rows:
            if bits[i] is not None and len(links[i]) == 1 and None not in links[i]:
                j, reserve = next(iter(links[i].items()))
                assert j in required
                k -= reserve
                links[i][j] = bits[i] = None
    return pack(d, alarms, k, required, free, bits, links)

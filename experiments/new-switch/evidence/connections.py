"""Open inventories. The receiver gets serial contacts, with no paired samples.

No table of sites or possible words is passed to the constructor. None in an
internal choice denotes a fresh unnamed site, never an actual control name.
"""
from collections import deque
from dataclasses import dataclass, field
from itertools import combinations, product


@dataclass(frozen=True)
class Result:
    kind: str
    site: str | None = None


ABSENT = Result("absent")
OPEN = Result("open")
CONFLICT = Result("conflict")


@dataclass(frozen=True)
class Starts:
    known: frozenset[str]
    elsewhere: bool

    def result(self):
        if self.elsewhere or len(self.known) > 1:
            return OPEN
        if not self.known:
            return CONFLICT
        return Result("fixed", next(iter(self.known)))


def _distinct(zero, remaining, used):
    """Can every remaining line have a different unused ordinary control?"""
    owner, placed = {}, {}
    for root in remaining:
        queue = deque([root])
        via = {}
        found = False
        while queue and not found:
            row = queue.popleft()
            for site in zero[row]:
                if site in used or site in via:
                    continue
                via[site] = row
                if site in owner:
                    queue.append(owner[site])
                    continue
                # Follow the displacements back from the newly free site.
                while site is not None:
                    row = via[site]
                    previous = placed.get(row)
                    owner[site] = row
                    placed[row] = site
                    site = previous
                found = True
                break
        if not found:
            return False
    return True


class Simultaneous:
    """Test all the lines together under a bound on unrecorded reversals."""

    def __init__(self, costs, budget):
        self.costs = costs
        self.budget = budget
        self.zero = {w: tuple(p for p, c in choices.items() if c == 0 and p is not None)
                     for w, choices in costs.items()}
        self.free = {w for w in costs if costs[w].get(None) == 0}
        self.extra = {w: tuple((p, c) for p, c in choices.items() if c > 0)
                      for w, choices in costs.items()}

    def possible(self, fixed=None):
        spare = self.budget
        blocked = set()
        pinned = None
        if fixed is not None:
            pinned, site = fixed
            spare -= self.costs[pinned][site]
            if site is not None:
                blocked.add(site)
        if spare < 0:
            return False
        needs = tuple(w for w in self.costs if w not in self.free and w != pinned)
        exceptions = tuple(w for w in needs if self.extra[w])
        # Choose any lines needing hidden reversals. Ordinary links are
        # completed by a matching. No possible assignment is preferred.
        for size in range(min(spare, len(exceptions)) + 1):
            for group in combinations(exceptions, size):
                for choices in product(*(self.extra[w] for w in group)):
                    if sum(c for _, c in choices) > spare:
                        continue
                    used = [p for p, _ in choices if p is not None]
                    if len(used) != len(set(used)) or blocked.intersection(used):
                        continue
                    rest = (w for w in needs if w not in group)
                    if _distinct(self.zero, rest, blocked.union(used)):
                        return True
        return False

    def publication(self):
        if not self.possible():
            return {w: Starts(frozenset(), False) for w in self.costs}
        result = {}
        for w, options in self.costs.items():
            possible = {p for p in options if self.possible((w, p))}
            result[w] = Starts(frozenset(possible - {None}), None in possible)
        return result


@dataclass
class _Line:
    bit: int
    changes: int = 0
    shortage: dict[str, int] = field(default_factory=dict)


class Receiver:
    """An update on every completed operation or arriving bit. No raw replay."""

    def __init__(self, budget=0):
        if type(budget) is not int or budget < 0:
            raise ValueError("expected a nonnegative hidden reversal bound")
        self.budget = budget
        self._count = {}
        self._lines = {}
        self._published = {}

    def _move(self, p):
        if p not in self._count:
            self._count[p] = 0
            for line in self._lines.values():
                # Before this first operation p had to meet every earlier
                # change without help from the recorded operations.
                if 0 < line.changes <= self.budget:
                    line.shortage[p] = line.changes
        self._count[p] += 1

    def _read(self, w, bit):
        if type(bit) is not int or bit not in (0, 1):
            raise ValueError("a reading is one bit")
        line = self._lines.setdefault(w, _Line(bit))
        if line.bit == bit:
            return
        line.bit = bit
        line.changes += 1
        if line.changes == 1:
            line.shortage = dict.fromkeys(self._count, 0)
        for p in tuple(line.shortage):
            needed = max(line.shortage[p], line.changes - self._count[p])
            if needed <= self.budget:
                line.shortage[p] = needed
            else:
                del line.shortage[p]

    def possibilities(self):
        """Detached record before combining lines, for checking the mechanism."""
        shortages = {}
        for w, line in self._lines.items():
            current = (line.shortage.copy() if line.changes
                       else dict.fromkeys(self._count, 0))
            if line.changes <= self.budget:
                current[None] = line.changes
            shortages[w] = current
        return shortages

    def receive(self, tag, name, *args):
        if type(name) is not str or not name:
            raise ValueError("expected a nonempty local name")
        if tag == "move" and not args:
            self._move(name)
        elif tag == "read" and len(args) == 1:
            self._read(name, args[0])
        else:
            raise ValueError("expected a completed operation or a delivered bit")
        self._published = Simultaneous(self.possibilities(), self.budget).publication()

    def hand_over(self, include_starts=False):
        if include_starts:
            return self._published.copy()
        return {w: result.result() for w, result in self._published.items()}

    def address(self, name):
        known = self._published.get(name)
        return ABSENT if known is None else known.result()

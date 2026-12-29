"""Physical sources for the two counting constructions in the shared cause paper.

Each generator yields (events, changes, flags). The latter two fields are the
choices used to build the word. Only events are input to a recipient.
"""

from collections import deque
from itertools import combinations, product


class _Source:
    """Sample at reset and immediately after a fixed number of turns per driver."""

    def __init__(self, sites, wiring, changes, d):
        self.line_at = {site: line for line, site in wiring.items()}
        assert len(self.line_at) == len(wiring)
        self.setting = dict.fromkeys(sites, 0)
        self.remaining = changes.copy()
        self.pending = {}
        self.allowance = d
        self.events = []
        for line, site in wiring.items():
            self.setting[site] = changes[line] % 2  # last sample will be low
            self.pending[line] = deque([self.setting[site]])

    def turn(self, site, hidden=False):
        if hidden:
            assert self.allowance > 0
            self.allowance -= 1
        else:
            self.events.append(("move", site))
        self.setting[site] ^= 1
        line = self.line_at.get(site)
        if line is not None and self.remaining[line]:
            self.pending[line].append(self.setting[site])
            self.remaining[line] -= 1

    def deliver(self, line):
        # A premature delivery fails here, even if a later turn could supply it.
        bit = self.pending[line].popleft()
        self.events.append(("read", "A", line, bit))

    def pair_round(self, sites, line, last, before):
        for site in sites:
            if site != last:
                self.turn(site)
        if before:
            self.deliver(line)
        self.turn(last)
        if not before:
            self.deliver(line)

    def finish(self):
        assert not any(self.remaining.values())
        assert not any(self.pending.values())
        return tuple(self.events)


def _allocations(m, total):
    """Weak compositions by the positions of m - 1 separators."""
    end = total + m - 1
    for cuts in combinations(range(end), m - 1):
        yield tuple(b - a - 1 for a, b in zip((-1,) + cuts, cuts + (end,)))


def large(m, p, d, U):
    """Give each line a distinct named driver. Spend U of d hidden turns."""
    if not (1 <= m <= p and 0 <= U <= d):
        raise ValueError("require 1 <= m <= p and 0 <= U <= d")
    lines = tuple("XYZ"[:m]) + tuple(f"X{i}" for i in range(4, m + 1))
    sites = tuple("PQ"[:p]) + tuple(f"P{i}" for i in range(3, p + 1))
    wiring = dict(zip(lines, sites))
    pairs = tuple(product(lines, sites))
    M = max(m * p, d + 1)
    for allocation in _allocations(m, U):
        y = dict(zip(lines, allocation))
        changes = {line: M + y[line] for line in lines}
        free = [(i, j) for i, j in pairs if y[i] == 0]
        for bits in product((False, True), repeat=len(free)):
            flags = dict.fromkeys(pairs, True)  # positive shortage implies T
            flags.update(zip(free, bits))
            source = _Source(sites, wiring, changes, d)
            for line in lines:
                if y[line]:
                    source.deliver(line)
                    for _ in range(y[line]):
                        source.turn(wiring[line], hidden=True)
                        source.deliver(line)
            for site in sites:
                source.turn(site)
            for line in lines:
                if not y[line]:
                    source.deliver(line)

            # Only the position of i's delivery relative to j's turn can
            # vary with its free bit. It always leads the other deliveries.
            for i, j in pairs:
                source.pair_round(sites, i, j, y[i] == 0 and flags[i, j])
                for line in lines:
                    if line != i:
                        source.deliver(line)
            for _ in range(M - len(pairs)):
                for site in sites:
                    source.turn(site)
                for line in lines:
                    source.deliver(line)
            yield source.finish(), changes.copy(), flags


def short(reverse=False):
    """Three lines and two controls. Reverse only the first round on request."""
    sites = ("P", "Q")
    first = sites[::-1] if reverse else sites
    wiring = {"X": "P", "Y": "Q", "Z": "unnamed"}
    changes = {"X": 2, "Y": 0, "Z": 0}
    for gaps in product(range(3), repeat=2):
        # A short row can select exactly the suffix after its sole delivery.
        gap = dict(zip(("Y", "Z"), gaps))
        for bits in product((False, True), repeat=2):
            flags = {(i, j): j in first[gap[i]:] for i in gap for j in sites}
            flags.update({("X", j): bit for j, bit in zip(sites, bits)})
            source = _Source(sites, wiring, changes, 0)
            for k in range(3):
                for line in gap:
                    if gap[line] == k:
                        source.deliver(line)
                if k < 2:
                    source.turn(first[k])
            source.deliver("X")
            for site in sites:
                source.pair_round(sites, "X", site, flags["X", site])
            yield source.finish(), changes.copy(), flags

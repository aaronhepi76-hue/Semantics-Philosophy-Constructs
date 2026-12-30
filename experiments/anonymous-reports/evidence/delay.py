"""Anonymous reports under a common delay law. All indices start at zero.

Tracker reacts as each report arrives. It has no list of old intervals.
intervals is the separate two-pass calculation for a supplied whole prefix.
"""
from dataclasses import dataclass


@dataclass
class Ticket:
    lower: int              # compared with later left ends
    destination: int        # supplied to the copy operation
    start: int | None = None


class Tracker:
    def __init__(self, n):
        if n <= 0:
            raise ValueError("positive number of earlier places required")
        self.n, self.p, self.last = n, -1, -1
        self.ends = (-1, -1)
        self.tickets = []
        self.installed = []
        self.copies = []
        self.conflict = False

    def _copy(self, j, now):
        source = self.tickets[j].destination
        self.installed[j] = source
        self.copies.append((now, j, source))

    def add(self, lo, hi):
        if lo <= hi and not (self.ends[0] <= lo <= hi < self.n and
                             self.ends[1] <= hi and lo >= 0):
            raise ValueError("expected advancing interval ends within bounds")
        self.ends = (lo, hi)
        k = len(self.installed)
        self.installed.append(None)
        self.p = max(self.p + 1, lo)
        if self.conflict or self.p > hi:
            self.conflict = True
            self.installed[:] = [None] * (k + 1)
            return
        for j, old in enumerate(self.tickets):
            if self.installed[j] is not None:
                continue
            if old.start is None and lo == old.lower + 1:
                old.start = k
            if old.start is not None and hi - old.lower == k - old.start + 1:
                self._copy(j, k)
        a = max(lo, self.last + 1)
        self.tickets.append(Ticket(a, a))
        if a == hi:
            self._copy(k, k)
        if self.p == hi:
            self.last = hi


def intervals(n, windows):
    """Return a bit per possible place for each receipt or None on conflict."""
    left = []
    previous, limit = -1, 0
    for lo, hi in windows:
        previous = max(previous + 1, lo)
        if previous > hi:
            return None
        left.append(max(lo, limit))
        if previous == hi:
            limit = hi + 1
    right = [None] * len(windows)
    following, limit = n, n - 1
    for j in reversed(range(len(windows))):
        lo, hi = windows[j]
        following = min(following - 1, hi)
        right[j] = min(hi, limit)
        if following == lo:
            limit = lo - 1
    return tuple((1 << (b + 1)) - (1 << a) for a, b in zip(left, right))

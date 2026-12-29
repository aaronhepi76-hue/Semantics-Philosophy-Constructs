"""Personal alphabets on ordered inlets. Intersections only at the source.

All indices start at zero. A None partner is possible absence in the delivered
record. Empty outcomes are conflict. No translation or target class on the
partner inlet is given. This calculation is pure and recomputes on request.
"""
from bisect import bisect_left
from collections import Counter
from itertools import combinations


def shape(word):
    labels = {}
    return tuple(labels.setdefault(c, len(labels)) for c in word)


def additions(g, named):
    """Old names are fixed. New names are allocated as first encountered."""
    if not g:
        yield ()
    else:
        for name in range(named + 1):
            for suffix in additions(g-1, max(named, name+1)):
                yield (name,) + suffix


def completions(reference, cap):
    """Generate all possible sources, giving no special status to any fit."""
    ref = shape(reference)
    gap = cap - len(ref)
    if gap < 0:
        return
    q = len(set(ref))
    seen = set()
    for unused in combinations(range(cap), gap):
        slots = set(unused)
        template = iter(ref)
        base = [None if i in slots else next(template) for i in range(cap)]
        for extra in additions(gap, q):
            for t, value in zip(unused, extra):
                base[t] = value
            word = shape(base)
            if word not in seen:
                seen.add(word)
                yield word


class Source:
    """A possible source. The local letters of no other inlet are remembered."""

    def __init__(self, word):
        self.word = word
        self.sites = tuple(tuple(i for i, x in enumerate(word) if x == colour)
                           for colour in range(len(set(word))))

    def interpretations(self, pattern):
        """All admissible renamings. Earliest fits test only feasibility."""
        sizes = Counter(pattern)
        m = len(self.sites)
        if len(pattern) > len(self.word) or len(sizes) > m:
            return
        # Each branch assigns a newly encountered local name to one
        # unused kind. All later uses of that name have to follow suit.
        stack = [(0, 0, ())]
        while stack:
            start, j, names = stack.pop()
            for pos in range(j, len(pattern)):
                if len(self.word) - start < len(pattern) - pos:
                    break
                c = pattern[pos]
                if c == len(names):
                    for name, slots in enumerate(self.sites):
                        if name in names:
                            continue
                        index = bisect_left(slots, start)
                        if len(slots) - index >= sizes[c]:
                            stack.append((slots[index]+1, pos+1, names+(name,)))
                    break
                slots = self.sites[names[c]]
                index = bisect_left(slots, start)
                if index == len(slots):
                    break
                start = slots[index] + 1
            else:
                yield tuple(names[c] for c in pattern)

    def fits(self, pattern):
        return next(self.interpretations(pattern), None) is not None

    def positions(self, pattern):
        """All possible report indices (or no report) at each location."""
        possible = [set() for _ in self.word]
        n = len(pattern)
        for local in self.interpretations(pattern):
            remaining = [0] * len(self.word)
            r = 0
            for t in range(len(self.word)-1, -1, -1):
                remaining[t] = r
                if r < n and self.word[t] == local[n-1-r]:
                    r += 1
            f = 0
            for t, value in enumerate(self.word):
                after = remaining[t]
                if f + after >= n:
                    possible[t].add(None)
                for j in range(max(0, n-1-after), min(n, f+1)):
                    if local[j] == value:
                        possible[t].add(j)
                if f < n and local[f] == value:
                    f += 1
        return possible


def supporting(records, cap, i, j, k):
    """Yield (source pattern, possible outcomes), never a guessed assignment."""
    if type(cap) is not int or cap < 0:
        raise ValueError("nonnegative integer cap required")
    if not (0 <= i < len(records) and 0 <= k < len(records) and
            i != k and 0 <= j < len(records[i])):
        raise ValueError("two distinct inlets and a designated report required")
    patterns = [shape(w) for w in records]
    reference = max(range(len(records)), key=lambda a: len(patterns[a]))
    others = sorted((a for a in range(len(records)) if a not in (i, k, reference)),
                    key=lambda a: -len(patterns[a]))
    # Reconstruct even placements of the reference if it participates.
    for word in completions(patterns[reference], cap):
        source = Source(word)
        if not all(source.fits(patterns[a]) for a in others):
            continue
        reads = source.positions(patterns[i])
        target = [t for t, options in enumerate(reads) if j in options]
        if not target:
            continue
        partner = source.positions(patterns[k])
        options = frozenset(x for t in target for x in partner[t])
        if options:
            yield word, options


def possible(records, cap, i, j, k):
    return frozenset(x for _, outcomes in supporting(records, cap, i, j, k)
                     for x in outcomes)


class Receiver:
    """Remember only the equality pattern and local recognition of repetition."""

    def __init__(self, cap):
        self.cap = cap
        self._inlets = {}
        self._names = {}
        self.records = []

    def take(self, pin, mark):
        if pin not in self._inlets:
            self._inlets[pin] = len(self.records)
            self.records.append([])
            self._names[pin] = {}
        names = self._names[pin]
        value = names.setdefault(mark, len(names))
        self.records[self._inlets[pin]].append(value)

    def partners(self, pin, j, other):
        if pin == other or pin not in self._inlets:
            raise ValueError("choose a received report and a different partner inlet")
        i = self._inlets[pin]
        if other in self._inlets:
            return possible(self.records, self.cap, i, j, self._inlets[other])
        return possible(self.records + [[]], self.cap, i, j, len(self.records))

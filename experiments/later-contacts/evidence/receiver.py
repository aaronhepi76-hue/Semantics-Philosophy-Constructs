"""Finite receiver for independent reports with separate local names.

Only a local end sees its rows. The continuing part receives projections.
The reader receives addresses. No history, time stamp or external label of
the right arrangement occurs in the read operation.

Unrestricted catalogues grow very quickly. This is a small exact construction.
"""
from dataclasses import dataclass, field
from itertools import combinations, permutations, product
from types import MappingProxyType

OPEN = "open"
CONFLICT = "conflict"
ABSENT = "absent"


def _natural(i):
    return type(i) is int and i >= 0


def _entry(i, n):
    if not _natural(i) or i >= n:
        raise ValueError("entry outside its local alphabet")


def _handle(label):
    if type(label) is not str or not label:
        raise ValueError("expected a nonempty handle")


def _cells(n, arities):
    """Canonical order of cells in a complete table."""
    return tuple((f, args) for f, r in enumerate(arities)
                 for args in product(range(n), repeat=r))


def _renamed(cells, table, p):
    moved = {(f, tuple(p[i] for i in args)): p[y]
             for (f, args), y in zip(cells, table, strict=True)}
    return tuple(moved[key] for key in cells)


@dataclass(frozen=True)
class Language:
    """n finite entries, operation arities, maximum simultaneous points.

    'forms' is a tuple of complete tables in canonical cell order. Omitting
    it admits all operations of these arities. Giving it explicitly supplies
    an additional restriction on the possible common structures.
    """
    n: int
    arities: tuple
    bound: int
    forms: tuple | None = field(default=None, repr=False)
    cells: tuple = field(init=False, repr=False, compare=False)

    def __post_init__(self):
        if not (_natural(self.n) and self.n and _natural(self.bound)):
            raise ValueError("expected positive size and nonnegative point bound")
        arities = tuple(self.arities)
        if not all(map(_natural, arities)):
            raise ValueError("expected nonnegative arities")
        cells = _cells(self.n, arities)
        forms = self.forms
        if forms is None:
            forms = product(range(self.n), repeat=len(cells))
        seen, types = set(), []
        for form in forms:
            form = tuple(form)
            if len(form) != len(cells):
                raise ValueError("wrong number of table cells")
            for x in form:
                _entry(x, self.n)
            if form not in seen:
                orbit = {_renamed(cells, form, p) for p in permutations(range(self.n))}
                types.append(min(orbit))
                seen.update(orbit)
        object.__setattr__(self, "cells", cells)
        object.__setattr__(self, "arities", arities)
        object.__setattr__(self, "forms", tuple(sorted(types)))

    @property
    def depth(self):
        return min(self.n - 1, self.bound + 1,
                   max((r + 1 for r in self.arities), default=0))

    def seal(self, rows):
        """Local operation. Keep only largest needed projections per type."""
        received = []
        for op, xs, y in rows:
            _entry(op, len(self.arities))
            xs = tuple(xs)
            if len(xs) != self.arities[op]:
                raise ValueError("wrong number of arguments")
            for i in (*xs, y):
                _entry(i, self.n)
            received.append((op, xs, y))
        scopes = tuple(combinations(range(self.n), self.depth))
        parts = []
        for form in self.forms:
            law = dict(zip(self.cells, form, strict=True))
            admissible = [p for p in permutations(range(self.n))
                          if all(law[f, tuple(p[x] for x in xs)] == p[y]
                                 for f, xs, y in received)]
            parts.append(tuple(frozenset(tuple(p[i] for i in scope) for p in admissible)
                               for scope in scopes))
        return Projection(self, tuple(parts))


@dataclass(frozen=True)
class Projection:
    """Produced by Language.seal. The language is common to all parts."""
    language: Language
    images: tuple = field(repr=False)

    def at(self, number, entries):
        """Images of a requested sorted tuple in one common type."""
        images = self.images[number]
        if not images[0]:
            return frozenset()
        n = self.language.n
        scopes = tuple(combinations(range(n), self.language.depth))
        if len(entries) <= self.language.depth:
            for scope, values in zip(scopes, images, strict=True):
                if set(entries).issubset(scope):
                    where = tuple(scope.index(i) for i in entries)
                    return frozenset(tuple(v[k] for k in where) for v in values)
        # Either the full bijection or all local atoms can be checked at
        # the retained order. No old row source participates in this step.
        return frozenset(tuple(p[i] for i in entries)
                         for p in permutations(range(n))
                         if all(tuple(p[i] for i in scope) in allowed
                                for scope, allowed in zip(scopes, images, strict=True)))


def _classes(pairs):
    """Group the ends of current equalities. Each pair spans two views."""
    links = {}
    for left, a, right, b in pairs:
        x, y = (left, a), (right, b)
        u, v = links.setdefault(x, x), links.setdefault(y, y)
        if u != v:
            for k in links:
                if links[k] == v:
                    links[k] = u
    return links


def _fits(groups):
    """Join the local images only at entries linked by the equalities."""
    groups = tuple(groups)
    partial = {frozenset()}
    known = set()
    for step, (keys, possibilities) in enumerate(groups):
        shared = tuple(i for i, key in enumerate(keys) if key in known)
        by_value = {}
        for values in possibilities:
            signature = tuple(values[i] for i in shared)
            by_value.setdefault(signature, []).append(values)
        expanded = set()
        for earlier in partial:
            old = dict(earlier)
            signature = tuple(old[keys[i]] for i in shared)
            if step + 1 == len(groups) and signature in by_value:
                return True
            for values in by_value.get(signature, ()):
                expanded.add(earlier.union(zip(keys, values, strict=True)))
        if not expanded:
            return False
        partial = expanded
        known.update(keys)
    return True


def directions(language, views, points):
    """Before any request, prepare one cell for every addressable act."""
    cache = {}

    def image(label, index, entries):
        key = label, index, entries
        if key not in cache:
            cache[key] = views[label].at(index, entries)
        return cache[key]

    live = tuple(t for t in range(len(language.forms))
                 if all(image(label, t, ()) for label in views))

    def possible(trial):
        links = _classes((*points, trial))
        touched = []
        for label in views:
            entries = tuple(sorted(i for who, i in links if who == label))
            if entries:
                keys = tuple(links[label, i] for i in entries)
                if len(set(keys)) < len(keys):
                    return False   # different local names may not coincide
                touched.append((label, entries, keys))
        return any(_fits((keys, image(label, t, entries))
                         for label, entries, keys in touched) for t in live)

    result = {}
    for left, right in permutations(views, 2):
        for i in range(language.n):
            values = [j for j in range(language.n) if possible((left, i, right, j))]
            result[left, i, right] = (CONFLICT if not values else
                                      values[0] if len(values) == 1 else OPEN)
    return result


class Receiver:
    """Only sealed projections and current points survive between changes."""

    def __init__(self, language):
        self.language = language
        self._views = {}
        self._points = {}

    @property
    def handles(self):
        return tuple(self._views)

    @property
    def points(self):
        return MappingProxyType(self._points.copy())

    def publish(self):
        return directions(self.language, self._views, tuple(self._points.values()))

    def add(self, handle, report):
        _handle(handle)
        if handle in self._views:
            raise ValueError("already present")
        if not isinstance(report, Projection) or report.language != self.language:
            raise ValueError("incompatible local language or point bound")
        self._views[handle] = report
        return self.publish()

    def drop(self, handle):
        if handle not in self._views:
            raise ValueError("unknown view")
        del self._views[handle]
        self._points = {k: p for k, p in self._points.items()
                        if handle != p[0] and handle != p[2]}
        return self.publish()

    def point(self, label, left, i, right, j):
        _handle(label)
        if label in self._points or len(self._points) >= self.language.bound:
            raise ValueError("point occupied or capacity reached")
        if left == right or left not in self._views or right not in self._views:
            raise ValueError("need two different present views")
        for x in i, j:
            _entry(x, self.language.n)
        self._points[label] = left, i, right, j
        return self.publish()

    def release(self, label):
        if label not in self._points:
            raise ValueError("unknown point")
        del self._points[label]
        return self.publish()


class Reader:
    """A new delivery replaces the cells. An absent delivery changes nothing."""

    def __init__(self):
        self._cells = {}

    def install(self, delivery):
        self._cells = dict(delivery)

    def direct(self, source, i, destination):
        return self._cells.get((source, i, destination), ABSENT)

    def expose(self, source, i, destination, field):
        j = self.direct(source, i, destination)
        return (j, field[j]) if type(j) is int else (j, None)

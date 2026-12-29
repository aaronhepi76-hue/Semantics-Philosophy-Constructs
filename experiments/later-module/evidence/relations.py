"""Finite assignments with alternative ways of suspending earlier conditions.

A bit stands for one earlier condition. The parser and the operations of any
later module play no part in constructing this representation.
"""
from collections import defaultdict
from dataclasses import dataclass


def smallest(masks):
    chosen = []
    for mask in sorted(set(masks)):
        if mask < 0:
            raise ValueError('Masks are nonnegative')
        # Every proper submask is a smaller integer, so has already been seen.
        if not any(old & mask == old for old in chosen):
            chosen.append(mask)
    return tuple(chosen)


@dataclass(frozen=True, slots=True)
class Table:
    columns: tuple
    rows: tuple

    @classmethod
    def make(cls, columns, entries):
        columns = tuple(columns)
        if len(set(columns)) != len(columns):
            raise ValueError('Repeated column')
        by_value = defaultdict(list)
        for values, mask in entries:
            if len(values) != len(columns):
                raise ValueError('Wrong number of values')
            by_value[tuple(values)].append(mask)
        return cls(columns, tuple((v, smallest(m)) for v, m in sorted(by_value.items())))

    def possible(self, off=0):
        if off < 0:
            raise ValueError('A suspension mask cannot be negative')
        return tuple(v for v, ways in self.rows if any(w & off == w for w in ways))

    def project(self, columns):
        keep = tuple(self.columns.index(name) for name in columns)
        return Table.make(columns, ((tuple(row[i] for i in keep), m)
                                    for row, ways in self.rows for m in ways))

    def join(self, other):
        common = tuple(c for c in other.columns if c in self.columns)
        extra = tuple(c for c in other.columns if c not in self.columns)
        left = tuple(self.columns.index(c) for c in common)
        right = tuple(other.columns.index(c) for c in common)
        added = tuple(other.columns.index(c) for c in extra)
        index = defaultdict(list)
        for b, masks in other.rows:
            key = tuple(b[i] for i in right)
            index[key].append((tuple(b[i] for i in added), masks))

        def entries():
            for a, masks in self.rows:
                key = tuple(a[i] for i in left)
                for tail, ways in index.get(key, ()):
                    for u in masks:
                        for v in ways:
                            yield a + tail, u | v

        return Table.make(self.columns + extra, entries())

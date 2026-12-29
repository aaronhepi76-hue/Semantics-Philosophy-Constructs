"""Small-cap examiner by enumeration of source partitions and subsequences."""

from functools import lru_cache
from itertools import combinations


def patterns(n):
    """Yield each length-n equality pattern once, in order of first naming."""
    if n < 0:
        raise ValueError("negative length")

    def extend(prefix, fresh):
        if len(prefix) == n:
            yield prefix
            return
        for mark in range(fresh + 1):
            yield from extend(prefix + (mark,), max(fresh, mark + 1))

    yield from extend((), 0)


def _pattern(marks):
    names = {}
    return tuple(names.setdefault(mark, len(names)) for mark in marks)


@lru_cache(maxsize=16)
def _placements(cap, length):
    # Entirely missed events can pad any shorter history to exactly cap.
    # Index every strict placement by its local pattern and its full source.
    index = {}
    choices = tuple(combinations(range(cap), length))
    for source in patterns(cap):
        for places in choices:
            local = _pattern(source[p] for p in places)
            index.setdefault(local, {}).setdefault(source, []).append(places)
    return index


def possible(records, cap, i, j, k):
    """Partners on inlet k of report j on i. All indices start at zero.

    None represents a missed partner. An empty frozenset means conflict.
    Marks must be hashable and are compared only within their own record.
    """
    if cap < 0:
        raise ValueError("negative cap")
    if not (0 <= i < len(records) and 0 <= k < len(records)
            and 0 <= j < len(records[i])):
        raise IndexError("invalid inlet or report")
    if any(len(record) > cap for record in records):
        return frozenset()

    tables = [_placements(cap, len(r))[_pattern(r)] for r in records]
    sources = set(tables[i])
    for table in tables:
        sources.intersection_update(table)

    if i == k:
        return frozenset({j}) if sources else frozenset()
    partners = set()
    for source in sources:
        # Separate inlets can choose independent placements even when their
        # local patterns coincide. No placement can be shared across sources.
        for origin in tables[i][source]:
            event = origin[j]
            for target in tables[k][source]:
                partners.add(target.index(event) if event in target else None)
    return frozenset(partners)


if __name__ == "__main__":
    for n, bell in enumerate((1, 1, 2, 5, 15, 52, 203, 877, 4140)):
        cases = tuple(patterns(n))
        assert len(cases) == len(set(cases)) == bell
        assert all(len(p) == n and _pattern(p) == p for p in cases)
    assert possible(("", "a"), 0, 1, 0, 0) == frozenset()
    assert possible(("", "a"), 1, 1, 0, 0) == {None}
    assert possible(("aa", "ab"), 2, 1, 0, 0) == frozenset()
    assert possible(("aa", "bb"), 3, 1, 0, 0) == {0, 1, None}
    assert possible(("abc", "cab"), 3, 1, 1, 0) == {1}
    assert possible(("ab",), 3, 0, 1, 0) == {1}
    for c, answer in (("010", {1, None}), ("011", {0, 1, None})):
        assert possible(("00", "01", c, "001", "012"), 4, 1, 1, 0) == answer
    for c, answer in (("uuuvv", {1}), ("vvuuu", {4})):
        assert possible(("dadeae", "xxtyy", c), 7, 1, 2, 0) == answer
    for c, answer in (("vuvvuv", {3}), ("vuvuvv", {6})):
        assert possible(("tstasta", "pqqwq", c), 8, 1, 3, 0) == answer
    print("Source and placement checks passed through cap 8.")

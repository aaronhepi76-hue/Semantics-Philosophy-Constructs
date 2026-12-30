"""Examine the interval claims by assigning each receipt a distinct place.

Places start at zero. No assignment, projection or choice of future depends
on the device under test.
"""
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, factorial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from delay import Tracker, intervals


def extend(rows, window):
    lo, hi = window
    return {row + (i,) for row in rows for i in range(lo, hi + 1) if i not in row}


def assignments(windows):
    rows = {()}
    for window in windows:
        rows = extend(rows, window)
    return rows


def possibilities(rows):
    """One bit per witnessed place, independently for each receipt."""
    return tuple(sum(1 << i for i in set(column)) for column in zip(*rows))


def least(mask):
    return (mask & -mask).bit_length() - 1


def inspect(n, windows, rows, previous=None):
    """Replay to this prefix, with no access to a later report."""
    expected = possibilities(rows) if rows else None
    assert intervals(n, windows) == expected, (n, windows, expected)
    device = Tracker(n)
    for lo, hi in windows:
        device.add(lo, hi)
    assert device.conflict == (not rows), (n, windows)
    if not rows:
        return None

    lower = [least(mask) for mask in expected]
    sole = [least(mask) if mask.bit_count() == 1 else None for mask in expected]
    assert device.installed == sole, (n, windows, sole)
    if windows and previous is not None:
        # A new copy exactly once on the first prefix with a single place.
        new = [(t, site) for t, site in enumerate(sole) if site is not None and
               (t == len(previous) or previous[t].bit_count() > 1)]
        copied = [(t, site) for k, t, site in device.copies if k == len(windows) - 1]
        assert sorted(copied) == new, (n, windows, new, copied)
        assert len(device.copies) == len(sole) - sole.count(None)
    assert [t.lower for t in device.tickets] == lower, (n, windows, lower)
    assert [t.destination for t in device.tickets] == lower, (n, windows, lower)
    for start, mask in zip(lower, expected):
        assert mask == (1 << mask.bit_length()) - (1 << start), (n, windows, mask)
    if windows:
        # The smallest last place after sorting a whole assignment.
        assert device.p == min(map(max, rows)), (n, windows)
        assert expected[-1].bit_length() - 1 == windows[-1][1], (n, windows)
    return expected


class Futures:
    """Two intersections and a union over feasible records including stopping."""

    def __init__(self, rows, masks):
        self.joint = rows.copy()
        self.common = list(masks)
        self.ever_sole = [0] * len(masks)

    def include(self, rows, masks):
        m = len(self.common)
        # Project *each record* first. Projecting a child intersection
        # instead could require an unwarranted agreement on receipt m+1.
        self.joint.intersection_update(row[:m] for row in rows)
        for j in range(m):
            self.common[j] &= masks[j]
            if masks[j].bit_count() == 1:
                self.ever_sole[j] |= masks[j]

    def check(self, n, windows, rows, cut):
        retained = {row for row in rows if all(i <= cut for i in row)}
        assert retained and retained == self.joint, (n, windows, cut)
        shortened = tuple((lo, min(cut, hi)) for lo, hi in windows)
        after = intervals(n, shortened)
        assert after == possibilities(retained) == tuple(self.common), (n, windows, cut)
        assert self.ever_sole == [mask if mask.bit_count() == 1 else 0 for mask in after]
        return retained


def advancing(n):
    count = Counter()
    lengths = Counter()
    # For fixed n, group records by the common minimum width required,
    # number of reports, target rank and raw interval of that target.
    forced = defaultdict(set)

    def visit(windows, rows, previous, ancestors):
        m = len(windows)
        lengths[m] += 1
        count["records"] += 1
        masks = inspect(n, windows, rows, previous)
        if rows:
            count["feasible"] += 1
            count["assignments"] += len(rows)
            for old, new in zip(previous, masks):
                assert old & new == new and least(old) == least(new), (n, windows)
            if m:
                minimum = min(hi - lo + 1 for lo, hi in windows)
                for t, mask in enumerate(masks):
                    if mask.bit_count() == 1:
                        for k in range(2, minimum + 1):
                            forced[k, m, t, windows[t]].add(least(mask))
                future = Futures(rows, masks)
                ancestors += (future,)
                for earlier in ancestors:
                    earlier.include(rows, masks)
        elif previous is not None:
            count["first_conflicts"] += 1

        # Continue through failed prefixes too. Neither end may decrease.
        if m < n + 1:
            left, right = windows[-1] if m else (0, 0)
            for lo in range(left, n):
                for hi in range(max(lo, right), n):
                    child = (lo, hi)
                    visit(windows + (child,), extend(rows, child), masks, ancestors)

        if m and rows:
            p = min(map(max, rows))
            retained = future.check(n, windows, rows, p)
            witness = rows
            for i in range(p + 1, n):
                witness = extend(witness, (i, n - 1))
            assert {row[:m] for row in witness} == retained, (n, windows, p)
            count["cuts"] += 1
            a = least(masks[-1])
            assert future.common[-1] == (1 << (p + 1)) - (1 << a), (n, windows)
            assert future.ever_sole[-1] == (1 << a if a == p else 0), (n, windows)
            if masks[-1].bit_count() == 1:
                count["settled_at_entry"] += 1
            elif future.ever_sole[-1]:
                count["can_settle_later"] += 1
            else:
                count["never_settles"] += 1

    visit((), {()}, (), ())
    # Count ordered pairs of noncrossing weakly increasing endpoint lists.
    for m in range(n + 2):
        assert lengths[m] == comb(n + m - 1, m) * comb(n + m, m) // (m + 1)
    reversals = Counter()
    for (k, m, t, target), sites in forced.items():
        if len(sites) > 1:
            assert t >= k and m - t - 1 >= k and n > m, (n, k, m, t, target, sites)
            reversals[k, m] += 1
    assert set(reversals) == ({(2, 5)} if n == 6 else set()), (n, reversals)
    return dict(places=n, records=count["records"], feasible=count["feasible"],
                assignments=count["assignments"], first_conflicts=count["first_conflicts"],
                cuts=count["cuts"], settled_at_entry=count["settled_at_entry"],
                can_settle_later=count["can_settle_later"],
                never_settles=count["never_settles"], reversal_groups=sum(reversals.values()))


def eligible(early, times, low, high):
    windows = []
    for tick in times:
        sites = [i for i, start in enumerate(early) if low <= tick - start <= high]
        assert sites and sites == list(range(sites[0], sites[-1] + 1))
        windows.append((sites[0], sites[-1]))
    return tuple(windows)


def attainment(k):
    n = 2 * k + 2
    early = tuple(i * k for i in range(n))
    low = early[-1] + 1
    high = low + k * k - 1

    def block(start):
        first = low + (start + k - 1) * k
        return tuple(range(first, first + k))

    results = []
    middle = block(k)[0]
    for shift in (0, 1):
        times = block(shift) + (middle,) + block(k + 1 + shift)
        assert all(x < y for x, y in zip(times, times[1:]))
        windows = eligible(early, times, low, high)
        assert windows == tuple((i, i + k - 1) for i in
                                (shift,) * k + (k,) + (k + 1 + shift,) * k)
        first = None
        for m in range(1, len(times) + 1):
            prefix = windows[:m]
            rows = assignments(prefix)
            masks = inspect(n, prefix, rows)
            if m > k and masks[k].bit_count() == 1 and first is None:
                first = m
        assert len(rows) == factorial(k) ** 2 and masks[k] == 1 << (k + shift)
        results.append(dict(sole_place=least(masks[k]), settled_at_receipt=first))
    return dict(k=k, places=n, receipts=2 * k + 1, target_tick=middle,
                assignments_per_record=len(rows), records=results)


def physical(early):
    """Every subset of legal ticks with one report at most per tick.

    There are no feasible longer schedules than n. A prefix includes every
    silent tick through 'now'. A future can start only strictly after now.
    """
    n = len(early)
    end = early[-1] + 7
    schedules = {}
    for m in range(n + 1):
        for times in combinations(range(early[0] + 4, end + 1), m):
            windows = eligible(early, times, 4, 7)
            rows = assignments(windows)
            if rows:
                schedules[times] = (windows, rows, inspect(n, windows, rows))

    count = Counter()
    for times, (windows, rows, masks) in schedules.items():
        m = len(times)
        p = min(map(max, rows)) if m else -1
        for now in range(times[-1] if m else early[-1], end + 1):
            future = Futures(rows, masks)
            for other, (_, later, choices) in schedules.items():
                if other[:m] == times and (len(other) == m or other[m] > now):
                    future.include(later, choices)
                    count["continuations"] += 1
            instant = bool(m and now == times[-1])
            expired = sum(start + 7 <= now for start in early)
            cut = p if instant else max(p, expired - 1)
            retained = future.check(n, windows, rows, cut)
            expiry = tuple(start + 7 for start in early[cut + 1:])
            assert all(t > now for t in expiry)
            witness = schedules[times + expiry][1]
            assert {row[:m] for row in witness} == retained, (early, times, now)
            count["prefixes"] += 1
            if m and not instant:
                count["silent_after_receipt"] += 1
            if n == 2 and times == (6,):
                assert masks == (3,) and future.common == ([1] if now < 9 else [3])
            if n == 3 and times == (6, 8) and instant:
                assert masks == (3, 6) and future.common == [1, 2]
    return dict(earlier_ticks=early, feasible_schedules=len(schedules), **count)


def run():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    empty = [((1, 0),), ((0, 1), (2, 1)), ((0, 1), (2, 1), (2, 2))]
    for windows in empty:
        assert inspect(3, windows, assignments(windows)) is None
    return dict(empty_list_conflicts=len(empty), advancing=[advancing(n) for n in range(1, 7)],
                reversals=[attainment(k) for k in (2, 3, 4)],
                physical=[physical(early) for early in ((0, 2), (0, 2, 3))])


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

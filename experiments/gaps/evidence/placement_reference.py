"""Exact replays of agenda/gaps/spacing.md and its limits.

The examiner chooses the histories, remaining weights, targets and interruptions.
The sites only respond to the preceding pulses and the current table. A wrong
tie, physical entry, last mask or later pulse would refute the corresponding
prediction. Agreement with strengths held fixed and writes rescaled leaves
the physical interpretation open. These finite schedules allow simultaneous
ordered frames and do not test a dimension bound over real displacements.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from math import prod

if not __debug__:
    raise RuntimeError("Replay requires assertions enabled")


def edge(i, j):
    return (i, j) if i < j else (j, i)


class Field:
    """Site numbers start at 1. Omitted intensities are low."""

    def __init__(self, n):
        self.sites = tuple(range(1, n + 1))
        self.q = dict.fromkeys(combinations(self.sites, 2), F(0))
        self.p = ()

    def copy(self):
        other = Field(len(self.sites))
        other.q, other.p = self.q.copy(), self.p
        return other

    def gap(self, factor):
        assert 0 < factor <= 1
        self.q = {e: factor * v for e, v in self.q.items()}

    def drive(self, i, blocked=()):
        # Compare each uncued neighbour with each cued one. Blocking is
        # local to the sole intermediate site and never edits prior pulses.
        on = [j for j in self.p if j != i and j not in blocked]
        off = [j for j in self.sites if j != i and j not in on]
        total = sum((self.q[edge(i, u)] - self.q[edge(i, v)]
                     for u in off for v in on), F(0))
        return total / (len(self.sites) - 1)

    def frame(self, high=(), middle=None, *, blocked=(), unit=F(1)):
        assert middle not in high
        if middle is not None and self.drive(middle, blocked) > 0:
            high = tuple(sorted((*high, middle)))
        self.p = high
        if len(high) > 1:
            amount = unit / (len(high) - 1)
            for e in combinations(high, 2):
                self.q[e] += amount
        return self.p


def place(start, C, schedule):
    """Run (remaining weight, high sites) in order, including endpoint ties."""
    assert 0 < C < 1
    weights = [w for w, _ in schedule]
    factors = [a / b for a, b in zip([C] + weights, weights + [F(1)])]
    assert all(0 < g <= 1 for g in factors) and prod(factors) == C
    suffix = F(1)
    for w, g in zip(reversed(weights), reversed(factors)):
        suffix *= g
        assert suffix == w

    out = start.copy()
    # Independently sum absolute contributions, without dividing out offsets.
    expected = {e: C * v for e, v in start.q.items()}
    for (w, high), g in zip(schedule, factors):
        if g != 1:
            out.gap(g)
        assert high == tuple(sorted(set(high))) and set(high) <= set(out.sites)
        observed = out.frame(high)
        assert observed == high
        for e in combinations(high, 2):
            expected[e] += w / (len(high) - 1)
    out.gap(factors[-1])
    assert out.p == (schedule[-1][1] if schedule else start.p)
    assert out.q == expected and min(out.q.values()) >= 0
    return out


def moving():
    C = F(1, 4)
    # If the earlier histories have already been reduced by 1/4, the two
    # tie weights move from 1/2 and 3/4 to 7/8 and 15/16.
    rows = []
    for prior, left, right in [(F(1), F(1, 2), F(3, 4)),
                               (F(1, 4), F(7, 8), F(15, 16))]:
        tiny = F(1, 10**30)
        for w in (C, left - tiny, left, left + tiny, (left + right) / 2,
                  right - tiny, right, right + tiny, F(1)):
            pair = []
            for count in (1, 2):
                start = Field(3)
                start.frame((1, 2) if count == 2 else ())
                start.frame((1, 2))
                start.frame()
                start.gap(prior)
                actual = place(start, C, [(w, (1, 2))])
                # First read without preparing 3. One extra 23 ties at 3.
                x = C * prior * count + w - 1
                for writes in (0, 1):
                    bare = actual.copy()
                    for _ in range(writes):
                        bare.frame((2, 3))
                    bare.frame((1, 3))
                    assert bare.drive(1) == x / 2
                    direct = bare.frame(middle=1)
                    assert bool(direct) == (x > 0)
                    assert bare.drive(3) == F((writes - 1) * bool(direct), 2)
                    assert bare.frame(middle=3) == ()
                # Alternative account without decay from the interval start.
                held = start.copy()
                held.frame((1, 2), unit=w / C)
                assert actual.p == held.p == (1, 2)
                for high in [(2, 3), (2, 3), (1, 3)]:
                    actual.frame(high)
                    held.frame(high, unit=1 / C)
                    assert actual.q == {e: C * v for e, v in held.q.items()}
                assert actual.drive(1) == x / 2 == C * held.drive(1)
                sent = actual.frame(middle=1)
                assert sent == direct == held.frame(middle=1)
                assert bool(sent) == (w > (right if count == 1 else left))
                assert actual.q[2, 3] - actual.q[1, 3] == 1
                assert actual.drive(3) == F(bool(sent), 2) == C * held.drive(3)
                # Matched copies, same pulse at 1, interrupt only its arrival at 3.
                receipts = [actual.copy().frame(middle=3, blocked=b)
                            for b in ((), (1,), ())]
                assert receipts == [held.frame(middle=3), (), receipts[0]]
                assert receipts[0] == ((3,) if sent else ())
                pair.append(int(bool(receipts[0])))
            label = {left - tiny: f"{left}-e", left + tiny: f"{left}+e",
                     right - tiny: f"{right}-e", right + tiny: f"{right}+e"}.get(w, str(w))
            rows.append([str(prior), label, pair])
    return rows


def histories(n):
    """Fractional nonuniform histories differing only at edge 12."""
    copies = []
    for extra in ((), (1, 2)):
        s = Field(n)
        for high in [(1, 3), (1, 2, n), (2, n), extra, ()]:
            s.frame(high)
        s.gap(F(2, 7))
        copies.append(s)
    return copies


def one_instant(starts, C, cue):
    """Use repeated 12 and 13 for opposite shifts on this particular cue."""
    d = len(starts[0].sites) - 1
    a = len(cue)
    assert 3 in cue and 2 not in cue and 1 not in cue and 0 < a < d
    x, y = [C * (a * sum(v for e, v in s.q.items() if 1 in e)
                 - d * sum(s.q[1, j] for j in cue)) for s in starts]
    assert x < y
    k = 1
    while True:
        ell = max(1, (C * a * k + y) // (d - a) + 1)
        lo = (ell * (d - a) - y) / (a * k)
        hi = (ell * (d - a) - x) / (a * k)
        if C < lo < hi < 1:
            break
        k += 1
    for w, expected in [(lo, [False, False]), ((lo + hi) / 2, [False, True]),
                        (hi, [False, True]), ((hi + 1) / 2, [True, True])]:
        plan = [(w, (1, 2))] * k + [(F(1), (1, 3))] * ell
        bits = []
        for s, val in zip(starts, (x, y)):
            out = place(s, C, plan)
            out.frame(cue)
            assert d * out.drive(1) == val + a * k * w - (d - a) * ell
            bits.append(bool(out.frame(middle=1)))
        assert bits == expected
    return [a, k, ell, str(lo), str(hi)]


def translate(start, C, shift, last):
    """Prepare the common forced schedule for any rational displacement."""
    residual = {e: v - (F(1, len(last) - 1) if set(e) <= set(last) else 0)
                for e, v in shift.items()}
    base = min(residual.values())
    common = -base
    plan = []
    for e, delta in residual.items():
        v = delta - base
        if v:
            k = v // (1 - C) + 1
            w = 1 - v / k
            assert C < w < 1
            plan.extend((w, other) for other in start.q if other != e
                        for _ in range(k))
            plan.extend([(F(1), e)] * k)
            common += k - v
    plan.sort(key=lambda p: p[0])
    plan.append((F(1), last))
    instants = len({w for w, _ in plan if C < w < 1})
    assert instants <= len(start.q) - 1
    return plan, common, instants


def target(s):
    """The fixed test only reads site 3 on 2, with no view of the prefix."""
    s.frame((2,))
    return int(3 in s.frame(middle=3))


def placements(n, C):
    starts = histories(n)
    first = starts[0]
    mask = (1, *range(3, n + 1))
    # Last mask includes a writing group. Its neighbours at 1 omit site 2.
    cancel = {e: -C * v for e, v in first.q.items()}
    signed = {e: F(2 * j - len(first.q), 31) for j, e in enumerate(first.q)}
    constant = dict.fromkeys(first.q, F(-1, 3))
    cases = []
    for shift, last in [(cancel, mask), (signed, ()), (signed, (2,)),
                        (constant, first.sites)]:
        plan, offset, times = translate(first, C, shift, last)
        ends = [place(s, C, plan) for s in starts]
        for s, end in zip(starts, ends):
            assert end.p == last
            assert {end.q[e] - C * v - shift[e] for e, v in s.q.items()} == {offset}
        cases.append([list(last), len(plan), times, str(offset)])
        if shift is cancel:
            assert set(ends[0].q.values()) == {offset}
            assert [s.drive(1) for s in ends] == [0, C * F(2 * (n - 2), 7 * (n - 1))]
            controls = [s.copy() for s in ends]
            for s in controls:
                s.frame((3,))
            forced = [target(s) for s in controls]
            assert forced == [0, 0]
            routed = [s.copy() for s in ends]
            groups = [s.frame((3,), middle=1) for s in routed]
            assert groups == [(3,), (1, 3)]
            for j, s in enumerate(routed):
                assert s.q == {e: v + j * (e == (1, 3)) for e, v in ends[j].q.items()}
            conditional = [target(s) for s in routed]
            assert conditional == [0, 1]

    # Physically distinct, uniform offset, common clear mask. Repeat the
    # same test and conditional prefix under a nonuniform translation.
    peer = first.copy()
    peer.frame(peer.sites)
    peer.frame()
    plan, _, _ = translate(first, C, signed, mask)
    left, right = [place(s, C, plan) for s in (first, peer)]
    assert {right.q[e] - left.q[e] for e in left.q} == {C / (n - 1)}
    assert left.frame((3,), middle=1) == right.frame((3,), middle=1)
    assert target(left) == target(right)
    windows = [one_instant(starts, C, tuple(range(3, 3 + a)))
               for a in range(1, n - 1)]
    return dict(n=n, C=str(C), placements=cases, windows=windows,
                test3=dict(forced=forced, conditional=conditional))


if __name__ == "__main__":
    results = [placements(n, C) for n, C in
               [(3, F(1, 4)), (4, F(3, 5)), (5, F(5, 7)), (6, F(99, 100))]]
    print(json.dumps({"moving_prior_weight_receipts": moving(), "e": "1e-30",
                      "placement_columns": ["last", "frames", "interior", "offset"],
                      "window_columns": ["cue_size", "pairs12", "pairs13", "lo", "hi"],
                      "runs": results}, separators=(",", ":")))

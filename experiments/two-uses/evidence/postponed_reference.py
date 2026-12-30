"""Independent ordinary share calculation for m recipients, S and C.

The examiner fixes every contact, including opportunities to use one receipt
many times. The only changing field data are strengths and the last pulses.
Check the proposed count only AFTER executing a cycle. A single different
input, pulse, write or boundary count would defeat its predicted path.
Equal totals and unequal later pulses would defeat a totals-only replacement.
The finite comparisons here cannot establish the unbounded induction.

See agenda/two-receipts/{many-destinations,what-remains,amendments}.md.
Run with python3 -ISB postponed_reference.py.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from math import lcm
from typing import NamedTuple


class Field:
    """Indices 0 through m-1 are recipients. Strengths are integer multiples of 1/u."""

    def __init__(self, m):
        self.m = m
        self.R = tuple(range(m))
        self.S, self.C = m, m + 1
        self.u = lcm(*range(1, m + 2))
        self.q = [[0] * (m + 2) for _ in range(m + 2)]
        self.p = ()

    def copy(self):
        other = Field(self.m)
        other.q = [row[:] for row in self.q]
        other.p = self.p
        return other

    def state(self):
        return self.p, tuple(map(tuple, self.q))

    def read(self, i, arrivals):
        # Numerator (m+1) times the input, still in units of 1/u.
        row = self.q[i]
        return sum(sum(row) - (self.m + 1) * row[j] for j in arrivals if i != j)

    def step(self, high=(), intermediate=(), intercept=()):
        # Local interceptions in these tests are always of S alone.
        assert not intercept or self.p == (self.S,)
        readings = tuple(self.read(i, () if i in intercept else self.p)
                         for i in intermediate)
        self.p = tuple(sorted(high + tuple(i for i, x in zip(intermediate, readings)
                                           if x > 0)))
        if len(self.p) > 1:
            share = self.u // (len(self.p) - 1)
            for i, j in combinations(self.p, 2):
                self.q[i][j] += share
                self.q[j][i] += share
        return readings

    def z(self):
        return self.read(self.S, (self.C,))

    def counts(self):
        base = self.m * self.u - self.u // self.m
        delta = tuple(self.read(i, (self.S,)) - base for i in self.R)
        assert all(x % self.u == 0 for x in delta)
        return tuple(x // self.u for x in delta)

    def totals(self):
        assert all(sum(row) % self.u == 0 for row in self.q)
        return tuple(sum(row) // self.u for row in self.q)

    def exact(self, x):
        return str(Fraction(x, self.u))


def prepare(m, positive=True):
    f = Field(m)
    f.step(f.R + (f.S,))
    for _ in f.R:
        f.step(f.R)
    f.step(() if positive else (f.S, f.C))
    assert f.counts() == (0,) * m
    assert f.z() == (1 if positive else 1 - m) * f.u
    return f


class Cycle(NamedTuple):
    masks: tuple       # every step, including the common forced steps
    calls: tuple       # (input numerator, pulse, actual pair change) per read
    successes: tuple   # calls with all m increases, per site
    remaining: tuple   # measured at the boundary


def cycle(f, subset, calls, *, intercept=False, miss=None, erase=None):
    """subset selects intermediates unless intercept keeps all intermediate.

    miss=(call,read) intercepts a later S pulse. erase=call undoes only its
    final iS increase after both pulses. Both indices start at zero.
    """
    R, S, C, m, u = f.R, f.S, f.C, f.m, f.u
    previous, z, totals = f.counts(), f.z(), f.totals()
    masks = []

    def step(*args):
        readings = f.step(*args)
        masks.append(f.p)
        return readings

    step((C,))
    send, = step((), (S,))
    before = f.state()[1]
    missing = tuple(i for i in R if i not in subset)
    receipt = step((C,), R if intercept else subset, missing if intercept else ())
    after = f.state()[1]
    for i in R:
        step((S, i))

    observed = []
    for a, i in enumerate(calls):
        activity = []
        for b in R:
            step((S,))
            partner = S if b == m - 1 else C
            old = f.q[i][partner]
            x, = step((partner,), (i,), (i,) if miss == (a, b) else ())
            if a == erase and partner == S:
                assert f.p == (i, S) and f.q[i][S] - old == u
                f.q[i][S] = f.q[S][i] = old
            activity.append((x, i in f.p, f.q[i][partner] - old))
        observed.append(tuple(activity))

    for _ in R:
        step(R)
    step((S, C))

    # Only now compare the observations with the proposed history.
    context = (m, previous, subset, calls, intercept, miss, erase)
    reached = subset if z > 0 else ()
    base = m * u - u // m
    assert (send, masks[1]) == (z, (S,) if z > 0 else ()), context
    expected = tuple(base + previous[i] * u if i in reached else 0
                     for i in (R if intercept else subset))
    assert receipt == expected, (context, receipt, expected)
    assert masks[2] == reached + (C,), (context, masks[2])
    for i, j in combinations(range(m + 2), 2):
        delta = u // len(reached) if i in reached and j in masks[2] else 0
        assert after[i][j] - before[i][j] == delta, (context, i, j)

    budget = [previous[i] + int(i in reached) for i in R]
    d = [v * u - u // m for v in budget]
    successes = [0] * m
    final_writes = 0
    for a, (i, activity) in enumerate(zip(calls, observed)):
        for b, actual in enumerate(activity):
            x = 0 if miss == (a, b) else d[i]
            final = b == m - 1
            change = u if x > 0 and not (final and a == erase) else 0
            assert actual == (x, x > 0, change), (context, a, b, actual, x, change)
            d[i] += -m * change if final else change
        final_writes += activity[-1][2] // u
        successes[i] += all(write == u for _, _, write in activity)

    remaining = f.counts()
    assert tuple(v * u - u // m for v in remaining) == tuple(d), (context, remaining)
    assert f.z() == z + final_writes * u, context
    if miss is None and erase is None and min(previous) >= 0:
        next_r = tuple(max(0, budget[i] - calls.count(i)) for i in R)
        assert remaining == next_r, (context, remaining, next_r)
        new_totals = f.totals()
        for i in R:
            assert successes[i] == budget[i] - next_r[i], (context, i)
            assert new_totals[i] == totals[i] + m + 1 + (i in reached) + m * successes[i]
    return Cycle(tuple(masks), tuple(observed), tuple(successes), remaining)


def subsets(m):
    f = prepare(m)
    R = f.R
    choices = [s for n in range(m + 1) for s in combinations(R, n)]
    matched = transitions = 0
    negative = prepare(m, False)
    for subset in choices:
        quiet = cycle(negative, subset, R)
        assert not any(quiet.successes) and negative.z() == (1 - m) * f.u
        for order in permutations(R):
            low, intercepted = f.copy(), f.copy()
            left = cycle(low, subset, order)
            right = cycle(intercepted, subset, order, intercept=True)
            assert left == right and low.state() == intercepted.state()
            assert left.successes == tuple(int(i in subset) for i in R)
            matched += 1
        start = f.copy()
        cycle(start, subset, R[::-1])
        for later in choices:
            nxt = start.copy()
            observed = cycle(nxt, later, R, intercept=True)
            assert observed.successes == tuple(int(i in later) for i in R)
            transitions += 1
    return dict(subsets=len(choices), negative_cycles=len(choices),
                matched_subset_orders=matched, successive_subset_pairs=transitions)


def beyond_counts(m):
    # A only vs B only. Compare the probe on copies and the reversed pair of
    # histories on the original runs, so that the probe cannot affect them.
    endings, probes = [], []
    for first in (0, 1):
        f = prepare(m)
        cycle(f, (first,), f.R)
        assert f.counts() == (0,) * m and f.z() == 2 * f.u
        g = f.copy()
        old = g.q[g.S][g.C]
        g.step((0,))
        x, = g.step((g.C,), (g.S,))
        probes.append((g.exact(x), g.S in g.p, (g.q[g.S][g.C] - old) // g.u))
        cycle(f, (1 - first,), f.R)
        endings.append(f.state())
    assert endings[0] == endings[1]
    assert probes == [(str(-m - Fraction(1, m)), False, 0),
                      (str(1 - Fraction(1, m)), True, 1)]
    return dict(A_then_B_equals_B_then_A=True, A_cue_after_A_or_B=probes)


def disclosure(m, k):
    """One common test per size. Compare alternate routes to the same r."""
    f = prepare(m)
    routes = tables = 0
    outputs = set()
    for vector in product(range(k + 1), repeat=m):
        early = tuple((tuple(i for i in f.R if vector[i] > t), ()) for t in range(k))
        clear = tuple(i for i in f.R for _ in range(k - vector[i]))
        full = ((f.R, ()),) * (k - 1) + ((f.R, clear),)
        states, masks = set(), set()
        for history in dict.fromkeys((early, early[::-1], full)):
            g = f.copy()
            for subset, calls in history:
                cycle(g, subset, calls)
            assert g.counts() == vector
            states.add(g.state())
            result = cycle(g, (), f.R * k)
            assert result.successes == vector and not any(result.remaining)
            masks.add(result.masks)
            routes += 1
        assert len(masks) == 1
        outputs.update(masks)
        tables += len(states)
    assert len(outputs) == (k + 1) ** m
    return dict(k=k, histories=routes, states=tables, distinct_disclosures=len(outputs))


def bounded_histories():
    """All four m=2 cycles with all subsets and all call lists of length 0..3.

    Merge only identical tables AND pulses. Retain multiplicities. Test every
    distinct boundary state under the common disclosure, including histories
    that reached the same count by spending different numbers of receipts.
    """
    seed = prepare(2)
    states = {seed.state(): (seed, 1)}
    subsets = ((), (0,), (1,), (0, 1))
    words = [w for length in range(4) for w in product(seed.R, repeat=length)]
    rows = []
    for k in range(1, 5):
        new = {}
        for f, paths in states.values():
            for subset, calls in product(subsets, words):
                g = f.copy()
                cycle(g, subset, calls)
                key = g.state()
                new[key] = (g, paths + (new[key][1] if key in new else 0))
        states = new
        histories = sum(paths for _, paths in states.values())
        assert histories == (len(words) * len(subsets)) ** k
        by_totals, by_vector = {}, {}
        for f, _ in states.values():
            r = f.counts()
            by_totals.setdefault(f.totals(), set()).add(r)
            test = cycle(f.copy(), (), seed.R * k)
            assert test.successes == r
            by_vector.setdefault(r, set()).add(test.masks)
        assert len(by_vector) == (k + 1) ** 2
        assert all(len(outputs) == 1 for outputs in by_vector.values())
        ambiguous = sum(len(group) > 1 for group in by_totals.values())
        # First run rejected an extra assumption, bool(ambiguous) == (k == 4).
        # At k=3 the two pasts can already have DIFFERENT offered calls.
        # The planned k=4 comparison keeps the calls identical.
        assert bool(ambiguous) == (k >= 3)
        rows.append(dict(k=k, histories=histories, states=len(states),
                         vectors=len(by_vector), distinct_totals=len(by_totals),
                         totals_with_several_vectors=ambiguous))
    return rows


def matched_totals(m, same_calls):
    """Original m+2 cycles, and the shorter m+1 case from bounded_histories.

    At k=m+1 a difference invisible to a row total needs counts 0 vs m+1.
    The latter requires a receipt every cycle and no offered call. The former
    needs a success to match that total. Thus these calls have to differ.
    """
    rows = []
    for first in (0, 1):
        f = prepare(m)
        k = m + 2 if same_calls else m + 1
        if same_calls:
            cycle(f, (first,), f.R)
        else:
            cycle(f, (0, 1), (first,))
        for _ in range(k - 1):
            cycle(f, (1 - first,), ())
        totals, r = f.totals(), f.counts()
        assert r == tuple(m + 1 if i == 1 - first else 0 for i in f.R)
        for i in f.R:
            assert totals[i] == (k + 1) * (m + 1) + (m + 1) * (i == first) + r[i]
        test = cycle(f, (), f.R)
        assert test.successes == tuple(int(v > 0) for v in r)
        rows.append(dict(totals=totals, counts=r, first_d_A=f.exact(test.calls[0][0][0]),
                         responses=test.successes))
    assert rows[0]['totals'] == rows[1]['totals']
    assert [r['first_d_A'] for r in rows] == [str(-Fraction(1, m)), str(m + 1 - Fraction(1, m))]
    return dict(k=k, same_offered_calls=same_calls, histories=rows)


def unequal(m, k=37):
    f = prepare(m)
    for _ in range(k):
        cycle(f, f.R, (1,) * 4)
    assert f.counts() == tuple(0 if i == 1 else k for i in f.R)
    # The same first k uses at A, then a dependence on the latest receipt.
    keep, miss = f.copy(), f.copy()
    calls = f.R * (k + 2)
    yes = cycle(keep, f.R, calls)
    no = cycle(miss, f.R[1:], calls, intercept=True)
    changed = [j + 1 for j, (a, b) in enumerate(zip(yes.calls[::m], no.calls[::m]))
               if a[0][1] != b[0][1]]
    assert changed == [k + 1]
    assert yes.successes[1:] == no.successes[1:]
    return dict(earlier_cycles=k, counts=f.counts(), all_arrive=yes.successes,
                without_A=no.successes, differing_A_calls=changed)


def interruptions(m):
    f = prepare(m)
    later = f.R * (m + 1)
    # Keep the final pulses on the edited copy. Check both zero and extra
    # intact calls in the same cycle before the new no-receipt test.
    counts = []
    for extra in range(m + 2):
        intact, edited = f.copy(), f.copy()
        a = cycle(intact, (0,), (0,) * (1 + extra))
        b = cycle(edited, (0,), (0,) * (1 + extra), erase=0)
        assert a.calls[0][-1][:2] == b.calls[0][-1][:2]
        assert (a.calls[0][-1][2], b.calls[0][-1][2]) == (f.u, 0)
        if extra == 0:
            assert a.masks == b.masks
            for i, j in combinations(range(m + 2), 2):
                assert intact.q[i][j] - edited.q[i][j] == (f.u if (i, j) == (0, f.S) else 0)
        assert b.successes[0] == min(extra, m)
        assert not any(cycle(intact, (), later).successes)
        nxt = cycle(edited, (), later)
        assert nxt.successes == (max(0, m - extra),) + (0,) * (m - 1)
        counts.append(nxt.successes[0])
    omitted = f.copy()
    cycle(omitted, (0,), ())
    assert cycle(omitted, (), later).successes == (1,) + (0,) * (m - 1)

    # Compare withholding the current cue at every read with intact full
    # receipt. A lost C write and a lost S write have opposite aftereffects.
    ordinary = cycle(f.copy(), f.R, f.R)
    for i, j in product(f.R, repeat=2):
        g = f.copy()
        changed = cycle(g, f.R, f.R, miss=(i, j))
        assert ordinary.calls[i][j][1:] == (True, f.u)
        assert changed.calls[i][j] == (0, False, 0)
        assert changed.remaining[i] == (-1 if j < m - 1 else m)
        if j < m - 1:
            assert cycle(g, g.R, g.R).successes[i] == 0
            assert cycle(g, g.R, g.R).successes[i] == 1
        else:
            assert cycle(g, (), later).successes[i] == m
    return dict(next_A_successes_by_extra_calls=counts, intact=0, omitted_whole_call=1,
                current_cue_interceptions=m * m, after_lost_C_boundary_count=-1,
                after_lost_C_next_two_full=[0, 1], after_lost_S_next_without_receipt=m)


def main():
    result = {
        'site_order': 'm recipients starting with A and B, then S and C',
        'probe_columns': ['S numerator', 'S pulse', 'SC increase'],
        'four_cycles_m2_call_lengths_0_to_3': bounded_histories(),
        'sizes': {m: dict(receipt=subsets(m), after_reset=beyond_counts(m),
                          disclosure=disclosure(m, 3), matched_totals=matched_totals(m, True),
                          shorter_totals=matched_totals(m, False),
                          unequal=unequal(m), interrupted=interruptions(m))
                  for m in range(2, 6)}
    }
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

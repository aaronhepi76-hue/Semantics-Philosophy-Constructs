"""Reachable futures, separating contacts, and the scope of edits."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, lcm

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import (State, all_middle, bits, blank, change, edges, emit,
                   force, frame, on, scale, step, value)


def reduced(s):
    q = edges(s)
    return tuple(x - min(q) for x in q)


def grows(n, t):
    states = {blank(n): ()}
    for _ in range(t):
        nxt = {}
        for s, path in states.items():
            for mask in range(1 << n):
                out = frame(s, mask)
                nxt.setdefault(State(0, out.loads), path + (mask,))
        states = nxt
    return states


def flatten(path, n, i):
    other = [j for j in range(n) if i != j]
    for mask in path:
        if mask >> i & 1 and mask.bit_count() > 1:
            chosen = [k for k, j in enumerate(other) if mask >> j & 1]
            for offset in range(1, n - 1):
                yield bits(i, *(other[(k + offset) % (n - 1)] for k in chosen))


def separate(n, states):
    reps = {}
    for s, path in states.items():
        reps.setdefault(reduced(s), (s, path))
    hist = Counter()
    for (s, path), (t, _) in combinations(reps.values(), 2):
        for i, (a, b) in enumerate(zip(s.loads, t.loads)):
            diff = [v - u for u, v in zip(a, b)]
            below = [j for j, x in enumerate(diff) if i != j and x * (n - 1) < sum(diff)]
            if below:
                break
        assert below
        tail = tuple(flatten(path, n, i)) + (1 << below[0],)
        x, y = force(s, tail), force(t, tail)
        assert value(x, i) == '0'
        assert not all_middle(x).pulses >> i & 1 and all_middle(y).pulses >> i & 1
        hist[len(tail) + 1] += 1
    assert sum(hist.values()) == comb(len(reps), 2)
    return {'pairs': sum(hist.values()), 'lengths_including_readout': dict(hist)}


def capacity(n, end):
    m, den = comb(n, 2), lcm(*range(1, n - 1))
    rows = []
    for t in range(end + 1):
        states = grows(n, t)
        count = len({reduced(s) for s in states})
        lo = comb(t + m, m) - comb(t, m)
        hi = (den*t + 1)**m - (den*t)**m
        assert lo <= count <= hi
        if n == 3:
            assert count == 1 + 3*t*(t + 1) // 2
        rows.append([t, len(states), lo, count, hi])
    return {'T_tables_lower_classes_upper': rows, 'last_depth': separate(n, states)}


def ceiling_key(s):
    n = len(s.loads)
    d, den, unit = n - 1, lcm(*range(1, n - 1)), scale(n)
    key = [all_middle(s).pulses]
    for i, row in enumerate(s.loads):
        for mask in range(1, 1 << n):
            a = mask.bit_count()
            if mask >> i & 1 or a >= d:
                continue
            c = a * sum(row) - d * sum(row[j] for j in on(mask))
            key.append(-((-c * den) // (unit * gcd(a * den, d))))
    return tuple(key)


def check_moves(n, states, key):
    groups, pairs, cases = {}, 0, 0
    for s in states:
        k = key(s)
        if k not in groups:
            groups[k] = s
            continue
        pairs += 1
        for contact in product((-1, 0, 1), repeat=n):
            x, y = step(groups[k], contact), step(s, contact)
            assert x.pulses == y.pulses and key(x) == key(y)
            cases += 1
    return [len(states), len(groups), pairs, cases]


def original(n):
    states = {blank(n)}
    for _ in range(2):
        states |= {frame(s, mask) for s in states for mask in range(1 << n)}
    return check_moves(n, states, lambda s: (reduced(s), all_middle(s).pulses))


def edited(n):
    keys = list(combinations(range(n), 2))
    # Values in the implementation's scaled units.
    values = [0, Fraction(1, 2), 1]
    states = [change(blank(n), dict(zip(keys, v))) for v in product(values, repeat=len(keys))]
    return check_moves(n, states, ceiling_key)


def delay(n, r):
    lo = (n - 2) * r
    a = force(blank(n), [3]*lo + [0, 0])
    b = force(blank(n), [3]*(lo + 1) + [0])
    # Up to the first difference any common output can be forced.
    level = {a: b}
    counts = []
    for t in range(r + 1):
        diff = sum(all_middle(s).pulses != all_middle(u).pulses for s, u in level.items())
        assert bool(diff) == (t == r)
        counts.append([t + 1, len(level), diff])
        if t == r:
            break
        # Old pulses do not affect a forced frame, so merge equal tables.
        bases = {s.loads: u.loads for s, u in level.items()}
        level = {frame(State(0, x), mask): frame(State(0, y), mask)
                 for x, y in bases.items() for mask in range(1 << n)}
    witness = [value(force(s, [5]*r), 0) for s in (a, b)]
    assert witness == ['0', str(Fraction(1, n - 1))]
    return {'steps_states_divergent': counts, 'site_1_drives': witness}


def boundary():
    def single(amount):
        return change(blank(3), {(0, 1): Fraction(amount) * scale(3)})
    a, b, c = map(single, ('1/2', '3/4', '1'))
    assert ceiling_key(a) == ceiling_key(b) != ceiling_key(c)
    drives = [value(force(s, [5, 2]), 0) for s in (a, b, c)]
    assert drives == ['1/4', '1/8', '0']
    u, v = blank(3), force(blank(3), [7, 0])
    assert reduced(u) == reduced(v)
    edit = [all_middle(frame(change(s, {(0, 1): 0}), 1)).pulses for s in (u, v)]
    assert edit == [0, 2]
    return {'site_1_after_13_then_2_at_half_three_quarters_one': drives,
            'masks_after_reset_12_then_1_at_zero_uniform_half': edit}


if __name__ == '__main__':
    emit({'capacity': {3: capacity(3, 6), 4: capacity(4, 4)},
          'delay': {f'n{n}_r{r}': delay(n, r) for n in (3, 4, 5) for r in range(1, 5)},
          'transition_columns': ['states', 'groups', 'compared_with_representative', 'contacts_checked'],
          'reachable': {n: original(n) for n in (3, 4)},
          'edited': {n: edited(n) for n in (3, 4)},
          'boundary': boundary()})

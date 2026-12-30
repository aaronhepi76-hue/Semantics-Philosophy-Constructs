"""Equal pulse records on selected histories for every word through contact L."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bench import (active, actors, blank, d, delta, emit, exclude, force, give,
                   groups, label, mask, names)
from field import State, scale, step
from schedule import J, cycle, prefix, prepare, restore


EMPTY = ('', '')
SUCCESS = ('A', 'A')


def sign(x):
    return (x > 0) - (x < 0)


def channels(sites):
    return [(i, f) for i in sites for f in groups(exclude(sites, i))
            if 0 < len(f) < len(sites)-1]


def step_shifts(m, pairs):
    """Every possible joint set, including no gain and the full field."""
    n = m+2
    shifts = {p: set() for p in pairs}
    for group in groups(names(n)):
        state = give(blank(n), group)
        h = len(group)-1
        for i, f in pairs:
            k = len(set(f).intersection(group))
            expected = len(f) - F((m+1)*k, h) if h > 0 and i in group else 0
            change = d(state, i, f)
            assert change == expected and abs(change) <= m
            shifts[i, f].add(change)
    by_size = {}
    for (_, f), values in shifts.items():
        assert (min(values), max(values)) == (len(f)-m-1, len(f))
        by_size.setdefault(len(f), values)
        assert 0 in values and by_size[len(f)] == values
    return by_size


def accumulated(shifts, steps):
    """All scalar shifts for each subset size. Zero pads shorter sequences."""
    sums = {size: {0} for size in shifts}
    for _ in range(steps):
        sums = {size: {x+y for x in sums[size] for y in values}
                for size, values in shifts.items()}
    return sums


def block_test(m, pairs):
    """From boundary through restoration, compare actual and predicted gains."""
    origin = prepare(m)
    recipients = actors(origin)[1:-1]
    empty = restore(cycle(origin, *EMPTY))
    success = restore(cycle(origin, *SUCCESS))
    expected = {'S'+i: 1 for i in recipients+'C'}
    expected.update({i+j: F(m, m-1) for i in recipients
                     for j in recipients if i < j})
    assert delta(origin, empty) == expected
    assert delta(empty, success) == {'SA': 1, 'AC': m}

    k = m*m
    block = [EMPTY]*k + [SUCCESS]
    full, short = [restore(prefix(m, b)) for b in (block, block[1:])]
    assert d(short, 'C', 'A') == d(origin, 'C', 'A')
    slopes = {}
    for i, f in pairs:
        from_s = len(f) - (m+1)*('S' in f)
        from_a = len(f) - (m+1)*('A' in f)
        if i == 'S':
            e, slope = 0, from_a
        elif i == 'C':
            e, slope = from_s, (k+1)*from_s + m*from_a
        else:
            j = len(set(f).intersection(recipients))
            e = (m+1)*(int('C' in f)-F(j, m-1))
            slope = (k+2-m if i == 'A' else k+1)*e
        initial = d(origin, i, f)
        assert d(empty, i, f) - initial == e
        assert d(full, i, f) - initial == slope
        exceptional = i in recipients and f in ('S', exclude(actors(origin), i+'S'))
        assert (slope == 0) == exceptional
        slopes[i, f] = slope
    assert slopes['C', 'A'] == 1
    return block, slopes


def histories(recipients, counts):
    """Simultaneous receipts on the left, single receipts in reverse on the right."""
    left, right = counts
    a = [(''.join(i for i, r in zip(recipients, left) if r > t), '')
         for t in range(max(left))]
    b = [(i, '') for i, r in reversed(list(zip(recipients, right))) for _ in range(r)]
    size = max(len(a), len(b))
    return [[EMPTY]*(size-len(h)) + h for h in (a, b)]


def masked(m, counts, radius, block, slopes, tail=EMPTY):
    """Use the same number of complete blocks, then cut before the last restart."""
    recipients = names(m+2)[1:-1]
    bases = histories(recipients, counts)
    initial = [prefix(m, h+[tail]) for h in bases]
    # For every nonzero slope g and intercept x require sign(g)*(x+p*g)>radius.
    repeats = max([1] + [1 + (radius-sign(g)*d(s, i, f)) // abs(g)
                         for s in initial for (i, f), g in slopes.items() if g])
    words = [h+block*repeats+[tail] for h in bases]
    states = [prefix(m, h) for h in words]
    assert states[0].pulses == states[1].pulses
    assert label(states[0]) == 'S'+(tail[1] or recipients[-1])
    minimum = []
    for old, new, vector in zip(initial, states, counts):
        for i, r in zip(recipients, vector):
            assert d(new, i, 'S') == r-F(1, m)
        for (i, f), g in slopes.items():
            x = d(new, i, f)
            assert x == d(old, i, f) + repeats*g
            if g:
                assert sign(g)*x > radius
                minimum.append(abs(x))
    return states, dict(blocks=repeats, cycles=len(words[0]), last=label(states[0]),
                        minimum_other=min(minimum))


def same_signs(states, slopes, radius, sums):
    """One common group adds the same amount on both copies, bounded by m.
    Equal inputs remain equal, even if they cross zero. Other inputs stay
    on the same strict side for every sum of at most L-1 such increments.
    """
    unequal = []
    for i, f in slopes:
        x, y = [d(s, i, f) for s in states]
        if x != y:
            assert sign(x) == sign(y) and min(abs(x), abs(y)) > radius
            unequal += [abs(x), abs(y)]
        assert all(sign(x+t) == sign(y+t) for t in sums[len(f)])
    # Examiner probes all previous pulse masks on copies, including self,
    # empty and full sets. The actual contact is intermediate everywhere.
    sites = actors(states[0])
    n = len(sites)
    for group in groups(sites):
        responses = []
        gain = give(blank(n), group).loads
        for s in states:
            after = give(s, group)
            assert all(after.loads[a][b] == s.loads[a][b]+gain[a][b]
                       for a in range(n) for b in range(n))
            old = State(mask(n, group), s.loads)
            predicted = ''
            for i, row in zip(sites, s.loads):
                f = exclude(group, i)
                raw = sum(q*(len(f)-(n-1)*(j in f)) for j, q in zip(sites, row))
                assert d(old, i) == F(raw, scale(n))
                if raw > 0:
                    predicted += i
            responses.append(label(give(old, '', sites)))
            assert responses[-1] == predicted
        assert responses[0] == responses[1]
    return min(unequal)


def every_word(states, length):
    """Direct check, separately from the argument about common increments."""
    contacts = list(product((-1, 0, 1), repeat=len(states[0].loads)))

    def compare(left, right, depth):
        for word in contacts:
            a, b = step(left, word), step(right, word)
            assert a.pulses == b.pulses
            if depth > 1:
                compare(a, b, depth-1)
    compare(*states, length)
    return len(contacts)**length


def one_contact(m, block, slopes):
    """Hide a change through zero at i by making another site Z the last success."""
    recipients = names(m+2)[1:-1]
    tests = 0
    example = {}
    for idx, i in enumerate(recipients):
        z = recipients[(idx+1) % m]
        counts = [tuple(b if j == i else 1 for j in recipients) for b in (0, 1)]
        hidden, _ = masked(m, counts, 0, block, slopes, (z, z))
        tests += every_word(hidden, 1)
        # The same count vectors can be distinguished on other histories.
        exposed, _ = masked(m, counts, 0, block, slopes, (i, i))
        concealed, visible = [[active(give(s, '', i), i) for s in pair]
                              for pair in (hidden, exposed)]
        assert concealed == [0, 0] and visible == [0, 1]
        if i == 'A':
            example = dict(A_inputs_after_SB=[d(s, i) for s in hidden],
                           A_inputs_after_SA=[d(s, i) for s in exposed])
    return dict(coordinates=m, contacts_over_pairs=tests, hidden=concealed,
                exposed=visible, other_counts_one=example)


def read(states, high):
    """All prescribed joint pulses precede the one intermediate read at J."""
    before = [force(s, *high) for s in states]
    return [d(s, J) for s in before], [active(give(s, '', J), J) for s in before]


def boundary(m, length, cap, adjacent):
    lower = [prefix(m, [(J, '')]*r) for r in (cap-1, cap)]
    pairs = ['S'+J]*(length-1)
    inputs, bits = read(lower, pairs)
    assert inputs == [-F(1, m), 1-F(1, m)] and bits == [0, 1]
    assert read(adjacent, pairs)[1] == [1, 1]
    # One extra joint group before those pairs shifts the J-on-S input by
    # 1-(m+1)/h. At m=2 the smaller count lands exactly on a tie.
    h = max(2, (m+1)//2)
    extra = 'S'+J+exclude(names(m+2), 'S'+J)[:h-1]
    later, bits = read(adjacent, [extra]+pairs)
    shift = 1-F(m+1, h)
    assert later == [1-F(1, m)+shift, 2-F(1, m)+shift] and bits == [0, 1]
    return dict(at_cap_minus_one_and_cap=inputs, extra_first=extra,
                at_cap_and_next_one_step_later=later)


def examine(m):
    pairs = channels(names(m+2))
    shifts = step_shifts(m, pairs)
    block, slopes = block_test(m, pairs)
    trials = []
    for length in (1, 2, 6):
        radius = m*(length-1)
        cap = radius+1
        sums = accumulated(shifts, length-1)
        assert max(abs(x) for values in sums.values() for x in values) == radius
        trial = dict(L=length, B=cap, maximum_shift=radius,
                     distinct_shifts_by_subset_size=[len(sums[i]) for i in range(1, m+1)])
        adjacent = [(cap, cap+b)+(0,)*(m-2) for b in (0, 1)]
        mixed = [(0, cap+b)+(cap-1,)*(m-2) for b in (0, 17)]
        for name, counts in [('equality', adjacent), ('mixed', mixed)]:
            assert len({tuple(min(cap, r) for r in v) for v in counts}) == 1
            states, record = masked(m, counts, radius, block, slopes)
            record['minimum_unequal'] = same_signs(states, slopes, radius, sums)
            if length == 2 and m <= 3:
                record['complete_words'] = every_word(states, length)
            trial[name] = record
            if name == 'equality' and length >= 2:
                trial['boundary'] = boundary(m, length, cap, states)
        trials.append(trial)
    return dict(m=m, recipients=names(m+2)[1:-1], proper_inputs=len(pairs),
                pulse_masks=2**(m+2), single_step_bound=m,
                empty_cycles_per_block=m*m, C_from_A_short_and_full=[0, 1],
                one_contact=one_contact(m, block, slopes), trials=trials)


if __name__ == '__main__':
    emit(dict(equality='(B,B,0,...) and (B,B+1,0,...)',
              mixed='(0,B,B-1,...) and (0,B+17,B-1,...)',
              sizes=[examine(m) for m in (2, 3, 4, 5)]))

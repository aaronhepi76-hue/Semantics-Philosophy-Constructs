"""Four designated responses. Contact lists are compiled before any histories.
All indices of contacts in the records start at one. X is S throughout.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import ceil, comb, floor

from bench import (State, active, actors, blank, d, delta, edges, emit, exclude,
                   force, give, groups, intercept, label, mask, names, q, scale, step)


def change(n, group, i, j):
    """Change to i on j from a forced group. No state argument."""
    if i not in group or len(group) < 2:
        return F(0)
    return 1 - F((n-1)*(j in group), len(group)-1)


def grid_shift(n, b, direction):
    # k counts the partners of A, including S. These finite witnesses cover
    # n=3..6. Extra A pairs away from S supply the positive units.
    down = {3: (1,), 4: (2,), 5: (3,), 6: (3, 3, 4, 4, 4)}
    up = {3: (), 4: (2,), 5: (3, 3), 6: (3, 4)}
    # Put the distinct destination last so that the larger A groups can
    # avoid it. For n=3 the positive unit on AC must use C.
    others = exclude(names(n), 'AS'+b) + (b if b != 'S' else '')
    word = tuple('AS'+others[:k-1] for k in (down if direction < 0 else up)[n])
    target = F(direction*(n-1), scale(n))
    units = target - sum(change(n, h, 'A', 'S') for h in word)
    assert units >= 0 and units.denominator == 1
    return word + ('A'+others[0],)*int(units)


@dataclass(frozen=True)
class Plan:
    n: int
    b: str
    threshold: int | None
    initial: tuple
    down: tuple
    up: tuple
    shifts: tuple
    contacts: tuple
    reads: tuple
    writes: int
    gain: int

    def description(self, offset=0):
        return dict(initial=self.initial, down=self.down, up=self.up, cef=self.shifts,
                    starts_at=offset+1, reads=[offset+i for i in self.reads],
                    contacts=len(self.contacts),
                    completion=len(self.contacts)-self.reads[-1],
                    pair_increases=self.writes, added_per_pair=self.gain,
                    total_added=self.gain*comb(self.n, 2))


def compile_plan(n, b, threshold=None):
    sites = names(n)
    v, w = exclude(sites, 'AS'), exclude(sites, 'A')
    bj = b+exclude(sites, 'A'+b)[0]
    initial = down = up = ()
    if threshold is None:
        down, up = (grid_shift(n, b, z) for z in (-1, 1))
    else:
        assert n >= 4 and b == 'S' and threshold >= 1
        copies = ceil(F(threshold-1, n-2))
        initial = ('AS',)*copies + ('AB',)*(copies*(n-2)-(threshold-1))

    contacts, shifts = [], []

    def forced(before, after=()):
        gain = sum((change(n, h, b, 'A') for h in before+after), F(0))
        copies = max(0, ceil(1-gain))
        shifts.append(gain+copies)
        contacts.extend((h, '') for h in before + (bj,)*copies + after)

    contacts.extend((h, '') for h in initial)
    contacts.extend([('S', ''), (w, 'A'), ('', b)])
    forced(down, (v,))
    contacts.extend([(w, 'A'), ('', b)])
    forced((), (v,))
    contacts.extend([('', 'A'), ('', b)])
    forced(up)
    contacts.extend([('S', ''), ('', 'A'), ('', b)])
    if threshold is not None:
        assert shifts == [1, 1, 1]
    reads = tuple(i for i, (_, mid) in enumerate(contacts, 1) if mid == b)
    assert len(reads) == 4 and min(shifts) >= 1

    # Count W and U once each, without inspecting any trajectory.
    joint = [h for h, mid in contacts if not mid and len(h) >= 2] + [w, sites]
    counts = Counter({edge: 0 for edge in edges(blank(n))})
    completion = []
    for h in joint:
        completion.extend([h]*(len(h)-2))
        ordered = [s for s in sites if s in h]
        counts.update(''.join(e) for e in combinations(ordered, 2))
    gain = max(counts.values())
    for edge, count in counts.items():
        completion.extend([edge]*(gain-count))
    contacts.extend((h, '') for h in completion)
    assert all(not contacts[i][1] for i in reads)  # next contact is forced
    writes = sum(comb(len(h), 2) for h in joint+completion)
    return Plan(n, b, threshold, initial, down, up, tuple(shifts),
                tuple(contacts), reads, writes, gain)


def run(s, plan, replace=None, cut=None):
    """Only B has an intermediate contact at a read. No earlier write is edited."""
    states = [s]
    for i, (hi, mid) in enumerate(plan.contacts, 1):
        if i == cut:
            assert active(s, 'A') and mid == plan.b
            s = intercept(s, hi, mid, 'A', plan.b)
        elif replace is not None and i in plan.reads:
            assert (hi, mid) == ('', plan.b)
            bit = replace[plan.reads.index(i)]
            a = mask(plan.n, 'A')
            local = State((s.pulses & ~a) | (bit*a), s.loads)
            s = give(local, hi, mid)
        else:
            s = give(s, hi, mid)
        states.append(s)
    return states


def fractional(plan, states, replace):
    """Independent propagation from the same cut. Use the full rational input."""
    sites = names(plan.n)
    old = set(label(states[0]))
    table = {i: {j: q(states[0], i, j) for j in sites if j != i} for i in sites}
    for k, (hi, mid) in enumerate(plan.contacts, 1):
        pulses = set()
        for i, row in table.items():
            seen = old - {i}
            if i == plan.b and k in plan.reads and replace is not None:
                seen.discard('A')
                if replace[plan.reads.index(k)]:
                    seen.add('A')
            total = sum(row.values())
            drive = sum(total/len(row)-row[j] for j in seen)
            intensity = 1 if i in hi else 0 if i in mid else -1
            if intensity + drive/(1+total) > 0:
                pulses.add(i)
        for i in pulses:
            for j in pulses - {i}:
                table[i][j] += F(1, len(pulses)-1)
        assert pulses == set(label(states[k]))
        assert all(q(states[k], i, j) == v for i, row in table.items() for j, v in row.items())
        old = pulses


def bits(values):
    return ''.join(str(int(x)) for x in values)


def decode(record):
    odd, even = '1' in record[::2], '1' in record[1::2]
    return int(even) if odd != even else None


def resume(s, t, gain, cycle, tally):
    """Start on the original copy too. The restoration is part of the comparison."""
    n = len(actors(s))
    recipients = names(n)[1:-1]
    restart = (recipients,)*(n-2)+('SC',) if cycle else ('A',)
    for h in restart:
        s, t = give(s, h), give(t, h)
        assert s.pulses == t.pulses
    for intensities in product((-1, 0, 1), repeat=n):  # one common ordered sequence
        s, t = step(s, intensities), step(t, intensities)
        assert s.pulses == t.pulses
    assert delta(s, t) == dict.fromkeys(edges(s), gain)
    tally['resumptions'] += 1
    tally['later_contacts_including_restart'] += len(restart)+3**n


def examine(s, plan, tally, independent=False):
    reads, b = plan.reads, plan.b
    intact = run(s, plan)
    arrivals = tuple(active(intact[i-1], 'A') for i in reads)
    record = bits(active(intact[i], b) for i in reads)
    opposite = tuple(1-t for t in arrivals)
    if independent:
        fractional(plan, intact, None)
        tally['fractional_replays'] += 1
    a = d(s, 'A', 'S')
    tested = a - ((plan.threshold or 1)-1)
    x = int(tested > 0)
    g = F(plan.n-1, scale(plan.n)) if plan.threshold is None else F(0)
    assert g or tested
    assert [d(intact[i-2], 'A') for i in reads] == [tested, g-tested, g-tested, tested]
    assert arrivals == (x, 1-x, 1-x, x)
    y = d(intact[len(plan.initial)], b, 'A')
    assert y == d(s, b, 'A') + sum(change(plan.n, h, b, 'A') for h in plan.initial)
    c, e, f = plan.shifts
    w = y+1+c
    rows = [y+1-x, w, w+e, w+e+f]
    assert [d(intact[i-1], b, 'A') for i in reads] == rows
    for r, value in enumerate((y+1, w, w+e, w+e+f), 1):
        if value == 0:
            tally[f'zero_comparison_at_{r}'] += 1
    for r, i in enumerate(reads):
        expected = (set(names(plan.n)) - {'A'}) if r < 2 else set()
        assert set(label(intact[i-1])) - {'A'} == expected
        if r < 2 and arrivals[r]:
            assert d(intact[i-1], b) == 0 and record[r] == '0'
            tally['ties_on_all_sites'] += 1
    assert record == bits([not x and y+1 < 0, x and w < 0,
                           not x and w+e > 0, x and w+e+f > 0])
    assert decode(record) == x
    indices = tuple(combinations(range(plan.n), 2))
    actual_writes = sum(p.loads[i][j] != t.loads[i][j]
                        for p, t in zip(intact, intact[1:]) for i, j in indices)
    assert actual_writes == plan.writes
    assert delta(s, intact[-1]) == dict.fromkeys(edges(s), plan.gain)
    raw = intact[reads[-1]]
    if len({q(raw, *ij)-q(s, *ij) for ij in edges(s)}) > 1:
        tally['nonuniform_without_completion'] += 1
    if give(give(s, 'A'), '', b).pulses != give(give(raw, 'A'), '', b).pulses:
        tally['different_without_completion_on_A_then_destination'] += 1
    resume(s, intact[-1], plan.gain, plan.threshold is not None, tally)

    def altered(states):
        result = bits(active(states[i], b) for i in reads)
        # Includes the very next forced contact for each read and all completion.
        differences = [i for i, (p, t) in enumerate(zip(intact, states, strict=True)) if p != t]
        assert differences == [i for r, i in enumerate(reads) if record[r] != result[r]]
        assert all(states[i].loads == intact[i].loads for i in reads)
        return result

    substitutions = {}
    for t in product((0, 1), repeat=4):
        states = run(s, plan, replace=t)
        result = altered(states)
        if independent and t == opposite:
            fractional(plan, states, t)
            tally['fractional_replays'] += 1
        assert result == bits([not t[0] and rows[0] < 0, not t[1] and w < 0,
                               t[2] and w+e > 0, t[3] and w+e+f > 0])
        substitutions[t] = result
    assert substitutions[arrivals] == record and decode(substitutions[opposite]) == 1-x
    cuts = {}
    for r, i in enumerate(reads):
        if arrivals[r]:
            states = run(s, plan, cut=i)
            result = altered(states)
            removed = arrivals[:r]+(0,)+arrivals[r+1:]
            if independent:
                fractional(plan, states, removed)
                tally['fractional_replays'] += 1
            assert result == substitutions[removed]
            assert decode(result) in (x, None)
            cuts[str(r+1)] = result
            if result != record:
                tally['removed_excitation' if record[r] == '1' else 'removed_suppression'] += 1
                if decode(result) == x:
                    tally['changed_but_still_codes_same_bit'] += 1
    assert len(cuts) == 2 and any(t != record for t in cuts.values())
    tally['tested_histories_with_plan'] += 1
    tally['actual_single_cuts'] += len(cuts)
    tally['all_local_series_including_intact'] += len(substitutions)
    tally['opposite_series'] += 1
    return dict(a=a, y_after_initial=y, arrivals=bits(arrivals), record=record,
                opposite=substitutions[opposite], cuts=cuts), intact


def prepare(m):
    recipients = names(m+2)[1:-1]
    return force(blank(m+2), 'S'+recipients, *([recipients]*m), '')


def cycle(s, received, offers, restore=True):
    recipients = actors(s)[1:-1]
    m = len(recipients)
    s = give(give(s, 'C'), '', 'S')
    assert label(s) == 'S'
    s = give(s, 'C', received)
    assert set(label(s)) == set('C'+received)
    for i in recipients:
        s = give(s, 'S'+i)
    for i in offers:
        pulses = []
        for h in 'C'*(m-1)+'S':
            s = give(give(s, 'S'), h, i)
            pulses.append(active(s, i))
        assert len(set(pulses)) == 1
    return force(s, *([recipients]*m), 'SC') if restore else s


def matched(m, r, successes=1):
    s = prepare(m)
    for k in range(m*m):
        last = k == m*m-1
        s = cycle(s, 'A'*(k < r+successes), 'A'*(k < successes)+'B'*last, not last)
    assert d(s, 'A', 'S') == r-F(1, m)
    return s


def arbitrary(plans, tally):
    rows = {}
    for (n, b), plan in plans.items():
        counts, tested = Counter(), Counter()
        for triple in product(range(4), repeat=3) if n == 3 else ():
            s = blank(n)
            for pair, k in zip(edges(s), triple, strict=True):
                s = force(s, *([pair]*k))
            result, _ = examine(s, plan, tally, independent=not any(triple))
            counts[result['record']] += 1
            tested[str(result['a'])] += 1
        if n > 3:
            # AS and d-1 copies of AC leave A on S unchanged. Then raise
            # the destination row in unit steps, retaining any fractional part.
            zero = ('AS',)+('AC',)*(n-2)
            bj = b+exclude(names(n), 'A'+b)[0]
            for z in (-1, 0, 1):
                seed = grid_shift(n, b, z) if z else ()
                prefix = seed + zero*4
                initial_y = sum(change(n, h, b, 'A') for h in prefix)
                base = force(blank(n), *prefix)
                for target in (-7, -4, -3, -2, -1, 0, 1):
                    lift = target-floor(initial_y)
                    assert lift >= 0
                    s = force(base, *([bj]*lift))
                    result, _ = examine(s, plan, tally, independent=target == -1)
                    assert result['a'] == F(z*(n-1), scale(n))
                    assert floor(result['y_after_initial']) == target
                    counts[result['record']] += 1
                    tested[str(result['a'])] += 1
        rows[f'{n} to {b}'] = dict(cases=sum(counts.values()), records=counts, a=tested)
    return rows


def thresholds(plans, tally):
    rows = {}
    for m, words in plans.items():
        decoded = []
        for r in range(m*m):
            start = current = matched(m, r)
            outcomes, pulses = [], []
            for j, plan in enumerate(words, 1):
                result, states = examine(current, plan, tally)
                outcomes.append(decode(result['record']))
                pulses.extend(states[1:])
                current = states[-1]
                assert outcomes[-1] == (r >= j)
            # A second walk uses the concatenated word with no boundary restart.
            s = start
            k = 0
            for plan in words:
                for hi, mid in plan.contacts:
                    s = give(s, hi, mid)
                    assert s == pulses[k]
                    k += 1
            resume(start, current, sum(p.gain for p in words), True, tally)
            decoded.append(sum(outcomes))
        assert decoded == [min(r, len(words)) for r in range(m*m)]
        rows[m] = decoded
    return rows


@lru_cache(None)
def possible(signature):
    """Records allowing at least one effective actual arrival, for this family."""
    records = set()
    for t in product((0, 1), repeat=len(signature)):
        if any(bit and pair[0] != pair[1] for pair, bit in zip(signature, t)):
            records.add(tuple(pair[bit] for pair, bit in zip(signature, t)))
    return frozenset(records)


def orders(families):
    # Grant arbitrary A transmissions at each opportunity. Even within each
    # family two distinct records with an effective transmission are required.
    outcomes = []
    full = max(families[0], key=len)
    for length in range(1, 5):
        count = 0
        for chosen in product(families[0], repeat=length):
            admitted = all(len(possible(tuple(f[h] for h in chosen))) >= 2 for f in families)
            assert admitted == (chosen.count('') >= 2 and chosen.count(full) >= 2)
            count += admitted
        outcomes.append(count)
    assert outcomes == [0, 0, 0, 6]
    return outcomes


def margin(states, b, positive, exceptional, cycles):
    others = exclude(actors(states[0]), b+'A')
    signature = {}
    smallest = None
    for h in groups(others):
        for i, s in enumerate(states):
            values = d(s, b, h), d(s, b, h+'A')
            if not h:
                assert values[0] == 0 and (values[1] > 0) == positive
            elif h == others:
                assert values[1] == 0 and (values[0] < 0) == positive
            else:
                sign = (exceptional in h) == cycles
                assert all(v != 0 and (v > 0) == sign for v in values)
            # Probe both possible sender sets on copies of the same table.
            response = tuple(active(give(State(mask(len(actors(s)), prefix), s.loads), '', b), b)
                             for prefix in (h, h+'A'))
            assert response == tuple(int(v > 0) for v in values)
            if not i:
                signature[h] = response
                for v in values:
                    if v and (smallest is None or abs(v) < smallest):
                        smallest = abs(v)
            assert response == signature[h]
    sensitive = [h for h, pair in signature.items() if pair[0] != pair[1]]
    assert sensitive == ([''] if positive else [others])
    # A nonempty proper subset of neighbours has 1..n-2 members. At a joint
    # update its change is that size minus (n-1) times a fraction in [0,1].
    assert smallest > (len(actors(states[0]))-2)*(len(states)-1)
    return signature, smallest


def adverse(plan, tally):
    n, b = plan.n, plan.b
    m, other = n-2, exclude(names(n), b+'A')
    cycles = plan.threshold is not None
    exceptional = 'C' if cycles else other[-1]
    R = m*len(plan.contacts)+1
    families, minimum, records = [], [], []
    for sign in (1, -1):
        if cycles:
            base = prepare(m)
            for k in range(m*R):
                receipt = 'A'*(sign < 0 or k < (m-2)*R) + other[:-1]
                base = cycle(base, receipt, 'A'+other[:-1])
            h = 1+F(1, m)
            target = {'A': sign*m*R-h}
            target.update({j: -(m+1+sign)*R-h for j in other[:-1]})
        else:
            base = blank(n)
            size = n-1
            target = {'A': sign*size*R, exceptional: -(2*(size-2)+sign)*size*R}
            target.update({j: 2*size*R for j in other[:-1]})
            for j, value in target.items():
                base = force(base, *([b+j]*(3*R-value//size)))
            assert sum(q(base, b, j) for j in target) == 3*size*R
        family_records, row, signature = [], None, None
        for x in (0, 1):
            if cycles:
                s = cycle(base, 'A'*x, '', False)
            else:
                high = (n-2)*(3-sign)*R+1
                addition = 'A'+exceptional if b == 'S' else 'AS'
                s = force(base, *([addition]*(high if x == (b == 'S') else 0)))
            assert all(d(s, b, j) == value for j, value in target.items())
            assert (d(s, 'A', 'S') > 0) == x
            current = tuple(q(s, b, j) for j in 'A'+other)
            assert row is None or row == current
            row = current
            result, states = examine(s, plan, tally)
            checked, smallest = margin(states, b, sign > 0, exceptional, cycles)
            assert signature is None or signature == checked
            signature = checked
            family_records.append(result['record'])
        records.append(family_records)
        families.append(signature)
        minimum.append(smallest)
    return dict(R=R, minimum_initial_absolute_nonzero=minimum, records=records,
                within_family_orders_by_length=orders(families))


def one_response(plan, tally):
    m = plan.n-2
    k = m*len(plan.contacts)+2
    cases = {}
    for j in 'AB':
        s = prepare(m)
        for t in range(k):
            s = cycle(s, j, j, t < k-1)
        result, states = examine(s, plan, tally)
        y = result['y_after_initial']
        assert result['a'] == -F(1, m)
        assert y == (-m*k if j == 'A' else k)-1-F(1, m)
        assert abs(y) > m*len(plan.contacts)
        for t in states:
            assert (d(t, 'S', 'A') > 0) == (j == 'B')
            for h in groups(exclude(names(plan.n), 'AS')):
                before, after = d(t, 'S', h+'A') > 0, d(t, 'S', h) > 0
                if before != after:
                    assert before == (j == 'B')
        cases[j] = dict(y=y, record=result['record'], cuts=result['cuts'])
    return dict(K=k, successes_only_at=cases)


def examples(plan, three, tally):
    # Withhold or supply locally after the physical joint increase.
    donor = []
    for receipt in ('AB', 'B'):
        s = cycle(prepare(2), receipt, 'B', False)
        result, _ = examine(s, plan, tally, independent=True)
        assert result['y_after_initial'] == -F(1, 2)
        donor.append(dict(result, receipt=receipt, offers='B'))
    assert [t['record'] for t in donor] == ['0001', '0010']
    assert donor[0]['opposite'] == '1010'

    limits = []
    for r, successes in ((0, 1), (1, 1), (1, 2)):
        result, _ = examine(matched(2, r, successes), plan, tally)
        limits.append(dict(result, r=r, successes=successes))
    assert [t['y_after_initial'] for t in limits] == [F(-7, 2), F(-7, 2), F(-11, 2)]
    assert [t['record'] for t in limits] == ['1000', '0101', '0100']
    assert limits[1]['cuts']['4'] == limits[2]['record']

    previous = []
    for order in ('AB', 'BA'):
        s = cycle(prepare(2), 'A', order, False)
        _, states = examine(s, plan, tally)
        previous.append((s, states[-1]))
    (p, a), (q0, b) = previous
    assert p.loads == q0.loads and [q(p, *e) for e in ('AC', 'BC', 'SC')] == [2, 0, 0]
    assert [label(p), label(q0)] == ['S', 'SA'] and a == b
    assert [d(p, 'C'), d(q0, 'C')] == [2, -2]
    unforced = [label(give(s, '', 'C')) for s in (p, q0, a, b)]
    assert unforced[:2] == ['C', ''] and unforced[2] == unforced[3]

    s = blank(3)
    states = run(s, three)
    missing = {}
    for name, end, site in [('all_completion', states[three.reads[-1]], 'S'),
                            ('last_contact', states[-2], 'C')]:
        probes = [give(t, 'A') for t in (s, end, states[-1])]
        pulses = [label(give(t, '', site)) for t in probes]
        assert pulses == ['', site, '']
        missing[name] = dict(then='A, ?'+site, gain=delta(s, end),
                             inputs=[d(t, site) for t in probes],
                             original_omitted_completed=pulses)
    return dict(local_opposite_and_donor=donor,
                K4_single_interception=limits,
                no_restart=dict(previous=['S', 'SA'], inputs=[2, -2],
                                C_pulses_before_then_after_insertion=unforced),
                lost_correction_from_blank=missing)


def main():
    general = {(n, b): compile_plan(n, b) for n in range(3, 7) for b in 'SC'}
    strict = {m: [compile_plan(m+2, 'S', j) for j in range(1, 5)] for m in range(2, 5)}
    schedules = {}
    for m, plans in strict.items():
        offset = 0
        schedules[m] = []
        for plan in plans:
            schedules[m].append(plan.description(offset))
            offset += len(plan.contacts)
    tally = Counter()
    report = dict(general_designs={f'{n} to {b}': p.description() for (n, b), p in general.items()},
                  strict_concatenations_by_m_then_threshold=schedules)
    report['tables_and_near_ties'] = arbitrary(general, tally)
    report['capped_at_four_by_m_then_r'] = thresholds(strict, tally)
    report['examples'] = examples(strict[2][0], general[3, 'S'], tally)
    report['adverse_arbitrary'] = {f'{n} to {b}': adverse(p, tally) for (n, b), p in general.items()}
    report['adverse_complete'] = {m: adverse(words[0], tally) for m, words in strict.items()}
    report['one_response'] = {m: one_response(words[0], tally) for m, words in strict.items()}
    report['counts_including_repeats'] = tally
    emit(report)


if __name__ == '__main__':
    main()

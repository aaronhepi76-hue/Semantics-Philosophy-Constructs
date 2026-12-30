"""Independent C, k=0 control for ordinary-memory.md and qualifications.md.

Rebuild all 78 unordered strengths from high and intermediate contacts.
No predictions enter a field decision. Compare the two picture machines
and a countdown against physical responses, then vary the grants. A
disagreement stops the run. Finite checks cannot establish the lower bounds.
"""
import json
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from typing import NamedTuple


SITES = '123456789ohjl'
PAIRS = list(combinations(SITES, 2))
EDGE = {a + b: i for i, pair in enumerate(PAIRS)
        for a, b in (pair, pair[::-1])}
U = 30  # Units per strength. Group sizes here are 0, 1, 2, 3, 4, 6, 7.


@cache
def terms(site, previous):
    # Each edge contributes once for each sender, less twelve for its own.
    senders = previous.replace(site, '')
    return [(EDGE[site + s], len(senders) - 12 * (s in senders))
            for s in SITES if s != site]


@cache
def changes(group):
    if len(group) < 2:
        return (), 0
    amount, remainder = divmod(U, len(group) - 1)
    assert remainder == 0
    return [EDGE[a + b] for a, b in combinations(group, 2)], amount


def contact(state, high='', mid=''):
    """Return full state (pulses, strengths) and 12 U times each tested drive."""
    previous, loads = state
    drives = {s: sum(c * loads[i] for i, c in terms(s, previous)) for s in mid}
    group = ''.join(sorted(high + ''.join(s for s in mid if drives[s] > 0)))
    indices, amount = changes(group)
    updated = list(loads)
    for i in indices:
        updated[i] += amount
    return (group, tuple(updated)), drives


def prepare():
    s = ('', (0,) * len(PAIRS))
    for cols in product(('', '14', '17', '47'), ('', '25', '28', '58'), ('', '36', '39', '69')):
        s, _ = contact(s, ''.join(cols))
    for _ in range(5):
        for helper, spot in product('hjl', '123456789'):
            s, _ = contact(s, helper + spot)
    for high in ('oh', '', '13'):
        s, _ = contact(s, high)
    s, _ = contact(s, mid=SITES)
    assert s[0] == '258o'
    for high in ('45', '46', 'j6'):
        s, _ = contact(s, high)
    return s


def counts(s, t):
    r, x = divmod(s[1][EDGE['4j']] - 5 * U, U)
    m, y = divmod(s[1][EDGE['6j']] - 6 * U - (U // 3) * t, U)
    assert x == y == 0
    return r, m


class Read(NamedTuple):
    two: int
    outlet: int
    senders: str
    four: int | None
    first: int
    pulses: str


def picture(s, dots, low=False):
    s, _ = contact(s, dots)
    s, d = contact(s, '58', '2o')
    after, e = contact(s, mid='j' if low else '4j')
    return after, Read(d['2'], d['o'], s[0], e.get('4'), e['j'], after[0])


def block(s, dots='13', *, changed=False, intervention=''):
    seen, read = picture(s, dots, intervention == 'low4')
    w, _ = contact(seen, '134h')
    joint, drive = contact(w, '6', 'j')
    p, g = int('j' in seen[0]), int('j' in joint[0])
    assert joint[1][EDGE['6j']] - s[1][EDGE['6j']] == U * g
    increase = joint[1][EDGE['4j']] - s[1][EDGE['4j']]
    assert increase == U * p * ('4' in seen[0])
    if intervention == 'late':
        assert increase == U
        loads = list(joint[1])
        loads[EDGE['4j']] -= increase
        joint = (joint[0], tuple(loads))
    pair = '256789j' if changed else '235678j'
    for high in ('456', pair, pair):
        joint, _ = contact(joint, high)
    return joint, p, g, read, drive['j']


# Separate replacements see one picture at a time. The clocked version
# overwrites the starting rule at block one using just the external clock.
def first(mode, dots):
    if dots == '13':
        return int(mode != 'Lost'), 'Ordinary' if mode == 'Initial' else mode
    return 0, 'Protected' if mode in ('Initial', 'Protected') else 'Lost'


def second(mode, dots):
    leading, n = mode
    if leading and dots == '13':
        return 0, (True, n + 1)
    return int(n == 0), (False, max(0, n - 1))


def words(start):
    """Visit every nonempty word exactly once, sharing only identical prefixes."""
    states, totals = {}, Counter()

    def walk(s, t, z, a, b, mode, clocked, counter, past):
        if t == 10:
            return
        r, m = counts(s, t)
        assert (a, b) == (r + m - t, 1 + t - 2*r + m)
        for dots in ('13', '15'):
            end, p, g, d, w = block(s, dots)
            if dots == '13':
                assert (d.two, d.outlet) == (U*(32 + 10*z)//5, U*(4 + 2*z))
                assert d.senders == '258o' and d.four == U*(248 + 10*t + 20*r)//5
                assert d.first == U*4*(a + 1)
            else:
                assert (d.two, d.outlet) == (-U*(52 + 10*z)//5, -U*2*z)
                assert d.senders == '58' and d.four == U*(-18 - 10*t + 10*r)//5
                assert d.first == U*2*(a - t - 14)
            assert p == int(dots == '13' and a >= 0)
            assert w == U*4*(b - 2*p) and g == int(b > 2*p)
            assert counts(end, t+1) == (r+p, m+g)
            f, next_mode = first(mode, dots)
            fc, next_clocked = first(clocked if t else 'Initial', dots)
            delayed, next_counter = second(counter, dots)
            assert (f, fc, delayed) == (p, p, g)
            seen, number = past + ((p, g),), z + (dots == '13')
            assert states.setdefault((seen, number), end) == end
            totals.update(words=1, final_p=p, final_g=g, final_outlet_ties=(d.outlet == 0))
            walk(end, t+1, number, a+p+g-1, b+1-2*p+g, next_mode,
                 next_clocked, next_counter, seen)

    walk(start, 0, 0, 0, 1, 'Initial', 'Lost', (True, 0), ())
    assert totals['words'] == 2046
    return dict(totals, distinct_pulse_histories_and_picture_counts=len(states),
                distinct_complete_boundaries=len(set(states.values())))


def separations(start):
    """Physical future first words for the proposed distinguishing suffixes."""
    def apply(s, word):
        pulses = ''
        for picture in word.split():
            s, p, *_ = block(s, picture)
            pulses += str(p)
        return s, pulses

    result = {}
    for label, histories, suffixes in (
            ('without_clock', ('', '13', '15', '13 15'), ('13', '15 13', '13 15 13')),
            ('age_two', ('13 13', '15 13', '13 15'), ('13', '15 13'))):
        rows = {}
        for word in histories:
            s, _ = apply(start, word)
            rows[word or 'empty'] = {x: apply(s, x)[1] for x in suffixes}
        assert len({tuple(r.values()) for r in rows.values()}) == len(histories)
        result[label] = rows
    return result


def delays(start):
    result = []
    for h in (2, 3, 10, 50, 100):
        first_g = []
        for n in range(h, 2*h):
            s, counter, arrivals = start, (True, 0), []
            for i in range(1, 4*h + 1):
                dots = '15' if i == n+1 else '13'
                s, p, g, _, _ = block(s, dots)
                prediction, counter = second(counter, dots)
                assert prediction == g and p == int(i <= n)
                if g:
                    arrivals.append(i)
                if i == 2*h:
                    assert counts(s, i) == (n, 0)
            assert arrivals == list(range(2*n+1, 4*h+1))
            first_g.append(arrivals[0] - 2*h)
        assert len(set(first_g)) == h
        result.append(dict(age=2*h, through_block=4*h, distinct_delays=h,
                           first_delay=first_g[0], last_delay=first_g[-1],
                           step=first_g[1]-first_g[0]))
    return result


def altered_groups(start):
    """Permute the G pairs. Keep the low-4 occasion fixed within each T."""
    groups, examples = {}, []
    for T in (3, 8):
        tested, observations = 0, {}
        for order in product((False, True), repeat=T):
            n = order.count(False)
            if n < 2:
                continue
            s, altered = start, 0
            for t, changed in enumerate(order):
                s, p, g, d, w = block(s, changed=changed)
                assert (p, g) == (1, 0)
                assert d.two == U*(32 + 10*t + 20*altered)//5
                assert w == U*4*(-1 - t + altered)
                altered += changed
            s, p, g, d, w = block(s, intervention='low4')
            assert d.pulses == 'j' and (p, g, w) == (1, 0, U*4*(1-n))
            assert groups.setdefault((T, n), s) == s
            r, m = counts(s, T+1)
            b = 1 + (T+1) - 2*r + m
            assert (r, m, b) == (T, 0, 2-T)
            assert s[1][EDGE['3j']] == U*5 + (U//3)*(n+1)
            for wait in range(1, n+1):
                s, p, g, _, w = block(s)
                assert w == U*4*(b + altered + wait - 1)
                assert (p, g) == (0, int(wait == n))
                if wait == 1:
                    effective = w // (4*U)
                if g:
                    observations[n] = dict(raw_b=b, effective_b=effective, delay_blocks=wait)
            tested += 1
        examples.append(dict(T=T, orders=tested, after_low4_by_n=observations))
    return examples


def terminal_family(start):
    """Compare at age 30 with one 15 after n initial 13s. All futures are shared."""
    misses = {}
    for n in range(21, 30):
        s = start
        for i in range(30):
            s, *_ = block(s, '15' if i == n else '13')
        assert counts(s, 30) == (n, 0)
        for t in range(30, 54):
            _, d = picture(s, '37')
            if 'j' not in d.pulses:
                misses.setdefault(n, t)
            if t < 53:
                s, p, *_ = block(s)
                assert p == 0
        assert misses[n] == (19 + 3*n)//2
    assert len(set(misses.values())) == 9
    return misses


def terminal(start):
    """Every 37 ends its own branch. Ages count completed blocks before 37."""
    s = start
    results = []
    for n in range(31):
        low, p, gl, read, _ = block(s, intervention='low4')
        late, _, ga, normal, _ = block(s, intervention='late')
        assert p and read.pulses == 'j' and normal.pulses == '4j'
        assert read.first == normal.first
        if not n:
            assert (gl, ga) == (1, 0) and late != low
        else:
            assert gl == ga == 0 and late == low
        if n in (1, 2, 17, 18, 19, 30):
            ordinary, p, g, _, _ = block(s, '15')
            assert ordinary != low and p == g == 0
            for name, current, missing in (('15', ordinary, 1), ('low4', low, 0)):
                quiet, ties, samples = [], [], {}
                stop = max(2*n+5, 3*n-12)
                for t in range(n+1, stop+1):
                    m = max(0, t-2*n)
                    assert counts(current, t) == (n, m)
                    probe, d = picture(current, '37')
                    assert d.two == U*(32 - 10*t - 10*missing)//5
                    assert d.outlet == U*(4 + 2*(t-missing))
                    if t < 4-missing:
                        assert d.senders == '258o' and d.first == U*4*(1+n+m-t)
                    else:
                        assert d.senders == '58o' and d.first == U*(18+3*n-2*t+3*m)
                    assert d.four > 0
                    fired = 'j' in d.pulses
                    assert counts(probe, t) == (n+fired, m)
                    if not fired:
                        quiet.append(t)
                    if d.first == 0:
                        ties.append(t)
                    if t in (n+1, 2*n, (19+3*n)//2, 3*n-17):
                        samples[t] = [str(Fraction(x, U)) for x in (d.two, d.outlet, d.first)]
                    if t < stop:
                        current, p, g, _, _ = block(current)
                        assert (p, g) == (0, int(t >= 2*n))
                assert quiet == (list(range(n+1, 4-missing))
                                 + list(range((19+3*n)//2, 3*n-17)))
                results.append(dict(n=n, interruption=name, through_age=stop, ties=ties,
                                    silent_interval=[quiet[0], quiet[-1]] if quiet else [],
                                    samples=samples))
        s, *_ = block(s)
    return dict(equal_low4_and_late_boundaries_inclusive_n=[1, 30],
                unequal_at_n_zero=True, sample_columns=['12 D2', '12 Do', '12 Dj'],
                first_silent_age_by_n_one_15_common_age_30=terminal_family(start),
                probes=results)


if __name__ == '__main__':
    initial = prepare()
    assert counts(initial, 0) == (0, 0)
    print(json.dumps(dict(
        scope='C, k=0, one prelude, W=134h, no extra contact. Blocks start at 1.',
        units='Age counts completed blocks. p and g are the first and second j pulses.',
        all_nonempty_13_15_words_through_10=words(initial),
        first_response_by_prefix_then_suffix=separations(initial),
        second_response_on_common_13_future=delays(initial),
        changed_G_before_low4=altered_groups(initial),
        terminal_37_on_fresh_copies=terminal(initial)
    ), sort_keys=True, indent=2))

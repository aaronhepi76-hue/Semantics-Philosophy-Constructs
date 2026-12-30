"""Restore the rules after one changed bit. Compare all synchronized cuts exactly."""
import json
from collections import Counter
from math import lcm


def evolution(table, n, exceptional):
    laws = [[(table >> (2*j)) & 3 for j in range(8)] for _ in range(n)]
    for i in exceptional:
        laws[i][7] ^= 1

    def step(state):
        return tuple(laws[i][2*s+(state[i-1] >> 1)] for i, s in enumerate(state))
    return step


def orbit(initial, fn):
    states, when = [], {}
    s = initial
    while s not in when:
        when[s] = len(states)
        states.append(s)
        s = fn(s)
    first = when[s]
    return states[:first], states[first:]


def at(trace, step):
    # The first stored condition is after update one.
    pre, loop = trace
    j = step - 1
    return pre[j] if j < len(pre) else loop[(j-len(pre)) % len(loop)]


def display(row):
    return ''.join(map(str, row))


def compare(ref, trial, temporary):
    prefix, cycle = trial
    common_start = 1 + max(len(ref[0]), len(prefix))
    period = lcm(len(cycle), len(ref[1]))
    unequal = [i+1 for i, s in enumerate(prefix+cycle) if s[:4] != s[4:]]
    assert unequal[0] == 1
    reunite = unequal[-1]+1 if unequal[-1] <= len(prefix) else None
    different = [i for i in range(1, common_start+period)
                 if (at(ref, i)[0] ^ at(trial, i)[0]) & 2]
    first = different[0] if different else None
    last = different[-1] if different else None
    status = 'never' if not different else 'finite' if last < common_start else 'recurring'
    assert not first or first >= 6
    after = reunite is not None and last is not None and (status == 'recurring' or last > reunite)
    delay = after and first > reunite
    if temporary:
        assert not delay or first >= 7
        assert not after or reunite >= 6
    same_cycle = False
    if reunite is not None:
        # For a lasting discrepancy the first four follow the ABBB map once
        # their inputs match the second four's. Hence this too is a full cycle.
        same_cycle = cycle[0][:4] in ref[1]
        if same_cycle:
            assert len(ref[1]) == len(cycle)
    return dict(acts=status, first=first, last_if_finite=last if status=='finite' else None,
                reunion=reunite, difference_after=after, first_strictly_after=delay,
                reunited_cycle=('none' if reunite is None else
                                'original' if same_cycle else 'different'))


def test(table):
    small = evolution(table, 4, (0,))
    same = evolution(table, 8, (0, 4))
    changed = evolution(table, 8, (0,))
    ref = orbit(small((3,)*4), small)
    twins = orbit(same((3,)*8), same)
    assert twins == tuple([s+s for s in part] for part in ref)
    first = changed((3,)*8)
    assert first[:4] == ref[0][0] if ref[0] else first[:4] == ref[1][0]
    assert first[0] ^ first[4] == 1 and first[1:4] == first[5:]
    return ref, orbit(first, same), orbit(first, changed)


def details(table, temporary):
    ref, brief, lasting = test(table)
    observed = brief if temporary else lasting
    status = compare(ref, observed, temporary)
    to = min(48, max(status["first"] or 1, status["reunion"] or 1, 9)+4)
    trace = [[i, display(at(ref, i)), display(at(observed, i))]
             for i in range(1, to+1)]
    return dict(table=table, **status, reference_period=len(ref[1]),
                disturbed_period=len(observed[1]), prefix=trace)


def run():
    totals = {k: dict(acts=Counter(), reunion=Counter(), example={}, post=Counter(),
                      earliest=Counter()) for k in ('once', 'permanent')}
    for table in range(65536):
        ref, brief, lasting = test(table)
        for k, obs in [('once', brief), ('permanent', lasting)]:
            res = compare(ref, obs, k == 'once')
            t = totals[k]
            acts, joined = res['acts'], res['reunited_cycle']
            t['acts'][acts] += 1
            t['reunion'][joined+'_'+acts] += 1
            first = res['first']
            if first is not None:
                t['earliest'][first] += 1
            if res['difference_after']:
                when = 'strict' if res['first_strictly_after'] else 'earlier_or_at'
                tag = '_'.join((when, joined, acts))
                t['post'][tag] += 1
                if tag not in t['example']:
                    t['example'][tag] = details(table, k=='once')
    for t in totals.values():
        assert sum(t['reunion'].values()) == sum(t['acts'].values()) == 65536
    return totals


if __name__ == '__main__':
    assert details(51, True)['reunion'] == 2 and details(51, False)['reunion'] is None
    print(json.dumps(run(), indent=2, sort_keys=True))

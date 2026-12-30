"""Automatic gain, pulse interception and two different times of disappearance."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from study import (State, F, active, at, blank, check_repeat, d, emit, intercept,
                   put, q, send, series, who)

USE = ('2', ('', '1'), ('', '5'), '2', ('', '4'), ('', '5'))


def before(p, s, copy=False):
    pairs = {'23': 2, '24': 2, '34': 2, '35': 1, '14': s,
             '12': 1+p, '13': 2-p, '25': p if copy else 0}
    items = [pair for pair, count in pairs.items() for _ in range(count)]
    return series(blank(5), *items, *(['']*(17-len(items))))


def uses(t):
    out = []
    for sender in '14':
        u = send(send(t, '2'), '', sender)
        t = send(u, '', '5')
        y = active(t, '5')
        # Intercept the sender after it has had the opportunity to write.
        assert y == active(u, sender)
        assert not send(intercept(u, sender), '', '5').pulses
        assert send(u, '', '5') == t
        out.append(y)
    return t, out


def trigger(t, restore=False):
    u = send(t, '1')
    return send(u, '123') if restore else send(u, '1', '23')


def competing(t, p, s):
    cue = send(t, '2')
    together = send(cue, '', '14')
    low = send(cue, '', '4')
    both = active(send(together, '', '5'), '5')
    without1 = active(send(intercept(together, '1'), '', '5'), '5')
    without4 = active(send(intercept(together, '4'), '', '5'), '5')
    assert [both, without1, without4] == [(1-p) | (s-4), s-4, 1-p]
    assert active(send(together, '', '5'), '5') == both
    assert active(send(low, '', '5'), '5') == without1
    assert q(together, '14') - q(low, '14') == (1-p)*(s-4)
    assert q(low, '14') == s
    for current in (together, intercept(together, '1'), low):
        assert uses(send(current, '', '5'))[1] == [1-p, s-4]
    return [both, without1, without4]


def alternatives(t, p, s):
    # t is the field immediately after the two loads have equalised.
    assert who(t) == ('12', '13')[p]
    assert d(t, '5') == F(1-2*p, 2)
    direct = send(t, '2')
    delayed = send(direct, '2', '5')
    assert delayed == send(direct, '25')  # late 5 fires in both histories
    rescued = send(t, '2', '5')
    assert q(rescued, '25') == 1-p
    same = series(t, ('13', '5'), '123', '35')
    assert [q(same, k) for k in ('12', '13', '15')] == [F(5, 2), F(6+p, 2), F(1-p, 2)]
    for a in (direct, delayed, rescued, same):
        after, y = uses(a)
        assert y == [s-4, s-4]
        assert after.loads == a.loads
    rd = at(uses(rescued)[0], '2', '5')
    same2 = series(uses(same)[0], '12', '12', '12', '3')
    assert d(same2, '1') == F(s+9, 4)-q(same2, '13')
    re = active(series(same2, ('', '1'), ('', '5')), '5')
    assert (rd, re) == (p, 1-p)
    return {'positive_now': ''.join(i for i in '12345' if d(t, i) > 0) or '-',
            'pulses': who(t), 'drive_5': str(d(t, '5')),
            'delayed_pulses_both': who(delayed), 'use_before_overwrite': rd, 'keep_in_same_sender': re}


def ordinary(p, s):
    raw = before(p, s)
    old, gain = [1-p, s-4], [s-4, s-4]
    t, initial = uses(raw)
    assert initial == old and raw.loads == t.loads
    assert uses(put(raw, '14', 0))[1] == [0, 0]
    assert uses(put(raw, '14', 0, True))[1] == [0, s-4]
    assert uses(put(raw, '41', 0, True))[1] == [1-p, 0]
    assert uses(put(put(raw, '14', 0), '14', s))[1] == old
    primed = send(t, '1')
    assert [d(primed, a) for a in '23'] == [F(1-3*p, 4), F(3*p-1, 4)]
    updated = trigger(t)
    assert q(updated, '12') == q(updated, '13') == 2
    assert uses(updated)[1] == gain
    assert check_repeat(updated, USE, 20)['first_failure'] is None
    # Same pulses, write withheld and then restored.
    no_write = State(updated.pulses, t.loads)
    assert uses(no_write)[1] == old
    assert put(no_write, ('12', '13')[p], 2) == updated
    old_difference = put(put(updated, '12', F(3, 2)+p), '13', F(5, 2)-p)
    old_total = put(put(updated, '12', F(3, 2)), '13', F(3, 2))
    assert uses(old_difference)[1] == old
    assert uses(old_total)[1] == [1, s-4]
    all_three = trigger(t, True)
    assert uses(all_three)[1] == old
    assert put(all_three, '23', 2).loads == old_difference.loads
    redirected = State(all_three.pulses, updated.loads)
    assert uses(redirected)[1] == gain
    # Explicitly supplied redundant history.
    extra, y = uses(before(p, s, True))
    assert y == old and d(send(extra, '1'), '2') == F(1-2*p, 4)
    extra, new = uses(trigger(extra))
    assert new == gain and at(extra, '2', '5') == 1-p
    return updated, {
        'before': old, 'after': gain, 'restore_third': uses(all_three)[1],
        'third_present_redirected': uses(redirected)[1],
        'old_total_zero_difference': uses(old_total)[1],
        'competition_both_block1_block4': competing(t, p, s),
        'rescue': alternatives(updated, p, s)}


def joint(p, s, a):
    t = separate = uses(before(p, s))[0]
    for _ in range(a):
        t = series(t, '2', ('', '14'), '2', '')
        separate = series(separate, '2', ('', '1'), '2', ('', '4'))
    assert q(t, '14') == s+a*(1-p)*(s-4)
    assert put(t, '14', s).loads == separate.loads
    assert uses(t)[1] == uses(separate)[1] == [1-p, s-4]
    # Newly inserted diagnostics above run on forks.
    earlier = trigger(t)
    assert q(earlier, '12') == q(earlier, '13') == 2
    assert send(trigger(put(t, '14', s)), '2') == send(trigger(separate), '2')
    u, y = uses(earlier)
    assert y == [s-4, s-4]
    later = series(u, '12', '13', '13')
    assert 4*d(send(later, '2'), '1') == q(t, '14')-5
    _, read = uses(later)
    assert read == [int(a > 0)*(1-p)*(s-4), s-4]
    assert uses(series(uses(trigger(put(t, '14', s)))[0], '12', '13', '13'))[1] == [0, s-4]
    return u, read


def run():
    table = {}
    for s in (4, 5):
        states = []
        for p in (0, 1):
            u, result = ordinary(p, s)
            table[f'p{p}s{s}'] = result
            states.append(u)
        assert states[0].loads == states[1].loads and states[0].pulses != states[1].pulses
        assert send(states[0], '2') == send(states[1], '2')
    together = {}
    for s, a in product((4, 5), (0, 1, 2, 3, 10)):
        (t, y), (u, z) = [joint(p, s, a) for p in (0, 1)]
        assert (t != u) == (s == 5 and a > 0)
        together[f's{s}_a{a}'] = {'q14': [int(q(b, '14')) for b in (t, u)], 'reads': [y, z]}
    emit({'ordinary': table, 'additional_joint_exercises': together,
          'complete_merger_after_2_with_no_prior_joint_exercise': True})


if __name__ == '__main__':
    run()

"""One split at a time under forced additions. Two after a conditional one."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from study import (F, State, active, at, blank, check_repeat, d, emit, put, q,
                   record, send, series, who)

TEST = ('12', ('4', '12'))
ONE = ('1', ('', '4'), '2', ('', '4'))
TWO = ('13', ('', '4'), '43', '43', '23', ('', '4'))
BALANCE = ('13', '23') * 2
INSERT = ('23', '123')


def cases():
    return [series(blank(4), '13', '13', '23', '23', '', ''),
            series(blank(4), '123', '13', '13', '13', '23', '23')]


def responses(states, word=()):
    drives, out = [], []
    for s in states:
        u = series(s, *word, '12')
        drives.append(tuple(3*d(u, a) for a in '12'))
        out.append(send(u, '4', '12'))
    return drives, out


def split(out):
    return ''.join(a for a in '12' if active(out[0], a) != active(out[1], a)) or '-'


def forced():
    bases = cases()
    totals, delivered = Counter(), Counter()
    groups = [''.join(g) for n in [2, 3] for g in combinations('1234', n)]
    for count in range(7):
        for word in combinations_with_replacement(groups, count):
            (s, t), out = responses(bases, word)
            h, k = s
            assert t == (h+F(1, 2), k-F(1, 2))
            assert (h-k).denominator == 1
            assert max(h.denominator, k.denominator) <= 2
            expected = ('1' if h == 0 else '') + ('2' if k == F(1, 2) else '')
            assert split(out) == (expected or '-')
            totals[split(out)] += 1
            if at(out[0], '3', '4') != at(out[1], '3', '4'):
                delivered[split(out)] += 1
    assert sum(totals.values()) == 8008 and not totals['12']
    for word, x, y in [((), '1', [0, 1]), (INSERT, '2', [1, 0])]:
        _, out = responses(bases, word)
        assert split(out) == x
        assert [at(t, '3', '4') for t in out] == y
    # Observed on the independent sweep. A split need not arrive on cue 3.
    assert delivered == {'1': 59, '2': 41}
    _, muted = responses(bases, ['34'])
    assert [who(t) for t in muted] == ['4', '14']
    assert [3*d(send(t, '3'), '4') for t in muted] == [-2, -1]
    return dict(at_senders=dict(totals), at_4_on_3=dict(delivered))


def preparation():
    (s, t), first = responses(cases())
    assert s == (0, 0) and t == (F(1, 2), F(-1, 2))
    assert [who(x) for x in first] == ['4', '14']
    after = [series(x, '3', ('', '4')) for x in first]
    assert [active(u, '4') for u in after] == [0, 1]
    comes = [series(x, *BALANCE, *INSERT) for x in after]
    drives, out = responses(comes)
    assert drives == [(F(-1, 2), F(1, 2)), (1, 0)]
    assert [who(u) for u in out] == ['24', '14']
    rivals = {}
    for v in (0, 1):
        altered = [put(x, '14', v) for x in after]
        _, b = responses(altered, BALANCE+INSERT)
        assert split(b) != '12'
        rivals[str(v)] = [who(y) for y in b]
    return comes, rivals


def singletons(s, i):
    details = check_repeat(s, TEST+ONE+BALANCE, 20)
    assert details['first_failure'] is None
    bad = check_repeat(s, TEST+ONE, 5)
    assert bad['first_failure'] == (2, 2)
    state = s
    for r in range(1, 21):
        t = send(state, '12')
        u = send(t, '4', '12')
        assert who(u) == ('24', '14')[i]
        if r > 1 or i == 1:
            # Prevent this and all later response increments.
            u = State(u.pulses, t.loads)
        assert (at(u, '1', '4'), at(u, '2', '4')) == (1-i, i)
        state = series(u, *ONE, *BALANCE)
        if r == 2:
            old = state
    # The drives and relevant link stay fixed at these test times.
    assert q(state, ('24', '14')[i]) == 1
    for a in '12':
        assert d(send(state, '12'), a) == d(send(old, '12'), a)
    return dict(ordinary=details, unbalanced=bad['first_failure'],
                earlier_write_suffices_for_singletons=True)


def fresh(s, i):
    block = TEST+TWO+('13', '23')
    details = check_repeat(s, block, 20)
    assert details['first_failure'] is None
    for r in range(1, 21):
        t = send(s, '12')
        u = send(t, '4', '12')
        assert who(u) == ('24', '14')[i]
        assert q(u, ('24', '14')[i]) == r+i and q(u, '34') == 2*r-2
        for skip in [True, False]:
            v = State(u.pulses, t.loads) if skip else u
            s, trace, tests = record(v, TWO)
            drives = [3*y for step, site, y in tests]
            assert drives[i] == (0 if skip else 2)
            assert drives[1-i] < 0
            assert [trace[x] for x in (1, 5)] == [
                '4' if not skip and x == i else '-' for x in (0, 1)]
        s = series(s, '13', '23')
    return details


def run():
    begins, rivals = preparation()
    emit({'forced_splits': forced(), 'replace_first_14_with_common': rivals,
          'singletons': [singletons(s, i) for i, s in enumerate(begins)],
          'fresh': [fresh(s, i) for i, s in enumerate(begins)],
          'fresh_omissions': 40})


if __name__ == '__main__':
    run()

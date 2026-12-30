"""Continued use, protection of a range and current dependence."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from study import (F, active, d, emit, errors, intercept, ix, put, q, send,
                   series, start, visual)
from exercise import PICS, K

G = '235678j'
R = ('13', ('58', 'o'))
D = ('2', ('h', 'o'))+('o369',)*3+('o58',)*2
PRELUDE = ('45', '46', 'j6')
KR = 2*R+(G, G)
COUNTS = tuple(range(19))+(24, 30, 60)
SELECT = (0, 15, 16, 24, 30)
CHECKED = {}


def profile(t, i):
    # A wholly forced next picture leaves the outlet row alone.
    key = t.loads[ix('o')], i == 2
    if key not in CHECKED:
        CHECKED[key] = errors(t, PICS[i])
    return CHECKED[key]


def probe(s, extra=''):
    """Interception after joint increments and before receiver responses."""
    cue = send(s, '13')
    pair = send(cue, extra, '2o')
    out = send(pair, '', '4j')
    no2, noo = [intercept(pair, a) for a in '2o']
    assert send(pair, '', '4j') == out
    assert no2.loads == noo.loads == pair.loads
    return out, {
        'sender': ''.join(str(active(pair, a)) for a in '2o'),
        'recipient': ''.join(str(active(out, a)) for a in '4j'),
        'source_drive': (d(cue, '2'), d(cue, 'o')),
        'recipient_drive': (d(pair, '4'), d(pair, 'j')),
        'without': (d(no2, '4'), d(noo, 'j')),
        'cut': (active(send(no2, '', '4j'), '4'), active(send(noo, '', '4j'), 'j'))}


def ordinary(s, i, k):
    t = series(s, *(K*k))
    u, a = probe(t)
    if i == 2:
        assert q(t, '4j') == q(s, '4j')+k
        assert 12*a['without'][1] == k-15
        assert a['cut'][1] == (k >= 16)
        stripped = put(t, '4j', q(s, '4j'))
        assert not probe(stripped)[1]['cut'][1]
        assert put(stripped, '4j', q(t, '4j')) == t
        if k > 0:
            fixed = series(t, *(('2', ('h', 'o'))*(k-1)),
                           *(['o369']*(3*k-2)), *(['o58']*(2*k-1)))
            assert not profile(fixed, i)
            assert probe(fixed)[1]['cut'][1] == (k >= 16)
    if i == 1:
        assert a['cut'][0] == 0
    assert a['sender'] == a['recipient'] == ('00', '10', '11')[i]
    return t


def r_d(t, i, k):
    v = t
    for r in range(5*k+2):
        assert (not profile(v, i)) == (i != 2 or (2*r >= k and r <= 5*k))
        if i == 2:
            assert 6*d(send(v, '15'), 'o') == k-2*r
            assert 6*d(send(v, '12'), 'o') == r-5*k
        v = series(v, *R)
    if k:
        v = t
        for n in range(k+2):
            assert bool(profile(v, i)) == (i == 2 and n != k)
            assert q(v, 'oh') == 1+(n if i != 2 else 0)
            if i == 2 and n == k+1:
                assert '12' in profile(v, i)
            v = series(v, *D)


def allocation(t, k):
    """All forced additions to o supported on 5 and 8 within this bound."""
    solutions = []
    for n in range(1+(k+1)//2):
        for groups in combinations_with_replacement(['o5', 'o8', 'o58'], n):
            u = series(t, *groups)
            if not profile(u, 2):
                a, b = [q(u, 'o'+x)-q(t, 'o'+x) for x in '58']
                assert n == (k+1)//2
                if k % 2 == 0:
                    assert a == b == F(k, 4)
                solutions.append(list(groups))
    assert solutions
    return solutions


def stripped_check(end, k, h):
    """end follows 4 and j in C. Intervening G,R leave 4j unchanged."""
    trimmed = put(end, '4j', q(end, '4j')-1)
    tail = (G, G) if h else KR
    restored = series(end, *tail)
    missing = series(trimmed, *tail)
    assert put(missing, '4j', q(restored, '4j')) == restored
    changed = probe(missing, h)[1]
    assert changed['recipient'][1] == ('0' if h and not k else '1')
    if h:
        assert changed['recipient_drive'][1] == F(k, 3)
    assert probe(restored, h)[1]['recipient'][1] == '1'


def full(t, i, k, h):
    if h:
        for p in PRELUDE:
            t = send(t, p)
            assert bool(profile(t, i)) == (i == 2 and k > 0)
    boundaries = {}
    for n in range(k+14):
        end, a = probe(t, h)
        assert a['sender'] == a['recipient'] == ('00', '10', '11')[i]
        expected = (F(-7, 15), F(11, 30)+(F(n, 6) if h else 0), F(8, 15)+F(k+n, 6))
        assert a['source_drive'][0] == expected[i]
        exact = i != 2 or (n >= k if h else 3*n >= k)
        assert (not profile(t, i)) == exact
        depends = True
        if i == 2:
            signed = F(k-14-n, 4) if h else F(k-15-n, 12)
            live = F(1+k, 3) if h else F(30+2*k+2*n, 12)
            assert a['recipient_drive'][1] == live
            assert a['without'][1] == signed
            depends = not a['cut'][1]
            assert depends == (signed <= 0)
            stripped_check(end, k, h)
        if i == 1:
            assert not a['cut'][0]
            assert a['recipient_drive'][0] == (F(1, 20) if h else F(11, 60))
            assert a['without'][0] == (F(-3, 10) if h else 0)
        if exact:
            boundaries.setdefault('profile', n)
        if depends:
            boundaries.setdefault('dependence', n)
        if depends and exact:
            boundaries.setdefault('both', n)
        # Fresh exercise on a separate copy at every intermediate stage.
        always_correct, always_depends = exact, depends
        word = ('13', (h, '2o'), ('', '4j'))+((G, G) if h else KR)
        for z, event in enumerate(word, 1):
            t = series(t, event)
            if z == 3:
                assert t == end
            correct = not profile(t, i)
            test = probe(t, h)[1]
            if i == 2:
                if h:
                    assert correct == (n+(z >= 2) >= k)
                    offset = (z >= 3)-max(0, z-3)
                else:
                    assert correct == (3*n-(z >= 2)+2*(z >= 5)+2*(z >= 7) >= k)
                    offset = (z >= 3)-max(0, z-7)
                assert test['without'][1] == signed+F(offset, 4 if h else 12)
                always_depends &= not test['cut'][1]
            else:
                assert correct
                if i == 1:
                    assert not test['cut'][0]
            always_correct &= correct
        if always_correct and always_depends:
            boundaries.setdefault('every_stage', n)
    if i == 2:
        assert boundaries['both'] == (k if h else max((k+2)//3, k-15))
        assert boundaries['every_stage'] == (k if h else max((k+3)//3, k-14))
    return boundaries


def controls(t, i, k):
    # Remove the ancillary operations from K RR GG.
    for tail in [2*R, 2*R+(G,), (G, G)]:
        u = t
        for n in range(k+14):
            u2, a = probe(u)
            assert a['sender'] == a['recipient'] == ('00', '10', '11')[i]
            if i == 2:
                assert 12*a['without'][1] == k-15+n*(1-tail.count(G))
                assert bool(profile(u, i)) == (k+n > 0 if tail == (G, G) else 3*n < k)
            u = series(u2, *tail)
    start6 = series(t, *PRELUDE)
    start7 = series(t, '45', '46', 'j7')
    if i == 1:
        assert probe(start6, '57')[1]['recipient_drive'][0] == F(-61, 60)
    if i == 2:
        assert '18' in profile(probe(start6, '57')[0], i)
    if i == 0:
        assert probe(t, '58')[1]['recipient'][0] == '1'
    if i == 2 and not k:
        assert probe(t, '58')[1]['recipient'][1] == '0'
        assert '15' in profile(probe(start6)[0], i)
    # Preserve original failed comparison, then test the amended one.
    p, r, s, w = start6, start6, start7, start7
    for n in range(k+14):
        a, x = probe(p, '58')
        b, y = probe(r, '68')
        c, z = probe(s, '58')
        e, v = probe(w, '68')
        assert x == z == v
        if not n:
            assert x['recipient_drive'][1] - y['recipient_drive'][1] == 1
        if i == 2:
            assert y['recipient_drive'][1] == F(k-2+(0 if k >= 3 else -n), 3)
            assert 6*d(send(w, '15'), 'o') == k+n
            assert ('15' in profile(w, i)) == bool(k+n)
            assert ('15' in profile(s, i)) == (k > n)
        p, r, s, w = [series(field, G, G) for field in (a, b, c, e)]


def run():
    s = visual()
    solutions = {}
    summary = {}
    for i, name in enumerate(PICS):
        original = start(s, name)
        for k in COUNTS:
            t = ordinary(original, i, k)
            r_d(t, i, k)
            if i == 2 and 1 <= k <= 6:
                solutions[k] = allocation(t, k)
            drift = {h or 'K': full(t, i, k, h) for h in ('', '58')}
            if i == 2:
                summary[k] = drift
            if k in SELECT:
                controls(t, i, k)
    emit({'previous_K': COUNTS, 'H_and_K_controls': SELECT, 'all_27_row_and_goal_pairs': len(CHECKED),
          'first_ordinary_K_independent_of_o_in_C': 17, 'C_recovery_after_completed_blocks': summary,
          'least_writes_supported_on_5_and_8': solutions, 'R_interval': 'k <= 2r and r <= 5k',
          'D_exact_hit_for_positive_k': 'n=k',
          'matched_recipient_j_C_at_k0_t0': {'j6_58': '1/3', 'j6_68': '-2/3',
                                            'j7_58': '1/3', 'j7_68': '1/3'},
          'each_H_missing_recent_4j_C': 'next j drive k/3',
          'corrected_68_fires_on_wrong_15_in_C': 'k+n > 0'})


if __name__ == '__main__':
    run()

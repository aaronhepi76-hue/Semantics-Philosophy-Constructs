"""One contact history changes the two uses of the picture differently."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from study import (F, State, active, all_middle, at, check_repeat, cols, d,
                   emit, errors, intercept, ix, mask, put, q, send, series,
                   start, visual, who)

K = ('24', ('', 'o'), ('j', 'h'), '13', ('', '2'), ('l', '7'))
PAIRS = {'U': '23', 'V': '26'}
PICTURES = ('12', '24', '13')


def opening(s):
    result = {}
    for p, initial, yes in zip(('12', '15', '13'), (F(-7, 15), F(11, 30), F(8, 15)), '001'):
        t = start(s, p)
        result[p] = {}
        for pair, change in [('', 0), ('16', 0), ('23', F(-5, 6)), ('26', F(1, 6))]:
            cue = series(t, pair, '13') if pair else send(t, '13')
            a = all_middle(cue)
            assert d(cue, '2') == initial+change
            assert active(a, 'o') == int(yes)
            assert active(a, '2') == int(initial+change > 0)
            result[p][pair or 'direct'] = [str(d(cue, '2')), active(a, 'o'), active(a, '2')]
    return result


def use(t, audit=False):
    senders, receivers, changes = [], [], []
    for cue, src, dest, partner in [('24', 'o', 'h', 'j'), ('13', '2', '7', 'l')]:
        a = send(t, cue)
        u = send(a, '', src)
        v = send(u, partner, dest)
        link = dest+partner
        senders.append(d(a, src))
        receivers.append(d(u, dest))
        changes.append(int(q(v, link)-q(u, link)))
        assert changes[-1] == active(v, dest) == active(u, src)
        if audit:
            cut = send(intercept(u, src), partner, dest)
            assert not active(cut, dest)
            assert cut.loads == u.loads
            assert send(u, partner, dest) == v
            withheld = State(v.pulses, u.loads)
            assert put(withheld, link, q(v, link)) == v
        t = v
    return t, senders, receivers, changes


def each(states, audit=False):
    a = [use(s, audit) for s in states]
    for s, row in zip(states, a):
        assert series(s, *K) == row[0]
    return ([r[0] for r in a], [''.join(str(r[3][i]) for r in a) for i in (0, 1)],
            [r[1] for r in a])


def probe(s):
    return [at(series(s, *(['hj']*4)), 'j', 'h'),
            at(series(s, *(['78']*14)), 'l', '7')]


def controls(starts):
    initial, pair, drives = each(starts, True)
    assert pair == ['110', '011']
    keys = []
    for i, t in enumerate(starts):
        _, _, recv, wrote = use(t, True)
        assert recv == [F(34, 12)*wrote[0], F(11, 60)*wrote[1]]
        # A receiver pulse may happen yet leave no new link.
        y = initial[i]
        old = put(put(y, 'hj', q(t, 'hj')), '7l', q(t, '7l'))
        assert probe(old) == [1, 1]
        assert probe(y) == [1-w for w in wrote]
        assert [12*d(series(y, *(['hj']*4), 'j'), 'h'),
                12*d(series(y, *(['78']*14), 'l'), '7')] == [
                    2-11*wrote[0], 1-11*wrote[1]]
        # The original four 7l additions fail to separate the cases.
        assert 12*d(series(y, *(['7l']*4), 'l'), '7') == -57-11*wrote[1]
        keys.append(probe(y))
    fields = {'C': starts, 'contact': [send(y, '236o') for y in initial],
              'uniform': [series(y, *(['123456789ohjl']*3)) for y in starts]}
    effects = {}
    for key, fields0 in fields.items():
        delta = F(1, 4) if key == 'uniform' else F(1, 3)
        results = {}
        for side in ('both', 'o', '2', 'restore'):
            changed = []
            for i, t in enumerate(fields0):
                if key == 'C' and i < 2:
                    changed.append(t)
                    continue
                v = put(t, 'o2' if side == 'o' else '2o', q(t, '2o')-delta,
                        side in ('o', '2'))
                if side == 'restore':
                    v = put(v, '2o', q(t, '2o'))
                    assert v == t
                changed.append(v)
            out, result, where = each(changed, True)
            expect = ['111', '010' if key == 'C' else '000']
            assert result == [expect[0] if side in ('o', 'both') else '110',
                              expect[1] if side in ('2', 'both') else '011']
            results[side] = result
        effects[key] = results
    return {'probe_h_on_j_and_7_on_l': keys, 'effect_on_hj_then_7l': effects}


def schedule(starts, word):
    current, history = starts, []
    u = v = r = 0
    for letter in word:
        if letter in PAIRS:
            current = [send(y, PAIRS[letter]) for y in current]
            u += letter == 'U'
            v += letter == 'V'
        else:
            assert letter == 'K'
            r += 1
            current, pair, drives = each(current)
            x = r-1+v-5*u
            assert pair == ['110', '011' if 0 <= x <= 5 else '000' if x < 0 else '111']
            for i, (a, b) in enumerate(drives):
                assert a == (F(1, 3) if i < 2 else 0)
                assert b == F((-29 if i == 0 else 1)+5*x, 30)
            history.append([x]+pair)
    return current, history


def all_words(starts):
    tested = rounds = 0
    rows = {}
    for n in range(1, 7):
        for letters in product('KUV', repeat=n):
            if 'K' not in letters:
                continue
            out, history = schedule(starts, 'K'+''.join(letters))
            tested += 1
            rounds += len(history)
            for t, p, base in zip(out, PICTURES, starts):
                row = t.loads[ix('o')]
                assert row == base.loads[ix('o')]
                if row not in rows:
                    assert not errors(t, p)
                    rows[row] = cols(p)
                else:
                    assert rows[row] == cols(p)
    return dict(words=tested, rounds=rounds, distinct_outlet_rows=len(rows),
                all_27_immediate_comparisons='exact')


def path(starts):
    words = ('KUKVK', 'KVKUK')
    result = {}
    for tail in ('', 'VK'):
        (a, h), (b, g) = [schedule(starts, w+tail) for w in words]
        for t, u, delta in zip(a, b, [0, 1, 1]):
            assert t.loads[ix('o')] == u.loads[ix('o')]
            assert t.loads[ix('2')] == u.loads[ix('2')]
            assert q(u, '7l') == q(t, '7l')+delta
            assert put(u, '7l', q(t, '7l')) == t
        result[words[0]+tail] = h
        result[words[1]+tail] = g
    plain, h = schedule(starts, 'K'*7)
    assert h[-2][2] == '011' and h[-1][2] == '111'
    raw = [check_repeat(s, K, 20)['first_failure'] for s in starts]
    assert raw == [(7, 5), None, None]
    blocks = [check_repeat(s, K*5+('23',), 20) for s in starts]
    assert not any(a['first_failure'] for a in blocks)
    # Reverse change and partial restoration.
    a, first, _ = each(starts)
    b, second, _ = each([send(t, 'o4') for t in a])
    c, third, _ = each([series(t, *(['o6']*5)) for t in b])
    assert first == third == ['110', '011'] and second == ['000', '011']
    result['restore_on_one_cue'] = {'patterns': [first, second, third],
                                    'exceptions_after': [errors(t, p) for t, p in zip(c, PICTURES)]}
    result['plain_K_first_failures'] = raw
    result['five_K_then_U_first_failures'] = [a['first_failure'] for a in blocks]
    return result


def run():
    s = visual()
    starts = [series(start(s, p), '23', '26') for p in PICTURES]
    emit({'opening': opening(s), 'controls': controls(starts), 'schedules': path(starts),
          'sweep': all_words(starts)})


if __name__ == '__main__':
    run()

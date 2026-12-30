"""Does actually using both responses together prevent the next comparison?"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from study import (F, GRID, active, at, check_repeat, d, emit, errors, intercept,
                   ix, put, q, send, series, start, unit, visual, who)

PICS = ('12', '15', '13')
K = ('13', ('', '2o'), ('', '4j'))
SEP = ('13', ('', '2'), ('', '4j'), '13', ('', 'o'), ('', '4j'))


def one(s, omit=False, extra=False):
    if extra:
        s = send(s, '13')
    x = send(s, '13')
    pair = send(x, '', '2o')
    if omit:
        pair = put(pair, '2o', q(x, '2o'))
    out = send(pair, '', '4j')
    return out, (who(pair), who(out))


def distinctions(steps):
    a, b, c = [x[1] for x in steps]
    return ['4' in b and '4' not in a, 'j' in c and 'j' not in b]


def exercise(starts):
    for i in ('4', 'j'):
        assert len({s.loads[ix(i)] for s in starts}) == 1
    for t, a, b in zip(starts[1:], '2o', '4j'):
        mid = series(t, *K[:2])
        assert active(send(mid, '', '4j'), b)
        assert not active(send(intercept(mid, a), '', '4j'), b)
        assert send(mid, '', '4j') == series(t, *K)
    trace = []
    current = starts
    for step, word in enumerate([[], ['23'], ['26']*3, ['o3'], ['o6']*2]):
        if step in (2, 4):
            short = [one(series(u, *word[:-1]))[1] for u in current]
            assert not distinctions(short)[int(step == 4)]
        pairs = [one(series(u, *word)) for u in current]
        current = [p[0] for p in pairs]
        outputs = [p[1] for p in pairs]
        if not step:
            assert outputs == [('-', '-'), ('2', '4'), ('2o', '4j')]
        assert distinctions(outputs) == [step != 1, step != 3]
        trace.append({'source_destination': outputs, 'location_column': distinctions(outputs)})
    return trace


def controls(starts):
    results = []
    for p, t in zip(PICS, starts):
        simulated = []
        for mode in ('ordinary', 'omit_2o', 'separate', 'repeat_13'):
            u = t
            for _ in range(2):
                if mode == 'separate':
                    u = series(u, *SEP)
                else:
                    u = one(u, mode == 'omit_2o', mode == 'repeat_13')[0]
            ds = errors(u, p)
            assert bool(ds) == (p == '13' and mode in ('ordinary', 'repeat_13'))
            assert q(u, '4j')-q(t, '4j') == (2 if p == '13' else 0)
            simulated.append((mode, len(ds)))
        results.append(dict(simulated))
    return results


def test_repair(starts):
    # Test each next comparison on its own copy from the indicated point.
    once = [series(s, *K) for s in starts]
    reset = [series(t, '23', 'o369', 'o58') for t in once]
    assert all(not errors(t, p) for t, p in zip(reset, PICS))
    assert distinctions([one(t)[1] for t in reset]) == [False, True]
    assert all(check_repeat(s, K, 30)['first_failure'] is None for s in starts)
    out = {}
    for k in [*range(1, 13), 30]:
        current = [series(s, *(K*k)) for s in starts]
        before = [errors(t, p) for t, p in zip(current, PICS)]
        assert [len(e) for e in before] == [0, 0, 12] and '15' in before[-1]
        for i, s in enumerate(starts):
            assert q(current[i], 'o2') == q(s, 'o2')+k*(i == 2)
        restored = []
        for i, s in enumerate(current):
            # First give the same external sequence while permitting different writes.
            t = series(s, *(('2', ('h', 'o'))*(k-1)))
            assert q(t, 'oh')-q(s, 'oh') == (k-1 if i < 2 else 0)
            t = series(t, *(['o369']*(3*k-2)), *(['o58']*(2*k-1)))
            threshold = F(sum(t.loads[ix('o')]), 6*unit(t))
            assert threshold == k-(F(1, 3) if i < 2 else F(1, 6))
            assert not errors(t, PICS[i])
            restored.append(t)
        answers = [one(t)[1] for t in restored]
        # Two checks left open in the proposal. The independent trial supplied 1hjl.
        assert answers == [one(t)[1] for t in starts]
        assert all(at(t, '1hjl', 'o') != at(b, '1hjl', 'o')
                   for t, b in zip(restored, starts))
        out[k] = {'before': list(map(len, before)), 'after': [0, 0, 0],
                  'both_initial_recipient_comparisons': distinctions(answers),
                  'outside_domain_1hjl': [at(t, '1hjl', 'o') for t in restored]}
    return out


def run():
    s = visual()
    starts = [start(s, p) for p in PICS]
    emit({'five_uses': exercise(starts), 'two_round_mismatches': controls(starts),
          'full_repair': test_repair(starts),
          'initial_on_1hjl': [at(t, '1hjl', 'o') for t in starts]})


if __name__ == '__main__':
    run()

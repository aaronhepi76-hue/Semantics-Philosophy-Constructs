"""Challenge the separation bound on 01 to 12 with ordinary contacts, L low.

The known steady pair increments ou. Try all first helper pulse sets, then
repeated writes with N or a. An early split, a larger fall through the first
nonpositive entry, or a pulse on a tie defeats the respective prediction.
Only the examiner inspects the rows and chooses the cuts.
"""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from twelve import build
from field import drive


def cut(f, k, pair=False):
    base = f.sequence(f.initial, f.prefix(3, 6) + f.suffix(None))[-1]
    sides = f.visit(base, (), f.V)
    centre = f.visit(sides, (), f.V)
    assert (base.pulses, sides.pulses, centre.pulses) == (2, 5, 2)
    assert sides.loads == centre.loads == f.change(base, [('V0', 'V2', 1)]).loads
    assert k >= int(pair)
    return f.change(sides if pair else base, [('V0', 'V2', k - int(pair))])


def entries(f, state):
    # Numerators of both side rows' F values in units of 1/(d * scale).
    values = []
    for i in (0, 2):
        row = state.loads[i]
        total = sum(row)
        terms = [total - f.d * q for q in row]
        assert sum(terms) == terms[i]
        values.extend(x for j, x in enumerate(terms) if j not in (0, 2))
    return values


def inequalities(f):
    least = F(min(entries(f, cut(f, 0))), f.scale * f.d)
    # A distant place joined u twice, both times in a group of n-1.
    assert least == -16 + 4*f.t - F(2, f.n - 2) > -16
    a, b = F(1, 2) - f.t, F(1, f.n - 1) - f.t
    assert 0 < 2*b <= a
    for size in range(3, f.d + 1):  # both sides plus a third, L quiet
        drop = F(1, size - 1) - f.t
        assert drop <= (b if size >= f.n else a)


def two_visits(f, k, pair):
    # First helper pulses can be any subset, represented by forced inputs.
    # Second helpers cannot affect these simultaneous intermediate responses.
    state = cut(f, k, pair)
    start = entries(f, state)
    helpers = f.sites[f.n:-1]
    assert len(helpers) == 11 and f.sites[-1] == 'L'
    levels = (((), ()), ((), f.V), (f.V, ()))
    for forced, mid in levels:
        first = f.visit(state, forced, mid + helpers)
        high = tuple(h for h in helpers if f.lit(first, h))
        assert first == f.visit(state, high + forced, mid)
    splits = 0
    for mask in range(1 << len(helpers)):
        high = tuple(h for j, h in enumerate(helpers) if mask >> j & 1)
        for forced, mid in levels:
            first = f.visit(state, high + forced, mid)
            assert first.pulses & 5 in (0, 5)
            if mid and first.pulses & 5 and min(start) > 0:
                assert not pair
            now = entries(f, first)
            fall = max(x-y for x, y in zip(start, now, strict=True))
            denominator = f.n - 1 if forced else 2
            assert (fall + f.scale)*denominator <= f.d*f.scale
            second = f.visit(first, (), f.V)
            if first.pulses == 0:
                assert second.pulses == 0
            if second.pulses & 5 in (1, 4):
                assert min(now) <= 0
                assert 2*(f.d - 2) >= 4*(k - 21*f.d)
                splits += 1
    assert splits == (59 if k == 0 else 0)
    return splits


def repeat(f, k, helper):
    state = cut(f, k)
    start = entries(f, state)
    assert min(start) >= (k - 21*f.d)*f.scale > 0
    crossed = None
    for visit in range(2, 2*k + 1, 2):
        reset = f.visit(state, helper, ())
        assert reset.loads == state.loads
        signs = ''.join('+' if x > 0 else '-' if x < 0 else '0'
                        for x in (drive(reset, 0), drive(reset, 2)))
        state = f.visit(reset, helper, f.V)
        sides = state.pulses & 5
        assert sides == (signs[0] == '+') + 4*(signs[1] == '+')
        if sides != 5:
            assert crossed and crossed < visit
            assert visit*(f.d - 2) >= 4*(k - 21*f.d)
            assert f.visible(state) == sides
            return visit, signs
        if crossed is None:
            now = entries(f, state)
            fall = max(x-y for x, y in zip(start, now, strict=True))
            assert 4*fall <= (visit + 1)*(f.d - 2)*f.scale
            if min(now) <= 0:
                crossed = visit
    raise AssertionError('both sides still firing')


def main():
    for n in range(16, 26):
        for rounded in (False, True):
            inequalities(build(n, rounded))
    result = {}
    for rounded in (False, True):
        f = build(16, rounded)
        splits = [two_visits(f, k, pair) for k, pair in
                  ((0, False), (580, False), (580, True))]
        # After 40 paired writes with N, u has (k-639)/27 plus rounding,
        # o one further 27th. Either or both can cease responding.
        ties = [repeat(f, k, 'N') for k in (638, 639, 640)]
        assert ties == ([(82, '+-'), (84, '--'), (84, '--')] if rounded
                        else [(82, '0-'), (82, '+0'), (84, '--')])
        late = [repeat(f, k, 'a') for k in (10000, 10025)]
        assert late == [(1612, '-+'), (1616, '-+')]
        excess = [v - 4*k//25 for (v, _), k in zip(late, (10000, 10025), strict=True)]
        result['rounded' if rounded else 'exact'] = {
            'splits_per_6144': splits, 'N_638_639_640': ties,
            'a_10000_10025': late, 'visits_above_4k_over_25': excess}
    print(json.dumps({'inequality_n_inclusive': [16, 25], 'probe_n': 16,
                      'cuts': ['0 i', '580 i', '580 ou'], **result}, sort_keys=True))


if __name__ == '__main__':
    main()

"""Checks of four restrictions in the account, after the first readings."""
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import bits, on, frame, emit, force, blank, change, changed_edges
from comparison import prepared, detailed
from growth import larger, probe, mask, response, six, H
from images import nine, present
from installation import PICTURES, X, V, relay


def contact():
    stages = [larger(col)[0] for col in (False, True)]
    cue = bits(0, 6, 7)
    def read(s, p):
        z = probe(s, p)
        return [z['drive_1'], int(1 in z['on'])]
    def pair(a, b, p=cue):
        return [read(a, p), read(b, p)]
    trace = [pair(*states) for states in zip(*stages, strict=True)]
    assert trace[0] == [['-7/15', 0]]*2
    assert trace[-2] == [['-17/35', 0], ['-1/5', 0]]
    assert trace[-1] == [['-3/35', 0], ['1/5', 1]]
    omissions = [pair(*(larger(col, (i,))[0][-1] for col in (False, True)))
                 for i in (1, 2)]
    assert omissions == [trace[-1], [['1/15', 1]]*2]
    new, tested = [], 0
    for size in range(4):
        for subset in combinations(range(16), size):
            p = bits(*subset)
            tested += 1
            early = [read(st[0], p)[1] for st in stages]
            late = [read(st[-1], p)[1] for st in stages]
            if early[0] == early[1] and late[0] != late[1]:
                new.append([i+1 for i in on(p)])
    assert new == [[1, 7, 8], [1, 10, 14]]
    history = [st[-2] for st in stages]
    timed = []
    for t in range(5):
        row = pair(*history)
        assert [Fraction(z) for z, _ in row] == [Fraction(z)+Fraction(2*t, 15)
                                                  for z, _ in trace[-2]]
        timed.append(row)
        history = [frame(s, bits(0, 15)) for s in history]
    assert [[a[1], b[1]] for a, b in timed] == [[0,0], [0,0], [0,1], [0,1], [1,1]]
    return dict(stages=trace, omission_of_first_or_second=omissions,
                probes_through_three=tested, newly_distinguishing=new,
                branch_without_balance_after_0_to_4_contacts=timed)


def count():
    def predicted(t, order):
        remain = 6*t
        word = ''
        for block in order:
            word += str(int(remain > 0))
            remain -= 9 if len(block) == 1 else 4
        return word
    tests = 0
    for t in range(5):
        for order in permutations(H):
            assert predicted(t, order) == six(order, start=t)[3]['gates']
            tests += 1
    paths = {}
    for last in ('xc', 'xg'):
        s = force(blank(6), [mask('xc'), mask(last), 0])
        word = ''
        for block in H:
            s = frame(frame(s, mask('g')), mask('g'+block), mask('x'))
            word += str(int(bool(s.pulses & mask('x'))))
            s = frame(s)
        paths[last] = [word, response(s)]
    assert paths == {'xc':['1100','b'], 'xg':['0000','ab']}
    return dict(orders_checked=tests, size_control=paths)


def uses():
    two = detailed(prepared(2), '12', '36')
    assert two[1:] == ['-10/33', 0]
    cases = {}
    for first in ('45', '78', '48'):
        cases[first] = data = {}
        for swap in ('', '78'):
            s = nine(swap=swap)
            ports = []
            for pic in (first, *PICTURES[1:]):
                _, s = present(s, pic, True)
                ports.append(s.pulses)
            data[swap or 'A'] = dict(ports=ports, connected=not relay(ports, X, V)[-1][2],
                                     later={q:present(s, q, True)[1].pulses for q in
                                            ('45','46','78','79','48','57')})
        a, alt = data['A'], data['78']
        assert a['connected'] and alt['connected'] == (first != '48')
        if first != '48':
            assert a['ports'] == alt['ports']
        else:
            # First pass wrongly extended the agreement on fresh 45 and 78
            # to this third, already rejected, preparation.
            assert not any(alt['later'].values())
            continue
        for q in a['later']:
            if q in ('48', '57'):
                assert [a['later'][q], alt['later'][q]] == [1, 0]
            else:
                assert a['later'][q] == alt['later'][q]
    before = nine(swap='78')
    mid, after = present(before, '48', True)
    assert mid.pulses == bits(1, 2)
    assert set(changed_edges(before, after)) == {(1, 2), (3, 7)}
    repair = change(after, {(1,2): before.loads[1][2]})
    line = [present(s, '45', True)[1].pulses for s in (before, after, repair)]
    assert line == [1, 0, 1]
    return dict(two_helpers_12_36=two, third_preparation=cases,
                swap78_45_before_48_after_48_after_restoring_23=line)


if __name__ == '__main__':
    emit(dict(scope=contact(), admission=count(), installation=uses()))

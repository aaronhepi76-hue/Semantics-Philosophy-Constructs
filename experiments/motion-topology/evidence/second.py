"""Repeat a delivery, or substitute one unrelated contact, using changed rows."""
from fractions import Fraction
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from physical import Board, Run, SQUARES, P, Q, CENTRE

D = 'D', CENTRE, 'r'
Y = 'Y', Q, 'r'
HELPERS = ('helper', 'early')


def response(r):
    return {'D': D in r.delivery, 'Y': Y in r.answer,
            'D_drive': r.delivery_drive, 'Y_drive': r.answer_drive,
            'recalled': r.size, 'arriving': r.delivery_size}


def isolated(prev, cue):
    r = prev.continue_from_here()
    r.visit([(cue,)] if cue else ())
    answer, reading = r.visit((), r.b.group['Y',], monitor=Y)
    return Y in answer, reading


def main():
    b = Board(SQUARES)
    d = b.n - 1
    form = Run(b).form({P}, set(b.E) - {P}, b.L)
    intact_state = form.state
    ordinary = form.continue_from_here().read(watch=D)
    without = form.continue_from_here().read(watch=D, omit=D)
    again = form.continue_from_here().read(watch=D)
    assert ordinary.state == again.state and form.state == intact_state
    assert ordinary.answer | {Y} == without.answer and Y not in ordinary.answer
    assert ordinary.delivery | {D} == without.delivery and D not in ordinary.delivery
    assert (ordinary.delivery_drive, ordinary.answer_drive) == ('0', '0')
    assert (without.delivery_drive, without.answer_drive) == ('1', '1')
    assert (without.size, len(without.answer)) == (6, 7)
    repeat = without.continue_from_here().read(watch=D)
    assert D in repeat.delivery and Fraction(repeat.delivery_drive) == Fraction(6, d)
    assert repeat.answer == without.answer
    quiet = without.continue_from_here().read(watch=D, silent=D)
    assert quiet.delivery == ordinary.delivery and quiet.answer == without.answer
    assert Fraction(quiet.answer_drive) == Fraction(9, d)
    result = {'from_one_pre_delivery_state': {
        'original': response(ordinary), 'term_omitted': response(without),
        'term_restored': response(again), 'restored_full_state_matches': True},
        'read_again_after_omission': response(repeat),
        'read_again_but_silence_D': response(quiet),
        'helper_comparison': [], 'isolated': [], 'd': d}
    for first in HELPERS:
        for omission in (False, True):
            prior = form.continue_from_here().read(
                watch=D, omit=D if omission else None, receiver_helper=first)
            assert prior.answer == (without if omission else ordinary).answer
            assert D in prior.delivery if omission else D not in prior.delivery
            count = len(prior.answer) + 1
            for second in HELPERS:
                r = prior.continue_from_here().read(
                    watch=D, silent=D, delivery_helper=second)
                expected = Fraction(0)
                if omission:
                    expected = Fraction(9, d) - Fraction(int(first == second), count-1)
                assert r.delivery == ordinary.delivery
                assert r.delivery_size == 9 and r.answer - {Y} == ordinary.answer
                assert Fraction(r.answer_drive) == expected
                assert (Y in r.answer) == (omission and first != second)
                result['helper_comparison'].append({
                    'omitted_at_first': omission, 'first': first,
                    'second': second, 'red_again': Y in r.answer, 'drive': r.answer_drive})
            for probe in (*HELPERS, 'alone', None):
                present, actual = isolated(prior, probe)
                expected = Fraction(0)
                if omission and probe:
                    expected = Fraction(1, d) - Fraction(int(first == probe), count-1)
                assert Fraction(actual) == expected and (expected > 0) == present
                result['isolated'].append({
                    'omitted_at_first': omission, 'first': first,
                    'single_pulse': probe, 'red': present, 'drive': actual})
    return result


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))

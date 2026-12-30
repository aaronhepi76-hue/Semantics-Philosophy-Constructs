"""Examiner operations. The only ordinary transition is the old field.step."""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache

from bench import (State, all_middle, blank, change, drive, emit, frame,
                   label, on, scale)

NAMES = '123456789ohjl'


def ix(a):
    return NAMES.index(a)


@lru_cache(None)
def mask(s):
    assert len(s) == len(set(s))
    return sum(1 << ix(a) for a in s)


def who(s):
    return label(s.pulses, NAMES)


def active(s, a):
    return int(bool(s.pulses & mask(a)))


def unit(s):
    return scale(len(s.loads))


def q(s, ab):
    a, b = ab
    return F(s.loads[ix(a)][ix(b)], unit(s))


def d(s, a):
    return F(drive(s, ix(a)), unit(s) * (len(s.loads)-1))


def put(s, ab, amount, directed=False):
    """Examiner edit of the load read by a from b, normally also its reverse."""
    a, b = map(ix, ab)
    v = F(amount) * unit(s)
    assert v >= 0 and int(v) == v
    if not directed:
        return change(s, {(a, b): int(v)})
    rows = list(s.loads)
    rows[a] = rows[a][:b] + (int(v),) + rows[a][b+1:]
    return State(s.pulses, tuple(rows))


def intercept(s, a):
    """Examiner intervention after the increment, before the next receiver."""
    return State(s.pulses & ~mask(a), s.loads)


def send(s, high='', mid=''):
    return frame(s, mask(high), mask(mid))


def series(s, *contacts):
    for h in contacts:
        s = send(s, h) if isinstance(h, str) else send(s, *h)
    return s


def at(s, cue, site):
    return active(send(send(s, cue), '', site), site)


def record(s, word):
    """Run one proposed block and keep actual intermediate tests."""
    trace, tests = [], []
    for step, item in enumerate(word):
        high, mid = (item, '') if isinstance(item, str) else item
        for a in mid:
            tests.append((step, a, d(s, a)))
        s = send(s, high, mid)
        trace.append(who(s))
    return s, trace, tests


def repeat(s, word):
    """Predict the first failed pulse set by the fixed-trace drift argument.

    All intermediate drives on the proposed trace are affine in the
    zero-based repetition. Return the first failure as a one-based pair
    (repetition, frame), or None if the entire trace repeats indefinitely.
    """
    assert word and isinstance(word[0], str)
    end, trace, tests = record(s, word)
    delta = tuple(tuple(b-a for a, b in zip(x, y))
                  for x, y in zip(s.loads, end.loads))
    drift, earliest = [], None
    for step, site, first in tests:
        slope = d(State(mask(trace[step-1].replace('-', '')), delta), site)
        drift.append((step+1, site, str(first), str(slope)))
        if first > 0 and slope < 0:
            # First r >= 1 with first + r*slope <= 0
            fail = -((-first) // (-slope))
        elif first <= 0 and slope > 0:
            fail = (-first) // slope + 1
        else:
            continue
        earliest = min(earliest or (fail+1, step+1), (fail+1, step+1))
    return dict(trace=trace, drives=drift, first_failure=earliest)


def check_repeat(s, word, rounds):
    prediction = repeat(s, word)
    target = prediction['first_failure']
    found = None
    for r in range(1, rounds+1):
        s, trace, tests = record(s, word)
        if trace != prediction['trace']:
            found = (r, next(i for i, (a, b) in enumerate(zip(trace, prediction['trace']), 1)
                             if a != b))
            break
    assert found == (target if target and target[0] <= rounds else None)
    return prediction


def visual():
    """Repeat representation/comparison.py preparation with explicit labels."""
    choices = [[''] + [''.join(p) for p in combinations(col, 2)]
               for col in ('147', '258', '369')]
    pics = [''.join(x) for x in product(*choices)]
    assert len(pics) == 64
    pairs = [a+b for a in 'hjl' for b in '123456789']
    return series(blank(13), *pics, *(5*pairs), 'oh', '')


def start(s, picture):
    t = all_middle(send(s, picture))
    assert who(t) == {'12': '369o', '24': '369o', '15': '369o', '13': '258o'}[picture]
    return t


def cols(p):
    return {ix(a) % 3 for a in p}


GRID = tuple(a+b for a, b in combinations('123456789', 2) if len(cols(a+b)) == 2)
assert len(GRID) == 27


def errors(s, original):
    """Each next presentation is on a fresh fork. Domain is the 27 pictures."""
    return [pair for pair in GRID if at(s, pair, 'o') != (cols(original) == cols(pair))]


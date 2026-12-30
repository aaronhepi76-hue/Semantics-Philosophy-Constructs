"""Shared investigator operations for the new 27-picture comparisons.
The ordinary transition, contact preparation and state are those of sharing-and-loss.
"""
from functools import lru_cache
from itertools import product
from study import (F, GRID, State, active, cols, d, emit, ix, mask, put, q, send,
                   series, start, unit, visual, who)
from field import drive

PRIOR = (0, 1, 2, 3, 8, 12, 13, 14, 15, 16, 17, 22, 24, 30, 42, 60)
PICS = ('12', '15', '13')
G = '235678j'
R = ('13', ('58', 'o'))
PRELUDE = ('45', '46', 'j6')
K = ('13', ('', '2o'), ('', '4j'))
H = ('13', ('58', '2o'), ('', '4j'))
TAILS = {
    'K': 2*R+(G, G),
    'H': (G, G),
    'four': ('j6', 'j5678hl', G, G),
    'six': ('j6', 'j6', G, G, G, G),
    'first': ('1349', ('6', 'j'), '456', G, G),
    'conditional': ('134h', ('6', 'j'), '456', G, G)
}
N = len(GRID)
EXPECTED = tuple(tuple(int(cols(a) == cols(p)) for a in GRID) for p in PICS)
assert len(GRID) == 27 and [sum(v) for v in EXPECTED] == [9, 9, 9]


def word(name):
    return (K if name == 'K' else H)+TAILS[name]


@lru_cache(None)
def initial():
    s = visual()
    assert q(s, '4j') == q(s, '9j') == 5 and q(s, 'hj') == 0
    return tuple(start(s, p) for p in PICS)


@lru_cache(None)
def base(i, k, helper=True):
    s = series(initial()[i], *(K*k))
    assert q(s, '4j') == 5+(k if i == 2 else 0)
    return series(s, *PRELUDE) if helper else s


def begin(name, i, k, t=0):
    return series(base(i, k, name != 'K'), *(word(name)*t))


def offer(s, key, yes):
    """After the joint change. Supply the changed pulse to both recipients."""
    p = (s.pulses & ~mask(key)) | (mask(key) if yes else 0)
    return State(p, s.loads)


def profile_witness(s, p, h=True):
    cue = send(s, p)
    before = send(cue, '58' if h else '', '2o')
    out = send(before, '', '4j')
    return {'D2': str(d(cue, '2')), 'Do': str(d(cue, 'o')), 'sent': who(before),
            'D4': str(d(before, '4')), 'Dj': str(d(before, 'j')), 'received': who(out),
            'added4j': int(q(out, '4j') - q(before, '4j'))}


def twelve(s, site):
    # Twelve times the drive, in the exact units of the field.
    return F(drive(s, ix(site)), unit(s))


def label(b, u):
    return ('2' if b else '')+('o' if u else '')


def inputs(s, b, u):
    return offer(offer(s, '2', b), 'o', u)


def card(s):
    return {name: str(q(s, name)) for name in ('4j', 'j2', 'j5', 'j8', 'jo', 'j6', 'j9')}


def widths(s):
    return tuple(twelve(State(mask(group), s.loads), 'j')
                 for group in ('58', '58o', '258', '258o'))

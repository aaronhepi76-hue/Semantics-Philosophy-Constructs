"""One delivery. No shared step, clock, history log or identity label.
The receiver has a persistent common store and local amounts.
"""
from receiving import EMPTY, blank, add, contrast


def start(width):
    return blank(width), EMPTY


def arrive(state, contact, strength):
    rows, waiting = state
    assert 0<=contact<len(rows) and strength in (0,1,2,3)
    prior = rows[contact]
    if not strength:
        waiting = add((waiting, prior))
        after = EMPTY
    else:
        if prior == EMPTY:
            prior, waiting = waiting, EMPTY
        after = add((prior,(1,strength)))
    seen = contrast(strength,prior)
    return seen, (rows[:contact]+(after,)+rows[contact+1:], waiting)

"""An adapter for two real operations of the older worker.

Inputs have the same fixed assignment and tape orientations as the receipt
study. Outputs are the unaltered signed preparation, call and purchase mask.
No scoring, outcome history or truth about the holder is read.
"""
from . import worker as w
from functools import lru_cache


def inspect(terms, i):
    delta = tuple(w.movement(w.TYPES[i], k) for k in w.INNS)
    return delta, (i, tuple(w.consequence(terms[i] + d) for d in delta))


@lru_cache(maxsize=128)
def opening(terms):
    if len(terms) != len(w.PEOPLE) or any(v not in w.TERMS for v in terms):
        raise ValueError('terms')
    return w.opening('Current', (16,16,16), terms, w.IDENTITY,
                     w.IDENTITY, 5, lambda i: inspect(terms, i))


@lru_cache(maxsize=256)
def closing(terms, number):
    events = tuple(inspect(terms,i)[1][1]+(w.consequence(terms[i]),)
                   for i in w.PEOPLE)
    return w.settle(number, events, 5)


def order(terms, number, reply):
    if type(reply) is not bool or number not in w.INNS:
        raise ValueError('a call and an actual reply are required')
    return closing(terms, number)[reply]

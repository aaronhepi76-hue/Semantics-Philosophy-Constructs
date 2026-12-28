"""Examiner's shop. This file makes the records and answers permitted readings."""
from itertools import product
from collections import deque

# These are the examiner's translations. The other process sees the opaque labels only.
ARM, WATER, CATCH, DRY, SIDE = PORTS = ('s4', 's9', 's2', 's7', 's1')
SET, RUN = KEYS = ('k3', 'k0')


def bits(*vals):
    return ''.join(str(int(b)) for b in vals)


def opening(high, side):
    return bits(high, high, 0, 1-high, side)


def device(state, action, kind="turn"):
    a, t, p, d, n = map(int, state)
    if kind not in ('turn', 'fill', 'together', 'arm', 'stay', 'coupled'):
        raise ValueError(kind)
    if action == SET:
        p = 1-p
    elif action == RUN:
        if p:
            if kind in ('arm', 'together'):
                a = 1-a
            if kind in ('turn', 'together'):
                t, d = 1-t, 1-d
            if kind in ('fill', 'coupled'):
                t, d = ((0, 1) if kind == 'coupled' and a and n else (1, 0))
    else:
        raise ValueError(action)
    return bits(a, t, p, d, n)


def book(kind="turn", extra=False):
    entries = []
    for op in KEYS:
        for a, p, side in product(range(2), repeat=3):
            if op == RUN and p and a and not extra:
                continue
            start = bits(a, a, p, 1-a, side)
            end = device(start, op, kind)
            # Component observations, no time-of-delivery verdicts.
            for port, reading in zip(PORTS, end):
                entries.append([op, start, port, int(reading)])
    return dict(ports=list(PORTS), keys=list(KEYS), entries=entries,
                openings=[opening(h, n) for h, n in product(range(2), repeat=2)])


def order(mark, first=ARM, spares=(SIDE, CATCH, DRY)):
    return dict(first=[first, mark], claims=[ARM, WATER], available=list(spares))


def all_real(kind):
    states = {opening(h, n) for h, n in product(range(2), repeat=2)}
    q = deque(states)
    while q:
        state = q.pop()
        for key in KEYS:
            after = device(state, key, kind)
            if after not in states:
                states.add(after)
                q.append(after)
    return sorted(states)


def read(state, port):
    return int(state[PORTS.index(port)])

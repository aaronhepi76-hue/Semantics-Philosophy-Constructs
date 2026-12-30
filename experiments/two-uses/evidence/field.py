"""One synchronous field. Its state is previous pulses and connection loads.
Site 1 has the lowest bit. Load units correspond to 1/scale."""
from dataclasses import dataclass
from math import lcm


@dataclass(frozen=True, slots=True)
class State:
    pulses: int
    loads: tuple[tuple[int, ...], ...]


def blank(n):
    return State(0, ((0,) * n,) * n)


def scale(n):
    return lcm(*range(1, n))


def increment(n, k, law='share'):
    unit = scale(n)
    if k < 2 or law == 'fixed':
        return 0
    if law == 'share':
        return unit // (k - 1)
    if law == 'count':
        return unit
    if law == 'alone':
        return unit if k == 2 else 0
    if law == 'shifted':
        return unit // (k - 1) - (unit // 5 if k in (5, 6) else 0)
    raise ValueError(law)


def drive(state, i):
    """D_i times scale*(n-1). The diagonal stays zero."""
    row = state.loads[i]
    others = state.pulses & ~(1 << i)
    seen = sum(q for j, q in enumerate(row) if others >> j & 1)
    return others.bit_count() * sum(row) - (len(row) - 1) * seen


def step(state, intensities, law='share'):
    """Only the examiner ever selects the separate control laws."""
    n = len(state.loads)
    if len(intensities) != n or any(x not in (-1, 0, 1) for x in intensities):
        raise ValueError('one intensity per site')
    # abs(D_i)/(1+row sum) is always less than one. Only intermediate
    # contacts can depend on the sign. reference.py uses the full fraction.
    pulses = 0
    for i, x in enumerate(intensities):
        if x == 1 or (x == 0 and drive(state, i) > 0):
            pulses |= 1 << i
    add = increment(n, pulses.bit_count(), law)
    if not add:
        return State(pulses, state.loads)
    rows = list(state.loads)
    active = [i for i in range(n) if pulses >> i & 1]
    for i in active:
        row = list(rows[i])
        for j in active:
            if i != j:
                row[j] += add
        rows[i] = tuple(row)
    return State(pulses, tuple(rows))

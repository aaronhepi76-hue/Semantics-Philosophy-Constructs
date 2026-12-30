"""Exact replay of supplied contacts using unordered strengths and row means."""

from fractions import Fraction
from itertools import combinations, zip_longest


def walk(sites, initial_pulses, loads, contacts, miss=None):
    """Yield the new pulses in sites order, updating loads before each yield.

    Supply one nonnegative Fraction (or integer) per pair from combinations(sites, 2).
    Each contact is (high, middle, key). Keys have no effect. An optional
    (one-based contact, sender, recipient) removes one actual arrival at a
    middle site. Exhaust the iterator to check for an out-of-range omission.
    """
    names = set(sites)
    if len(names) != len(sites) or len(names) < 3:
        raise ValueError("need at least three distinct sites")
    if len(set(initial_pulses)) != len(initial_pulses) or set(initial_pulses) - names:
        raise ValueError("invalid starting pulses")
    if loads.keys() != set(combinations(sites, 2)) or any(
            not isinstance(q, (int, Fraction)) or q < 0 for q in loads.values()):
        raise ValueError("need one exact nonnegative strength per pair")
    rows = {i: {} for i in sites}
    for a, b in loads:
        rows[a][b] = rows[b][a] = (a, b)

    pulses = initial_pulses
    pending = tuple(miss) if miss is not None else None
    for tick, (high, middle, _) in enumerate(contacts, 1):
        firing = set(high)
        present = firing.union(middle)
        if len(present) != len(high) + len(middle) or present - names:
            raise ValueError(f"invalid intensities at contact {tick}")
        sender = recipient = None
        if pending is not None and tick == pending[0]:
            _, sender, recipient = pending
            if (len(sender) != 1 or sender not in pulses or len(recipient) != 1
                    or recipient not in middle or sender == recipient):
                raise ValueError(f"no such arrival at contact {tick}")
            pending = None

        # Every listener uses the same previous state. Strong and low inputs
        # force their outputs because the normalised contribution is below 1
        # in absolute value. Only the sign matters at intermediate intensity.
        for i in middle:
            row = rows[i]
            mean = Fraction(sum(loads[pair] for pair in row.values()), len(row))
            current = sum(mean - loads[row[j]] for j in pulses
                          if j != i and not (i == recipient and j == sender))
            if current > 0:
                firing.add(i)
        pulses = ''.join(i for i in sites if i in firing)
        if len(pulses) >= 2:
            share = Fraction(1, len(pulses) - 1)
            for pair in combinations(pulses, 2):
                loads[pair] += share
        yield pulses
    if pending is not None:
        raise ValueError("omission outside contact list")
    return loads


def compare(sites, initial_pulses, loads, contacts, expected, miss=None):
    """Compare each (pulses, loads) after the contact. Return the final loads.

    With a common start, comparing every successive strength checks each gain.
    """
    replay = walk(sites, initial_pulses, loads, contacts, miss)
    end = object()
    for tick, (pulses, record) in enumerate(zip_longest(replay, expected, fillvalue=end), 1):
        if pulses is end or record is end:
            raise AssertionError(f"length mismatch at contact {tick}")
        other_pulses, other_loads = record
        if pulses != other_pulses:
            raise AssertionError(f"contact {tick} pulses {pulses!r} != {other_pulses!r}")
        if loads != other_loads:
            pairs = sorted(loads.keys() | other_loads.keys())
            diff = {p: (loads.get(p), other_loads.get(p)) for p in pairs
                    if loads.get(p) != other_loads.get(p)}
            raise AssertionError(f"contact {tick} strengths {diff}")
    return loads

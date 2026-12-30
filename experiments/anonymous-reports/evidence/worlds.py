"""Physical examiner for AB CD EF GH. No receiver or inference rule is used.

A record holds the four strings of reports, in order within each pair. Silence
is ''. The two possible ticks for a lone return have the same eligible places.
Here they have already been collapsed into one case.
"""
from itertools import combinations, product


def records():
    return product(("", "0", "1", "00", "01", "10", "11"), repeat=4)


def signals():
    return ("".join(s) for s in product("01", repeat=8) if s.count("0") == 4)


def arrangements(signal):
    """Assign all eight hidden bits before choosing any deliveries."""
    assert len(signal) == 8 and signal.count("0") == signal.count("1") == 4
    kinds = [[i for i, mark in enumerate(signal) if mark == g] for g in "01"]
    for x, y in product(*(combinations(kind, 2) for kind in kinds)):
        zeros = x + y
        yield "".join("0" if i in zeros else "1" for i in range(8))


def deliveries(bits, i):
    """Possible local records and the corresponding actual senders."""
    for senders in ((), (i,), (i+1,), (i, i+1), (i+1, i)):
        yield "".join(bits[j] for j in senders), tuple(1 << j for j in senders)


def table(signal):
    """Map each feasible record to two tuples of separate possibilities.

    Origin masks in receipt order use bits 0 through 7 for A through H.
    Value masks in place order use 1 for zero, 2 for one, 3 for either.
    A combination of choices from these sets need not be a possible world.
    """
    possible = {}
    histories = 0
    for bits in arrangements(signal):
        values = tuple(1 << int(v) for v in bits)
        for a, b, c, d in product(*(deliveries(bits, i) for i in range(0, 8, 2))):
            histories += 1
            # Collect by visible record only. Keep the true senders in the
            # examiner's answer, including both orders of two equal readings.
            record = a[0], b[0], c[0], d[0]
            senders = a[1] + b[1] + c[1] + d[1]
            if record not in possible:
                possible[record] = list(senders), list(values)
                continue
            origins, covered = possible[record]
            for j, source in enumerate(senders):
                origins[j] |= source
            for i, value in enumerate(values):
                covered[i] |= value
    assert histories == 36 * 5**4
    return {r: (tuple(origins), tuple(covered))
            for r, (origins, covered) in possible.items()}

"""Four arrivals, one later pin at place 1, then independent local pulses.

Run with python3 -ISB circuit.py. Places are numbered from 1 in the report.
The two strings for place 3 give results for pins 0 and 1 respectively.
Within each string the bits mean pass pulse 0, pass pulse 1.

Each step reads old bits, evaluates fixed NAND wiring and commits together.
The caller supplies the contact order and one active inlet. Loops in the
receiver repeat identical wiring at fixed positions. The three deliveries
12, 13, 14 carry the closed comparison bits to the pin step. On the bench
each delivery independently admits either bit, even if the resulting triple
could not be produced by balanced arrivals.
"""

import json
from itertools import permutations, product


BITS = (0, 1)
INLETS = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
QUIET = (0, 0, 0, 0)


def nand(x, y):
    return 1 - x * y


def neg(x):
    return nand(x, x)


def both(x, y):
    return neg(nand(x, y))


def equal(x, y):
    return nand(nand(x, y), nand(neg(x), neg(y)))


def choose(control, x, y):
    return nand(nand(control, x), nand(neg(control), y))


def arrival(old, inlet, signal):
    first, r12, r13, r14 = old
    a1, a2, a3, a4 = inlet
    match = equal(first, signal)
    # The last comparison uses the old first bit, cleared on that same step.
    return (choose(a4, 0, choose(a1, signal, first)),
            choose(a2, match, r12), choose(a3, match, r13), choose(a4, match, r14))


def use(old, deliveries, pin1, pulses, bit):
    """A pin writes enables. A pulse tests an old enable without writing."""
    opposite = neg(bit)
    offered = ((opposite, bit),) + tuple(
        (choose(link, bit, 1), choose(link, opposite, 1)) for link in deliveries
    )
    new = tuple((choose(pin1, a, x), choose(pin1, b, y))
                for (a, b), (x, y) in zip(offered, old, strict=True))
    effects = tuple(both(inlet, choose(bit, y, x))
                    for inlet, (x, y) in zip(pulses, old, strict=True))
    return new, effects


# Examiner and test bench. The receiver above never sees a source order.
def prepare(signals):
    state = QUIET
    for i, (inlet, signal) in enumerate(zip(INLETS, signals, strict=True)):
        state = arrival(state, inlet, signal)
        assert state[0] == (signals[0] if i < 3 else 0)
        assert state[1:] == tuple(int(j <= i and signals[j] == signals[0])
                                  for j in (1, 2, 3))
    return state[1:]


def exercise(deliveries, pin):
    enabled, effects = use(((1, 1),) * 4, deliveries, 1, QUIET, pin)
    assert effects == QUIET
    state = enabled
    observed = []
    for i, inlet in enumerate(INLETS):
        pair = []
        for kind in BITS:
            # No comparison or pin is supplied again during the pulses.
            state, effects = use(state, (0, 0, 0), 0, inlet, kind)
            assert state == enabled
            assert effects == tuple(active * enabled[i][kind] for active in inlet)
            pair.append(effects[i])
        observed.append(tuple(pair))
    return tuple(observed)


def source_orders():
    """All four distinct departures once each, with either fixed renaming."""
    for order in permutations(product(BITS, repeat=2)):
        for flip in BITS:
            yield (tuple(mark ^ flip for mark, value in order),
                   tuple(value for mark, value in order))


def string(bits):
    return "".join(map(str, bits))


def one_toggle(bit):
    # Separate counterexample. A selector sends one toggle to just one sink.
    sinks = [0, 1]
    destination = (1, 0)[bit]
    sinks[destination] = neg(sinks[destination])
    assert sinks == [bit, bit]
    return dict(input=bit, destination=destination + 1, sinks=string(sinks))


def main():
    for x, y in product(BITS, repeat=2):
        assert nand(x, y) == int(not (x and y))
        assert equal(x, y) == int(x == y)
        assert both(x, y) == (x & y)
        assert choose(0, x, y) == y and choose(1, x, y) == x

    orders = list(source_orders())
    words = sorted({signals for signals, values in orders})
    assert len(orders) == 48 and len(words) == 6
    closed = {signals: prepare(signals) for signals in words}
    assert len(set(closed.values())) == 3
    results = {}
    changes = 0
    for signals, links in closed.items():
        place3 = []
        for pin in BITS:
            ordinary = exercise(links, pin)
            fits = [row for word, row in orders if word == signals and row[0] == pin]
            assert len(fits) == 4
            expected = tuple(tuple(int(v in column) for v in BITS) for column in zip(*fits))
            assert ordinary == expected
            place3.append(string(ordinary[2]))

            for target in (1, 2, 3):  # zero-based places 2, 3, 4
                edited = list(links)
                edited[target - 1] ^= 1
                changed = exercise(edited, pin)
                # Just the pin's own value at the edited destination changes.
                differences = [(i, v) for i in range(4) for v in BITS
                               if changed[i][v] != ordinary[i][v]]
                assert differences == [(target, pin)]
                assert exercise(links, pin) == ordinary
                changes += 1
        results[string(signals)] = dict(links=string(links), place3=place3)
    assert changes == 36

    # Same first pin and pulses. Change delivery 13 alone, then exchange two
    # whole valid patterns as a separate control. Show both restorations.
    a, b = closed[(0, 1, 0, 1)], closed[(0, 1, 1, 0)]
    cut = (a[0], 0, a[2])
    sequence = (a, cut, a, b, a)
    replay = [exercise(links, 0) for links in sequence]
    assert [string(row[2]) for row in replay] == ["01", "11", "01", "11", "01"]
    assert [string(row[3]) for row in replay] == ["11", "11", "11", "01", "11"]
    report = dict(source_orders_with_convention=len(orders), records=results,
                  place3_pulses=len(words) * 2 * 2, single_edits_restored=changes,
                  pin0_replay=[dict(links=string(links), passes=list(map(string, row)))
                               for links, row in zip(sequence, replay, strict=True)],
                  one_toggle=[one_toggle(bit) for bit in BITS])
    print(json.dumps(report, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()

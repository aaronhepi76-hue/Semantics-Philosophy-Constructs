"""Delayed local delivery with the allowed complete rows supplied at installation.

Sites are numbered from 1. The experimenter alone administers further pins,
chooses queue order, and decides when to compare with the outside calculation.
"""

import json
from collections import deque
from itertools import product


class Site:
    """One bit per installed row. Only a contact here can clear a live bit."""

    def __init__(self, name, outgoing, rows):
        self.name = name
        self.outgoing = outgoing
        self.heard = {}
        self.live = (1 << len(rows)) - 1
        self.matches = {
            (i, v): sum(1 << k for k, row in enumerate(rows) if row[i - 1] == v)
            for i in range(1, len(rows[0]) + 1) for v in (0, 1)
        }

    def receive(self, origin, value):
        if origin in self.heard:
            assert self.heard[origin] == value
            return None  # already forwarded, including a return around a cycle
        self.heard[origin] = value
        self.live &= self.matches[origin, value]
        return [(self.name, dest, origin, value) for dest in self.outgoing]

    def contents(self):
        return tuple(v for v in (0, 1) if self.live & self.matches[self.name, v])


class Network:
    """The queue models wires. A site has no access to it or to its peers."""

    def __init__(self, rows, edges):
        self.sites = {
            i: Site(i, tuple(t for s, t in edges if s == i), rows)
            for i in range(1, len(rows[0]) + 1)
        }
        self.waiting = deque()
        self.delivered = self.duplicates = 0

    def pin(self, i, value):
        self.waiting.extend(self.sites[i].receive(i, value))

    def deliver(self, newest=False):
        _, dest, origin, value = self.waiting.pop() if newest else self.waiting.popleft()
        self.delivered += 1
        sends = self.sites[dest].receive(origin, value)
        if sends is None:
            self.duplicates += 1
        else:
            self.waiting.extend(sends)

    def drain(self, newest=False):
        while self.waiting:
            self.deliver(newest)

    def contents(self):
        return tuple(site.contents() for site in self.sites.values())


# Everything below belongs to the experimenter.
ORDERS = (
    "pins by ascending site, then FIFO",
    "pins by ascending site, then LIFO",
    "pins by descending site, one FIFO step after each pin, then FIFO",
)
RING = ((1, 2), (2, 3), (3, 1))
TRIPLES = tuple(product((0, 1), repeat=3))


def replay(rows, edges, pins, order):
    net = Network(rows, edges)
    for i, v in reversed(pins) if order == 2 else pins:
        net.pin(i, v)
        if order == 2 and net.waiting:
            net.deliver()
    net.drain(newest=order == 1)
    return net


def required(rows, pins):
    surviving = [row for row in rows if all(row[i - 1] == v for i, v in pins)]
    return tuple(tuple(sorted({row[j] for row in surviving})) for j in range(len(rows[0])))


def sweep(preparations, edges, budget, compatible_only=False):
    patterns = [
        tuple((i, v) for i, v in enumerate(p, 1) if v is not None)
        for p in product((None, 0, 1), repeat=3) if 3 - p.count(None) <= budget
    ]
    fits = conflicts = omitted_failures = deliveries = duplicates = 0
    matched = 0
    for rows in preparations:
        for pins in patterns:
            want = required(rows, pins)
            if want[0]:
                fits += 1
            else:
                conflicts += 1
            for order in range(len(ORDERS)):
                net = replay(rows, edges, pins, order)
                deliveries += net.delivered
                duplicates += net.duplicates
                got = net.contents()
                if compatible_only and not want[0]:
                    # Negative control. The isolated free third site misses both conflicts.
                    assert got == ((), (), (0, 1))
                    omitted_failures += got != want
                else:
                    if got != want:
                        raise AssertionError((rows, edges, pins, order, want, got))
                    matched += 1
                if edges == RING:
                    assert (net.delivered, net.duplicates) == (3 * len(pins), len(pins))
    return {
        "preparations": len(preparations),
        "patterns_per_preparation": len(patterns),
        "fitting_cases_per_order": fits,
        "conflicts_per_order": conflicts,
        "runs": (fits + conflicts) * len(ORDERS),
        "matched_required_runs": matched,
        "missed_conflicts_outside_job": omitted_failures,
        "wire_deliveries": deliveries,
        "duplicates_suppressed": duplicates,
    }


def parity_example():
    rows = tuple(row for row in TRIPLES if sum(row) % 2 == 0)
    pins = ((1, 0), (3, 1))
    want = required(rows, pins)

    def observe(net):
        site = net.sites[2]
        return {
            "heard": " then ".join(f"{i}={v}" for i, v in site.heard.items()),
            "possible": site.contents(),
        }

    observed = []
    for order in range(len(ORDERS)):
        net = replay(rows, RING, pins, order)
        assert net.contents() == want
        observed.append(observe(net))
    assert observed[0] != observed[1]

    held = Network(rows, RING)
    held.pin(1, 0)
    held.drain()
    assert held.contents() == required(rows, pins[:1])
    before = observe(held)
    held.pin(3, 1)
    assert list(held.waiting) == [(3, 1, 3, 1)]
    assert observe(held) == before
    held.deliver()  # now at the relay, still unheard at 2
    assert list(held.waiting) == [(1, 2, 3, 1)]
    assert observe(held) == before
    held.drain()
    assert held.contents() == want

    cut = replay(rows, ((1, 2), (2, 3)), pins, 0)
    assert observe(cut) == before and cut.contents()[1] != want[1]
    restored = replay(rows, RING, pins, 0)
    assert restored.contents() == want
    return {
        "required_at_2": want[1],
        "settled_at_2_by_order": observed,
        "while_3_to_1_held_and_after_first_hop": before,
        "after_release_and_forwarding": observe(held),
        "fresh_without_3_to_1": observe(cut),
        "fresh_with_3_to_1_restored": observe(restored),
    }


def main():
    preparations = [
        tuple(row for j, row in enumerate(TRIPLES) if mask & (1 << j))
        for mask in range(1, 1 << len(TRIPLES))
    ]
    equality = tuple(row for row in TRIPLES if row[0] == row[1])
    pair = ((1, 2), (2, 1))
    report = {
        "orders": ORDERS,
        "cycle_1231_all_nonempty_binary_triple_relations_b3": sweep(preparations, RING, 3),
        "equality_12_free_3_b2_compatible_pair_only": sweep([equality], pair, 2, True),
        "equality_12_free_3_b2_conflict_pair_plus_2_to_3": sweep([equality], pair + ((2, 3),), 2),
        "even_parity_1=0_3=1_observe_2": parity_example(),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

"""Repeat the short arrangement and expose a strictly limited set of internal events.

This module contains the body, a proposed instrument, and the examiner's records.
Only Instrument's five positions and movement are used by the procedure in observer.py.
"""
from dataclasses import dataclass
from itertools import product

from reconstruct import Comparison, ContactBank, schedule, L, LINK

BITS = (0, 1)
SETUPS = tuple(product(BITS, repeat=5))
VALUES = tuple(product(BITS, repeat=2))


def display(setup, readings):
    # Five independent *external* settings. The pulse duplicated at L can pass
    # one step before or at a request. G has its own input in each of three jobs.
    pulse1, g1, pulse2, g2, g3 = setup
    stream = schedule('short', readings, (9 + pulse1, 9 + pulse2), 1, gate=g3)
    for t, (job, light) in enumerate(stream):
        if t == 27:
            light[0] = g1
        if t == 36:
            light[0] = g2
        yield job, light


class Instrument:
    """The designer supplies the monitoring sites, the windows and the switches.

    A blanked write contact is never copied into a visible register. Sealed
    marks, if available at all, can be read separately only after a request.
    """
    def __init__(self, *, reversed_wires=False, sealed=(), lost=()):
        assert not set(sealed) & set(lost)
        self.reversed = reversed_wires
        self.sealed, self.lost = tuple(sealed), tuple(lost)
        self.slots = [None] * 5
        self.enclosed = {}
        self.job = 0
        self.pending = False
        self.act = None
        self.raised = []
        self.opened = []

    def put(self, slot, bit):
        if slot in self.lost:
            return
        if slot in self.sealed:
            self.enclosed[slot] = bit
        else:
            self.slots[slot] = bit

    def tap(self, start, requested, collected, changed):
        if start:
            self.job += 1
        if self.pending:
            index = (3, 1, 4) if self.reversed else (1, 3, 4)
            self.put(index[self.job-5], int(changed))
            self.pending = False
        if 5 <= self.job <= 7 and requested:
            if self.job != 7:
                self.put(2 * (self.job - 5), int(collected))
            self.pending = True

    def open(self, slot):
        assert self.raised == [slot] and not self.opened
        self.opened.append(slot)
        return self.enclosed[slot]


@dataclass
class Episode:
    probe: Instrument
    motion: int
    events: list
    strengths: list
    sources: list
    terms: list
    snapshots: dict

    def ordinary(self):
        return [(e['move'], e['strokes'], e['heard'], e['rails']) for e in self.events[:49]]


def operate(setup, readings=(0, 1), *, cut=(), inspect=None, before=None,
            mechanism=ContactBank, **sensors):
    """Run a fresh instance of the existing body. No change to its comparison procedure.

    cut removes only a prospective increment on one connection on that step.
    before may read what the extension has retained just before movement at 49.
    """
    probe = Instrument(**sensors)
    worker = Comparison((0, 1, 2, 3, 4))
    bank = mechanism(6, 3, 6, 'sample')
    events, strengths, sources, terms, snapshots = [], [], [], [], {}
    for t, (job, frame) in enumerate(display(setup, readings)):
        if t == 49 and before is not None:
            before(tuple(probe.slots))
        report = worker.prepare(job)
        if t in cut:
            bank.pending = tuple(k for k in bank.pending if k != LINK)
        event, forces = bank.prepare(t, report)
        if t == 49:
            # Read the actual movement before the input is released.
            probe.act = int(L in event['strokes'])
        source, reply = bank.receive(t, event, frame)
        worker.register(report, reply)
        probe.tap(job is not None, event['request'] == L,
                  L in dict(event['sampled']), event['edge'])
        events.append(event)
        strengths.append(bank.weights[LINK])
        sources.append(source)
        terms.append(forces[L])
        if inspect is not None:
            inspect(t, worker, bank, snapshots)
    assert not probe.pending and probe.act is not None
    return Episode(probe, probe.act, events, strengths, sources, terms, snapshots)

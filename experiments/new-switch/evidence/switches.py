"""A tiny switch bench and serialized contacts. No simultaneous sample report."""
from collections import defaultdict, deque
import string

from connections import Receiver

ALPHABET = frozenset(string.ascii_letters + string.digits + "-_")


class Inlet:
    """One supplied frame per event. Decisions cannot use the world object."""
    def __init__(self, budget=0):
        self.receiver = Receiver(budget)
        self._tag = None
        self._letters = []

    def letter(self, token):
        if type(token) is not str or len(token) != 1:
            raise ValueError("expected one symbol")
        if self._tag is None:
            if token not in "!01":
                raise ValueError("expected operation or reading")
            self._tag = token
        elif token == ".":
            label = "".join(self._letters)
            if self._tag == "!":
                self.receiver.receive("move", label)
            else:
                self.receiver.receive("read", label, int(self._tag))
            self._tag = None
            self._letters.clear()
        elif token in ALPHABET:
            self._letters.append(token)
        else:
            raise ValueError("invalid character")


def send(inlet, event):
    tag, name, *args = event
    if type(name) is not str or not name or set(name) - ALPHABET:
        raise ValueError("invalid name")
    if tag == "move" and not args:
        prefix = "!"
    elif tag == "read" and len(args) == 1 and args[0] in (0, 1):
        prefix = str(args[0])
    else:
        raise ValueError("unknown event")
    for token in prefix + name + ".":
        inlet.letter(token)


def run(events, budget=0):
    inlet = Inlet(budget)
    for event in events:
        send(inlet, event)
    return inlet.receiver


class Bench:
    """World and emitter. Only the tuple sent on a free delivery is visible.

    drivers maps each local reading line to the control affecting it.
    A displaced indicator can be at another site, following its driver.
    """

    def __init__(self, drivers, displaced=None, reversed_lines=()):
        self.drivers = dict(drivers)
        self.at = {**self.drivers, **(displaced or {})}
        self.reversed = set(reversed_lines)
        self.settings = defaultdict(int)
        self.indicators = defaultdict(int)
        self.queues = defaultdict(deque)
        self.contacts = []
        self.samples = []
        self.hidden = []
        self.moves = 0

    def operate(self, control, visible=True):
        self.settings[control] ^= 1
        for line, origin in self.drivers.items():
            if origin == control:
                # A relay, if present, sends every change to the other site.
                self.indicators[self.at[line]] = self.settings[control]
        if visible:
            self.moves += 1
            self.contacts.append(("move", control))
        else:
            self.hidden.append(control)

    def take(self, line):
        reading = self.indicators[self.at[line]] ^ int(line in self.reversed)
        self.samples.append((line, self.moves, reading))
        self.queues[line].append(reading)

    def deliver(self, line):
        self.contacts.append(("read", line, self.queues[line].popleft()))

    def read(self, line):
        self.take(line)
        self.deliver(line)


# Number of visible operations completed at the two pairs of deliveries.
CUTS = {"first": (2, 6), "second": (3, 5), "open": (3, 6), "conflict": (2, 5)}


def example(case, *, drivers=None, displaced=None, extra=False,
            outside=False, reversed_lines=()):
    if drivers is None:
        drivers = (dict(X="R", Y="Q", W="P") if case == "second" else
                   dict(X="P", Y="Q", W="U" if outside else "R"))
    bench = Bench(drivers, displaced, reversed_lines)
    for name in "XYW":
        bench.read(name)
    first, second = CUTS[case]
    for t, control in enumerate("PQRRQP", 1):
        bench.operate(control)
        for name in "XYW":
            if drivers[name] == control:
                bench.take(name)
        if t == first or t == second:
            for name in "XY":
                bench.deliver(name)
        if extra and t == 2:
            bench.operate("P", visible=False)
            bench.take("X")
    if outside:
        bench.operate("U", visible=False)
        bench.take("W")
    bench.deliver("W")
    return bench

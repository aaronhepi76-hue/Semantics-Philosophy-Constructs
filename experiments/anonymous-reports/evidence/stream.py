"""A local counter, anonymous input and one automatic downstream comparison.

Ticks separate single events. The stream has no channel carrying an index.
indices in the internal arrays are zero based.
"""
from counted import Counted
from delay import Tracker


class Bank:
    """Only fetch supplies old bits to the comparator. Keep its actual reads."""
    def __init__(self):
        self.data = []
        self.reads = []

    def fetch(self, slot):
        value = self.data[slot]
        self.reads.append((slot, value))
        return value


def activate(bank, bits, installed):
    # One common activation. There is no externally chosen target.
    bank.reads.clear()
    return tuple(None if place is None else bank.fetch(place) == v
                 for v, place in zip(bits, installed, strict=True))


class Stream:
    def __init__(self, duration, mode):
        self.short, self.long = duration
        if self.short < 0 or self.long < self.short or mode not in ("timing", "covered"):
            raise ValueError("bad range or mode")
        self.mode = mode
        self.time = -1
        self.early = []
        self.signals = []
        self.bank = Bank()
        self.bits = []
        self.unit = None

    def _start(self):
        if self.unit is None:
            if self.mode == "timing":
                self.unit = Tracker(len(self.early))
            else:
                self.unit = Counted(self.signals)

    def tick(self, arrival=None, report=None):
        self.time += 1
        if arrival is not None:
            if self.unit is not None or report is not None:
                raise ValueError("separate early and later contacts")
            signal, local = arrival
            self.early.append(self.time)
            self.signals.append(signal)
            self.bank.data.append(local)
        if report is None:
            return
        if report not in (0, 1):
            raise ValueError("expected a bit")
        self._start()
        possible = [j for j, start in enumerate(self.early)
                    if self.short <= self.time - start <= self.long]
        self.bits.append(report)
        if self.mode == "timing":
            if possible:
                self.unit.add(possible[0], possible[-1])
            else:
                self.unit.add(0, -1)
        else:
            if len(possible) != 2:
                raise ValueError("covered receiver expects two eligible places")
            self.unit.add(*possible, report)

    def pulse(self):
        self._start()
        return activate(self.bank, self.bits, self.unit.installed)

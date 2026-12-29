"""Recipient only. Time passes by calls to tick. It receives no clock labels."""
from dataclasses import dataclass
from typing import NamedTuple

# 10 means at least ten. No used duration reaches the bound in this study.
LIMIT = 10


@dataclass
class Entry:
    value: int
    age: int = 0


class Uses(NamedTuple):
    records: tuple[int, ...]
    delayed: int


class Register:
    """One or two immediate registrations, one late arrival, then a pulse."""

    def __init__(self):
        self.entries = []
        self.late = None
        self.elapsed = 0
        self.returned = False

    def tick(self, instant, received):
        """Return an outgoing pulse on receipt of the first delayed value."""
        if self.returned:
            raise ValueError("The episode has ended")
        if self.late is None:
            for cell in self.entries:
                cell.age = min(LIMIT, cell.age + 1)
            if instant is not None:
                if len(self.entries) == 2:
                    raise ValueError("No room for another opening")
                self.entries.append(Entry(instant))
            if received is not None:
                self.late = received
                return 1
        else:
            self.elapsed = min(LIMIT, self.elapsed + 1)
            if received is not None:
                self.returned = True
        return None

    def isolated_pair(self):
        assert len(self.entries) == 1 and self.returned
        return self.entries[0].age, self.elapsed

    def attach(self, registered):
        """The relation comes from earlier single-opening trials."""
        assert self.late is not None and len(self.entries) == 2
        admitted = {age for age, duration in registered
                    if not self.returned or duration == self.elapsed}
        return Uses(tuple(i for i, cell in enumerate(self.entries)
                          if cell.age in admitted), self.late)

    def contents(self):
        return tuple(cell.value for cell in self.entries)


# The following operation gets only the values in the two cells and Uses.
# Each index is a reference to a local entry. It is not an external origin.
WORDS = (("eq(0,0)", "eq(0,1)"), ("eq(1,0)", "eq(1,1)"))


def prepare(values, uses):
    return tuple(WORDS[values[index]][uses.delayed] for index in uses.records)

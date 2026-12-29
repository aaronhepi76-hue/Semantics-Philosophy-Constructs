"""The earlier contacts. This stage has no names for cups or language operations."""
from dataclasses import dataclass
from itertools import permutations

from relations import Table


SITES = ('left', 'middle', 'right')
PLACEMENTS = tuple(permutations((1, 2, 3)))


@dataclass(frozen=True, slots=True)
class Filing:
    slots: int
    evidence: Table

    def display(self, off=0):
        if off < 0 or off >= (1 << self.slots):
            raise ValueError('Unknown receipt')
        return self.evidence.possible(off)


class Contact:
    """Position is supplied by the connection, count by an exact bounded gauge."""

    def __init__(self):
        self.slots = 0
        self.record = {p: 0 for p in PLACEMENTS}

    def receive(self, site, amount):
        if site not in range(3) or amount not in (1, 2, 3):
            raise ValueError('Outside contact range')
        for placement in PLACEMENTS:
            if placement[site] != amount:
                self.record[placement] |= 1 << self.slots
        self.slots += 1

    def close(self):
        return Filing(self.slots, Table.make(SITES, self.record.items()))


def file_earlier(receipts):
    contact = Contact()
    for site, number in receipts:
        contact.receive(site, number)
    return contact.close()

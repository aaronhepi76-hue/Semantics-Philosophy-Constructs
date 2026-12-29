"""A direct comparison in response to a contact, with no names or event keys.

The apparatus supplies before/after states, an independent grade and K.
Only the examiner attaches contact numbers to records and comparisons.
"""
from collections import defaultdict
from dataclasses import dataclass


@dataclass(slots=True, eq=False)
class Reading:
    grade: int


@dataclass(slots=True, eq=False)
class Link:
    earlier: Reading
    later: Reading


@dataclass(slots=True)
class Use:
    earlier: Reading
    later: Reading
    left: int
    right: int
    direction: int


def compare(earlier, later):
    left, right = earlier.grade, later.grade
    return Use(earlier, later, left, right, (right > left) - (right < left))


class Receiver:
    """Store a possible donor only until another donor could fill its role."""

    def __init__(self, k, copies=False):
        if not isinstance(k, int) or k < 1:
            raise ValueError('A positive bound is required')
        self.bound = k
        self.starters = 0
        self.count = defaultdict(int)
        self.donor = {}
        self.waiting = defaultdict(list)
        self.conflict = False
        self.copies = copies

    def accept(self, before, after, grade):
        if self.conflict:
            return None, ()
        contact = Reading(grade)
        if not self.count[before]:
            if self.starters == self.bound:
                self.conflict = True
                return None, ()
            self.starters += 1
            # An extra starter here could have accompanied any earlier wait here.
            self.waiting.pop(before, None)
        else:
            self.count[before] -= 1
            source = self.donor.pop(before, None)
            if source is not None:
                if self.copies:
                    link = Link(Reading(source.grade), Reading(contact.grade))
                else:
                    link = Link(source, contact)
                self.waiting[before].append(link)

        if self.count[after]:
            # Do not restore a unique donor when this count falls back to one.
            self.donor.pop(after, None)
        else:
            self.donor[after] = contact
        self.count[after] += 1

        uses = []
        if self.starters == self.bound:
            for group in self.waiting.values():
                for link in group:
                    uses.append(compare(link.earlier, link.later))
            self.waiting.clear()
        return contact, tuple(uses)

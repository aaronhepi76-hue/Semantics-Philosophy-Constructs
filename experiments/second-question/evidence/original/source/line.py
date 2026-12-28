"""Simulated sense. A contact and an elapsed interval enter the transducers.
Only positive current can call receive. There is no "end" or event clock at that
boundary. The old Transmission implementation is in source/Habits/spikes.py.
"""
from spikes import Transmission


class Receiver:
    """One site holding a level. It saturates at a fixed limit."""
    __slots__ = ('limit', 'level')

    def __init__(self, limit=2):
        if type(limit) is not int or limit not in (1, 2):
            raise ValueError('The limit must be one or two')
        self.limit = limit
        self.level = 0

    def receive(self, strength):
        if strength not in (1, 2):
            raise ValueError('Only a positive pulse can reach this input')
        self.level = min(strength, self.limit)


class Line:
    """One common line. The two paths have zero relative delay here."""
    def __init__(self, recipient):
        self.recipient = recipient

    def conduct(self, currents):
        strength = sum(currents)
        if strength:
            self.recipient.receive(strength)


def inherited(kind):
    return Transmission((0,),kind={'A':'depress','B':'since_spike','I':'since_input'}[kind])


class Sense:
    """The same contact arrives at each of one or two independent elements."""
    def __init__(self, branches, line):
        if len(branches) not in (1,2):
            raise ValueError('One or two elements')
        self.branches = tuple(branches)
        self.line = line

    def contact(self, elapsed):
        currents = []
        for channel in self.branches:
            channel.dt = elapsed
            currents.append(len(channel.advance((0,), (0,))))
        self.line.conduct(currents)

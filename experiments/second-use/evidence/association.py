"""An automatic connection from paired marks. No list of past events remains."""
from itertools import product
from uses import Recurrence,move


class Recent:
    """Compute a fresh pulse from each moving lane's local activity."""
    def __init__(self, pair):
        self.pair = pair
        self.lanes = {}

    def take(self, frame):
        places=tuple(p for p,_ in frame)
        after=move(self.lanes,places)
        pairs=[]
        for p,inherited in frame:
            if after[p] is None:
                after[p]=Recurrence()
            local=self.pair[int(after[p].receive(p))]
            pairs.append((local,inherited))
        self.lanes=after
        return tuple(pairs)


class Coupling:
    """Fixed candidate form. Either local mark might require either other one.
    The comparison has no site, identity, strength, time, code or path inputs.
    """
    def __init__(self):
        self.remain=set(product("ab","rs"))

    def take(self, pairs):
        for x,y in pairs:
            self.remain={p for p in self.remain if p[0]!=x or p[1]==y}

    def state(self):
        return tuple(sorted(self.remain))

    def release(self):
        if len(self.remain)==1:
            return next(iter(self.remain))
        return None


class GivenRole:
    """Rival given the identity of the local repeat signal in advance."""
    def __init__(self, local):
        self.local=local
        self.key=None

    def take(self,pairs):
        for x,y in pairs:
            if x==self.local:
                self.key=(x,y)

    def release(self):
        return self.key


class Relay:
    """A separate use. A matching input mark sends a neutral token down
    the designated outgoing lane. Other tokens stay at that place.
    No inverse logical inference about the cause of the input is made.
    """
    def __init__(self, connection):
        self.link=connection
        self.printed=['?' if connection is None else '.']*6

    def feed(self,pulses):
        if self.link is None:return
        x,y=self.link
        for site,mark in pulses:
            if mark==y:
                self.printed[site]=x

    def read(self):
        return ''.join(self.printed)

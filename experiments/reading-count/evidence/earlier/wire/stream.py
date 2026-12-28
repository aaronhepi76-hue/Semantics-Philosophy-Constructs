"""Locally sampled voltages, two output currents and a recipient with its own wait.

Each step advances one physical time increment. A disabled sampler gets None on that
step, never the voltage. The far recipient sees only the current on its input.
"""
from collections import deque
from math import exp, isfinite
from line import inherited
from match import Second


class Pickup:
    """Fixed hysteresis. A sustained high period gives at most one contact."""
    __slots__ = ('up','down','ready')
    def __init__(self,up=5,down=3):
        if not isfinite(down) or not isfinite(up) or down>=up:
            raise ValueError('Separate the two cutoffs')
        self.up,self.down,self.ready=up,down,True

    def sample(self,level):
        if level is None:
            return 0
        if not isfinite(level):
            raise ValueError('A sample must be finite')
        if self.ready and level>=self.up:
            self.ready=False
            return 1
        if level<=self.down:
            self.ready=True
        return 0


class Near:
    """A and K have no link. The optional C design takes two return signals."""
    def __init__(self,period,code='AK',fronts=((5,3),)):
        if not isfinite(period) or period<=0 or code not in ('AK','ACrv'):
            raise ValueError('Check the period or circuit')
        if len(fronts) not in (1,2):
            raise ValueError('Check the number of pickups')
        self.fronts=tuple(Pickup(*p) for p in fronts)
        self.period=period
        self.a=inherited('A')
        self.a.dt=period
        self.b=Second(code[1])
        self.return_path=(code=='ACrv')

    def step(self,samples):
        contacts=tuple(p.sample(v) for p,v in zip(self.fronts,samples,strict=True))
        t=self.period
        access=(0,) if contacts[0] else ()
        a=len(self.a.advance(access,access))
        c=self.b.cell
        if contacts[-1]:
            b=self.b.contact(t)
        else:
            c.resource=1-(1-c.resource)*exp(-t)
            c.voltage*=.01**t
            b=0
        if self.return_path and a+b:
            c.resource=self.a.cells[0].resource
            c.voltage=self.a.cells[0].voltage
        return contacts,(a,b)


class Transit:
    """Transport the positive charges down one path, with integer delay in ticks."""
    def __init__(self,max_lag):
        if type(max_lag) is not int or max_lag<0:
            raise ValueError('Invalid lag bound')
        self.slots=deque([0]*(max_lag+1))

    def step(self,current,lag):
        if type(lag) is not int or not 0<=lag<len(self.slots):
            raise ValueError('Delay outside the simulated range')
        self.slots[lag]+=current
        x=self.slots.popleft()
        self.slots.append(0)
        return x


class Far:
    """Any positive arrival starts the wait. The count is the circuit's own.
    No input calls complete, no state from the examiner, no forced flush.
    """
    __slots__=('width','remaining','pending','level')
    def __init__(self,width):
        if type(width) is not int or width<0:
            raise ValueError('Wait must be a whole number of ticks')
        self.width=width
        self.remaining=0
        self.pending=0
        self.level=0

    def step(self,current):
        if self.pending:
            self.remaining-=1
        elif current:
            self.remaining=self.width
        self.pending=min(2,self.pending+current)
        if self.pending and not self.remaining:
            self.level=self.pending
            self.pending=0
            return self.level
        return 0

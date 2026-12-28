"""Variations on the near end of the line. There are no access counters here."""
from math import exp, isfinite
from line import inherited, Line, Receiver
from spikes import Cell


class Second:
    """A contact arriving here has the same amplitude as the one at A."""
    def __init__(self,kind):
        if kind not in ('C','K'):
            raise ValueError(kind)
        self.kind=kind
        self.cell=Cell()

    def contact(self,gap):
        c=self.cell
        c.resource=1-(1-c.resource)*exp(-gap)
        c.voltage*=.01**gap
        available=.7*c.resource
        high=c.voltage+available>=.48
        if high or self.kind=='K':
            c.resource-=available
            c.voltage=0.
        # C ignores the new release on failure. K discharges on every input.
        return int(high)


class Coupled:
    """Optional one-way return path from the active A reservoir.
    In designs without copying, only the two outgoing currents meet.
    """
    def __init__(self,code,receiver):
        if code not in ('AB','AC','ACr','ACv','ACrv','AK'):
            raise ValueError(code)
        self.a=inherited('A')
        self.b=inherited('B') if code=='AB' else Second(code[1])
        self.copy=code[2:]
        self.line=Line(receiver)
        self.timer=(code=='AB')

    def contact(self,gap):
        if not isfinite(gap) or gap<=0:
            raise ValueError('A positive elapsed time is required')
        self.a.dt=gap
        a=len(self.a.advance((0,), (0,)))
        if self.timer:
            self.b.dt=gap
            b=len(self.b.advance((0,), (0,)))
        else:
            b=self.b.contact(gap)
        self.line.conduct((a,b))
        if self.copy and a+b:
            if 'r' in self.copy:
                self.b.cell.resource=self.a.cells[0].resource
            if 'v' in self.copy:
                self.b.cell.voltage=self.a.cells[0].voltage
        # Independent outputs for the outside trace. No return to the two paths.
        return a,b

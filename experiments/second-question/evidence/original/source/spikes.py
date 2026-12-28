"""An optional LIF gate with a depressing input at each access port.

This is a constructed circuit in arbitrary time units. An input pulse
instantaneously consumes a fraction of available resource. Between pulses
the voltage leaks and resources recover. No access-onset detector.
"""
from dataclasses import dataclass
from math import exp, isfinite, log


@dataclass
class Cell:
    resource: float = 1.
    voltage: float = 0.
    spikes: int = 0


class Transmission:
    def __init__(self, ports, *, tau=1., release=.7, threshold=.48, leak=.01,
                 kind='depress', drive='access'):
        if not all(map(isfinite,(release,threshold,tau,leak))):
            raise ValueError('Nonfinite parameter')
        if not (0<release<=1 and 0<leak<1 and tau>0 and threshold>0):
            raise ValueError('Invalid transmission parameters')
        if kind not in ('depress','constant','since_spike','since_input','direct'):
            raise ValueError('Unknown gate')
        if drive not in ('access','opening'):
            raise ValueError('Unknown input')
        self.cells={p:Cell() for p in ports}
        self.kind=kind
        self.drive=drive
        self.tau=tau
        self.release=release
        self.threshold=threshold
        self.leak=leak
        self.dt=1.
        self.last={}

    def advance(self, access, eligible):
        dt=self.dt
        if not isfinite(dt) or dt<=0:
            raise ValueError('Invalid physical step')
        decay=exp(-dt/self.tau)
        fired=[]
        self.last={}
        for port,c in self.cells.items():
            c.resource=1-(1-c.resource)*decay
            c.voltage *= self.leak**dt
            pre=port in (access if self.drive=='access' else eligible)
            before=c.resource
            jump=self.release*before if pre else 0.
            c.voltage+=jump
            v=c.voltage
            if self.kind=='direct':
                spike=pre
            elif self.kind in ('since_spike','since_input'):
                # Competing one-state timer. Reset to the same fixed value
                # after every output spike or after every input.
                spike=pre and jump>=self.threshold
            else:
                spike=c.voltage>=self.threshold
            if pre and self.kind=='depress':
                c.resource-=jump
            if self.kind=='since_spike' and spike or self.kind=='since_input' and pre:
                c.resource=1-self.release
            if spike:
                c.spikes+=1
                c.voltage=0.
                if port in access:
                    fired.append(port)
            self.last[port]=dict(pre=pre,before=before,jump=jump,voltage=v,
                                 spike=spike,after=c.resource)
        return tuple(fired)

"""The components. These have no world, answer, event ID, or recorder argument.

One call is one step of each simulated physical process. Scalar inputs stand for
voltages. Thresholds, recovery dynamics, routing and all initial conditions
are design decisions. The examiner may inspect a state without making it an input.
"""

class Receptor:
    """A continuously coupled element, with a slower downstream contact.

    On a hit the charge is refreshed. On a miss it falls by one. A downstream
    contact empties the carrier unless this is a persistent register. A
    permanent register saturates even if the receiver sees another pulse.
    """
    def __init__(self,kind='instant',period=4,life=2,threshold=5):
        if kind not in ('instant','fade','hold','stay') or period<1 or life<1:
            raise ValueError((kind,period,life))
        self.kind=kind
        self.phase=0
        self.period=period
        self.life=life
        self.threshold=threshold
        self.charge=0
        self.lever=0
        self.output=None
    def step(self,voltage,*,connect=True,erase=False):
        high=voltage>=self.threshold
        if self.kind=='instant': self.charge=int(high)
        if self.kind=='fade': self.charge=self.life if high else max(0,self.charge-1)
        if self.kind in ('hold','stay') and high:self.charge=1
        # A direct branch has no access to the slower contact.
        impulse=bool(self.charge)
        self.lever=int(impulse)
        if erase:self.charge=0
        self.phase=(self.phase+1)%self.period
        self.output=None
        if self.phase==0 and connect:
            self.output=int(bool(self.charge))
            if self.kind!='stay': self.charge=0
        return self.output

class Joint:
    """A contact driven by the two paths before their histories disappear.

    Light and pressure are separate physical lines. The max register can be
    read after different lengths of work. No minimum duration or end marker.
    """
    def __init__(self):
        self.gap=self.longest=0
        self.lit=False
    def step(self,u,p,v,q):
        self.lit=self.lit or max(u,v)>=5
        self.gap=0 if max(p,q)>=5 else self.gap+1
        self.longest=max(self.longest,self.gap)
    def export(self):
        return (self.lit,self.longest)

class Trace:
    """An alternative circuit with a single readout for each pair of eyes.

    The local channel forgets the dates of its closed intervals. It can use
    exactly the same mechanism as Joint with the second pressure zero.
    """
    def __init__(self):
        self.c=Joint()
        self.openings=0
    def step(self,u,p):
        self.c.step(u,p,0,0)
        self.openings+=int(p>=5)
    def export(self):
        return self.c.export()+(self.openings,)

class Interval:
    """A receiver whose input is local pressure only.

    What could still have been invisible for width d? Compiles a local
    history into a set of offsets. Alignment and the common cadence matter.
    No lamp or answer reaches this device.
    """
    def __init__(self,d):
        self.d=d
        self.i=self.closed=self.possible=0
    def step(self,p):
        self.closed=0 if p>=5 else self.closed+1
        self.i+=1
        if self.closed>=self.d:
            self.possible|=1<<(self.i-self.d)
    def export(self):
        return self.possible

class BlindReflex:
    """Mechanical follower. Lack of contact excites an opening impulse.
    True external motion may jam or bypass the motor. No feedback label.
    """
    def __init__(self):
        self.drive=0
        self.last=0
    def step(self,voltage,pressure):
        self.drive=int(pressure<5)
        self.last=int(voltage>=5)
        return self.drive

class PulseFile:
    """A blank, edge-sensitive store. It detects its own changes and lengths.

    Keys are physical input sockets. A cluster is a conjectured grouping
    of simultaneous responses, not an object. There is no free timestamp.
    """
    def __init__(self,width,threshold=5):
        self.states=[0]*width
        self.ages=[0]*width
        self.threshold=threshold
        self.rows=[]
        self.since=0
    def step(self,*inputs):
        if len(inputs)!=len(self.states):raise ValueError('socket count changed')
        changes=[]
        self.since+=1
        for i,x in enumerate(inputs):
            level=int(x>=self.threshold)
            if level!=self.states[i]:
                changes.append((i,level,self.ages[i]))
                self.ages[i]=0
            self.states[i]=level
            self.ages[i]+=1
        if changes:
            self.rows.append((self.since,tuple(changes)))
            self.since=0
    def copyout(self):
        return tuple(self.rows),self.since
    def last_values(self):
        return tuple(self.states)

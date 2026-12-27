"""Effects of earlier events. Two different means of reporting the same triples.

In Ring the receiving circuit has 14 delays. Equal times can activate
several earlier effects. No direction, identity or source name forms a
part of the key. Delay end at this moment is the only joining condition.
"""
from listener import Separate, ZERO
from prior.turning import trend

SPAN=14


def response(effect,now):
    prior,way=effect
    d=trend(prior,now)
    turn=(way=='fall' and d=='rise') or (way=='rise' and d=='fall')
    return (d,turn)


class Ring:
    def __init__(self,signed,span=SPAN):
        self.sensor=Separate(signed)
        self.span=span
        self.past=[()] * span
        self.due=[()] * span

    def step(self,frame):
        z=self.sensor.step(frame)
        if z is None:
            return None
        # No old location is passed to any circuit after this step.
        arriving=self.due.pop(0)
        self.due.append(())
        now=tuple(sorted(x for x in z if x))
        registration=[]
        for j,v in enumerate(z):
            if not v:
                continue
            aspects=tuple(sorted(response(e,v) for e in arriving))
            registration.append((j,v,aspects))
        # Every earlier pair leaves something, including those which
        # will have no later use. No list of future deliveries is read.
        if now:
            for k,older in enumerate(self.past):
                if older:
                    signals=[(v,trend(u,v)) for u in older for v in now]
                    self.due[k]=tuple(sorted((*self.due[k],*signals)))
        self.past=[now]+self.past[:-1]
        return tuple(registration)

    def state(self):
        return self.sensor.state(),tuple(self.past),tuple(self.due)


class Local:
    """No earlier relationship computed or held. Inspect a fixed window now."""
    def __init__(self,signed,span=SPAN):
        self.sensor=Separate(signed)
        self.past=[()] * (2*span)
        self.span=span

    def step(self,frame):
        z=self.sensor.step(frame)
        if z is None:
            return None
        reports=[]
        for j,x in enumerate(z):
            if x:
                terms=[]
                for d in range(1,self.span+1):
                    for a in self.past[2*d-1]:
                        for b in self.past[d-1]:
                            flag='level' if b==x else 'rise' if b<x else 'fall'
                            terms.append((flag,a>b<x or a<b>x))
                reports.append((j,x,tuple(sorted(terms))))
        self.past=[tuple(sorted(x for x in z if x))]+self.past[:-1]
        return tuple(reports)

    def state(self):
        return self.sensor.state(),tuple(self.past)

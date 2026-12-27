"""Online interval continuation. Incoming sites are interchangeable for routing.
Reported fields of an aspect are the current interval, previous count,
comparison with the earlier mean, and 'again' or 'new' at this site.
"""
from listener import Separate
from prior.receiving import contrast

WINDOW=14


def add(payload,here):
    count,total,seen=payload
    j,x=here
    return count+1,total+x,seen | (1<<j)


def compare(payload,here):
    n,total,seen=payload
    j,x=here
    return n, contrast(x,(n,total)), ('again' if (seen>>j)&1 else 'new')


class Course:
    """State is the separator and a finite window of effects.
    A node is (current site, level, triples of accumulated values by gap).
    No outer track, beat number, event time, grouping or upcoming sample.
    """
    def __init__(self,signed,drift=1,fresh=False):
        self.sensor=Separate(signed)
        self.slots=[()] * WINDOW
        self.drift=drift
        self.fresh=fresh

    def arrive(self,j,x):
        here=j,x
        links=set()
        reports=[]
        for gap,events in enumerate(self.slots,1):
            for site,level,tails in events:
                seed=add((0,0,0),(site,level))
                supported=False
                for d,n,total,seen in tails:
                    if abs(gap-d)<=self.drift:
                        supported=True
                        report=compare((n,total,seen),here)
                        reports.append((gap,*report))
                        if not self.fresh:
                            links.add((gap,*add((n,total,seen),here)))
                if not supported or self.fresh:
                    links.add((gap,*add(seed,here)))
        return (j,x,tuple(sorted(links))),(j,x,tuple(sorted(reports)))

    def step(self,frame):
        v=self.sensor.step(frame)
        if v is None:
            return None
        nodes=[]
        report=[]
        for j,x in enumerate(v):
            if x:
                event,result=self.arrive(j,x)
                nodes.append(event)
                report.append(result)
        self.slots=[tuple(nodes)]+self.slots[:-1]
        return tuple(report)

    def state(self):
        return self.sensor.state(),tuple(self.slots)

    def recent(self):
        return self.sensor.state(),tuple(tuple((j,x) for j,x,tails in tick) for tick in self.slots)

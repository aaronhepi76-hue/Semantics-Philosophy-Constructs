"""Join class from the earlier matched.py. The other experiments and imports are omitted."""
from circle import extend,separate


class Join:
    """Expose the ordinary registration on an internal connection.
    Each old alternative carries the first pulse until the next comparison.
    """
    def __init__(self,at_cut):
        self.hold={h:() for h in at_cut[1]}
        self.pairs=None

    def state(self):
        return (False,tuple(sorted(self.hold)))

    def step(self,views,reverse=False):
        (field,)=separate(views)
        now=tuple((j,x) for j,x in enumerate(field) if x)
        future={}
        reports=set()
        joint=set()
        for past in sorted(self.hold,reverse=reverse):
            for after,z in extend(past,now,True,1):
                reports.add(z)
                signal=int(all(tag=='again' for j,n,v,tag in z))
                if self.hold[past]:
                    for was in self.hold[past]:
                        joint.add((was,signal))
                    future[after]=set()
                else:
                    future.setdefault(after,set()).add(signal)
        self.hold={h:tuple(sorted(future[h])) for h in sorted(future)}
        assert tuple(self.hold)==tuple(sorted(self.hold))
        if joint:self.pairs=tuple(sorted(joint))
        return now,tuple(sorted(reports))

    def cross(self):
        a,b=sorted(self.hold)
        assert self.hold[a]!=self.hold[b]
        self.hold[a],self.hold[b]=self.hold[b],self.hold[a]

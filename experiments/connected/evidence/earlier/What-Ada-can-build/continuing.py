"""A supplied rule of continuance with induced connections.
Earlier exposures can reach the next activity only through freeze().
The orientation of each tuple is new slot -> old slot.
"""
from itertools import permutations
from grouping import Together


class Local:
    def __init__(self,width):
        self.n=width
        self.families={}

    def receive(self,key,first,then):
        assert len(first)==len(then)==self.n
        device=self.families.setdefault(key,Together())
        return device.take(tuple(first)+tuple(then))

    def possibilities(self,key):
        combined=self.families[key].deliver()
        return tuple(p for p in permutations(range(self.n))
                     if all(combined[p[i]]==combined[i+self.n] for i in range(self.n)))

    def freeze(self):
        return tuple((key,self.possibilities(key)) for key in sorted(self.families))


class Continue:
    """Carry each older assignment through every compatible continuation.
    The same operation uses the same assignment within one possibility.
    """
    def __init__(self,width,prepared,stable=True):
        self.width=width
        self.freeze=dict(prepared)
        self.stable=stable
        self.live=[({},tuple(range(width)))]
        self.status='ready'

    def event(self,key):
        if self.status!='ready':return
        if key not in self.freeze:
            self.status='no contact'
            self.live=[]
            return
        after=[]
        for old,route in self.live:
            if self.stable and key in old:
                choices=(old[key],)
            else:
                choices=self.freeze[key]
            for link in choices:
                new=old.copy()
                if self.stable:new[key]=link
                carried=tuple(route[i] for i in link)
                after.append((new,carried))
        self.live=after
        if not after:self.status='conflict'
        if not self.stable:
            self.live=[({},k) for k in self.paths()]

    def paths(self):
        return tuple(sorted({route for _,route in self.live}))

    def register(self,opening,current):
        signs=set()
        for indices in self.paths():
            comparisons=tuple((x>opening[i])-(x<opening[i]) for x,i in zip(current,indices,strict=True))
            signs.add(comparisons)
        return self.status,tuple(sorted(signs))


def move(width,stored,sequence,stable=True):
    live=Continue(width,stored,stable)
    for key in sequence:live.event(key)
    return live

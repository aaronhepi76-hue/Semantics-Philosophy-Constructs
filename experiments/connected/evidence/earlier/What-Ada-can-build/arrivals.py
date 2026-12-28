"""One continuing process. A single current display is its only input."""
from circle import separate
from continuing import Local


def compare(old,new,choices):
    if choices is None:return None
    return tuple(sorted({tuple((x>old[i])-(x<old[i]) for x,i in zip(new,p))
                         for p in choices}))


class Stream:
    def __init__(self,width=2,keep=True):
        self.links=Local(width)
        self.keep=keep
        self.old=None
        self.archive=[]

    def frame(self,position,marks):
        now=tuple(marks)
        previous=self.old
        self.old=(position,now)
        if previous is None:return None
        key=(previous[0],position)
        x=previous[1]
        earlier=self.links.possibilities(key) if key in self.links.families else None
        before=compare(x,now,earlier)
        code,group=self.links.receive(key,x,now)
        options=self.links.possibilities(key)
        after=compare(x,now,options)
        if self.keep:self.archive.append((key,x,now,after))
        return dict(key=key,prior=earlier,first=before,code=code,group=group,
                    options=options,after=after)

    def step(self,view):
        (raw,)=separate(view)
        addresses=tuple(i for i,v in enumerate(raw) if v)
        values=tuple(raw[i] for i in addresses)
        assert len(values)==self.links.n
        return self.frame(addresses,values)

    def read_again(self):
        return tuple((old,compare(x,y,self.links.possibilities(k))) for k,x,y,old in self.archive)


class OnArrival:
    """Check the itinerary concern in the first local experiment.
    Receive no future situation and no route as an input."""
    def __init__(self,link,stable=True):
        from continuing import Continue
        self.current=Continue(2,link,stable)
        self.previous=None
        self.open=None

    def step(self,view):
        (raw,)=separate(view)
        sites=tuple(i for i,v in enumerate(raw) if v)
        values=tuple(x for x in raw if x)
        if self.previous is not None:
            self.current.event((self.previous,sites))
            result=self.current.register(self.open,values)
        else:
            self.open=values
            result=None
        self.previous=sites
        return result

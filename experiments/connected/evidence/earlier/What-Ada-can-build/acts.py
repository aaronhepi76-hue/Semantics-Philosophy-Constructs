"""Automatic construction of two-place terms and registration of effects.
An actuator name and two ordered places are supplied. No function table
or list of useful expressions is an input.
"""
from itertools import product
from collections import deque


class Marks:
    """A receipt and the received mark are distinct. Frames are supplied."""
    def __init__(self,n):
        if n<1:raise ValueError('a positive number of contacts is required')
        self.n=n

    def receive(self,ticks):
        # One place for presence, two for the alternatives. Extra positions
        # are unused unless one of the encodings below permutes them.
        assert all(len(row)==self.n and all(x in (0,1) for x in row) for row in ticks)
        frame=tuple(v for row in ticks for v in row)
        assert len(frame)==((3+self.n-1)//self.n)*self.n and not any(frame[3:])
        present,a,b=frame[:3]
        if not present and not a and not b:return None
        if present and a+b==1:return b
        raise ValueError('outside the contact convention')


class Registrations:
    """Store separate occurrences, including absent and conflicting deliveries.
    A row with changed circumstances is a separate input. Local effects are
    formed on receipt as pairs of actual events.
    """
    def __init__(self):
        self.entries=[]
        self.values={}
        self.edges=[]
        self.conflicts=[]

    def observe(self,act,old,mark):
        at=len(self.entries)
        self.entries.append((act,old,mark))
        if mark is None:return ()
        self.values.setdefault((act,old),set()).add(mark)
        new=[]
        for i,(name,other,y) in enumerate(self.entries[:-1]):
            if name!=act or y is None:continue
            changed=[k for k,(x,z) in enumerate(zip(old,other)) if x!=z]
            if not changed and mark!=y:self.conflicts.append((i,at))
            if len(changed)==1:
                a=changed[0]
                piece=(act,a,old[1-a],i,at,int(mark!=y))
                self.edges.append(piece)
                new.append(piece)
        return tuple(new)

    def carry(self):
        return tuple((key,tuple(sorted(values))) for key,values in sorted(self.values.items()))

    def effects(self):
        return tuple(self.edges)


class Expressions:
    """After a new mark arrives, enqueue every newly enabled local expression.
    Names, role order, pairing, the combining operation and first-available
    reuse are grants. The examiner cannot add requests to the queue.
    """
    def __init__(self,seed,n=1,fallow=False):
        self.reader=Marks(n)
        self.marks={}
        self.queue=deque()
        self.events=[]
        self.log=Registrations()
        self.pending=None
        self.fallow=fallow
        self.initial(seed)

    def initial(self,x):
        self.events.append(('given',(),x))
        self.available(x,len(self.events)-1)

    def available(self,x,at):
        if x in self.marks:return
        self.marks[x]=at
        for a,b in product(self.marks,repeat=2):
            if a!=x and b!=x:continue
            for op in ('X','Y'):
                self.queue.append((op,(self.marks[a],self.marks[b])))

    def send(self):
        assert self.pending is None
        if not self.queue:return
        op,roles=self.queue.popleft()
        args=tuple(self.events[i][2] for i in roles)
        self.pending=op,roles,args
        return op,args

    def arrive(self,ticks):
        op,roles,args=self.pending
        self.pending=None
        x=self.reader.receive(ticks)
        self.events.append((op,roles,x))
        comparisons=self.log.observe(op,args,x)
        if not self.fallow and x is not None:
            self.available(x,len(self.events)-1)
        return comparisons


def encode(mark,n):
    # The world supplies this encoding. At width one it takes three ticks.
    row=(int(mark is not None),int(mark==0),int(mark==1))
    row+= (0,)*((-3)%n)
    return tuple(row[i:i+n] for i in range(0,len(row),n))

"""Automatic recipients. A delivery is an ordered collection of marks.
No address from the outside world, motion dictionary or label of origin.
"""


def normalize(row):
    ids={}
    return tuple(ids.setdefault(x,len(ids)) for x in row)


class Together:
    """Only the partition and local recurrences are updated."""
    def __init__(self):
        self.labels=None
        self.encounters=None

    def take(self,row):
        if None in row:raise ValueError("use the partial receiver for gaps")
        if self.labels is None:
            self.labels=(0,)*len(row)
            self.encounters=[{} for _ in row]
        if len(row)!=len(self.labels):raise ValueError("missing alignment")
        code=tuple(t.setdefault(x,len(t)) for t,x in zip(self.encounters,row))
        self.labels=normalize(zip(self.labels,code))
        return code,self.labels

    def deliver(self):
        return self.labels


class Reuse:
    """Give a new sequence of comparable magnitudes to the retained groups."""
    def __init__(self,groups):
        self.groups=groups
        self.previous={}
        self.at=0

    def take(self,value):
        key=self.groups[self.at]
        old=self.previous.get(key)
        result=None if old is None else (value>old[1])-(value<old[1])
        self.previous[key]=(self.at,value)
        event=self.at,value,old,result
        self.at+=1
        return event


def apply(groups,values):
    if len(groups)!=len(values):raise ValueError("missing contact")
    r=Reuse(groups)
    return tuple(r.take(x) for x in values)


class JoinMarks:
    """Equality only. An item is a slot together with one of its marks.
    Connecting two sides connects their other marks at the same time.
    """
    def __init__(self,slots):
        self.lane={s:2*i for i,s in enumerate(slots)}
        self.tag=list(range(2*len(slots)))

    def number(self,slot,mark):
        return self.tag[self.lane[slot]+mark]

    def combine(self,i,x,j,y):
        a=self.number(i,x)
        b=self.number(j,y)
        if a==b:return True
        if self.number(i,1-x)==b:return False
        u=self.number(i,1-x)
        v=self.number(j,1-y)
        self.tag=[a if c==b else u if c==v else c for c in self.tag]
        return True

    def convention(self):
        return tuple((j,self.number(j,0),self.number(j,1)) for j in self.lane)


def relate(slots,frames):
    device=JoinMarks(slots)
    for row in frames:
        delivered=[(i,row[i]) for i in slots if row[i] is not None]
        if delivered:
            (i,x),*others=delivered
            for j,y in others:
                if not device.combine(i,x,j,y):return None
    return device.convention()


class Partial:
    """Generate possible co-memberships from the slots as encountered.
    Inputs include an absence indication, never a hidden reading.
    """
    def __init__(self,limit=None):
        self.limit=limit
        self.frames=[]
        self.possibilities=None

    def take(self,row):
        if self.frames and len(row)!=len(self.frames[0]):raise ValueError("alignment")
        self.frames.append(tuple(row))
        pieces=[()]
        for i in range(len(row)):
            possible=[]
            for part in pieces:
                for j in range(len(part)+1):
                    if j==len(part):
                        if self.limit is not None and j>=self.limit:continue
                        possible.append(part+((i,),))
                    else:
                        changed=part[j]+(i,)
                        if relate(changed,self.frames) is not None:
                            possible.append(part[:j]+(changed,)+part[j+1:])
            pieces=possible
        answers={}
        for p in pieces:
            labels=[None]*len(row)
            for k,g in enumerate(p):
                for i in g:labels[i]=k
            answers[tuple(labels)]=tuple(relate(g,self.frames) for g in p)
        self.possibilities=answers
        return tuple(sorted(answers))


def spread(possibilities,slot,x):
    """A fresh isolated mark travels only in a shared group, by the local
    conventions. If two components are unconnected, retain both conventions."""
    offered=set()
    for grouping,history in possibilities.items():
        same=history[grouping[slot]]
        root=next(r[1+x] for r in same if r[0]==slot)
        def visit(at,seen,assignment):
            if at==len(same):
                offered.add(tuple(assignment))
                return
            j,a,b=same[at]
            if a in seen:
                vals=[seen[a]]
            else:
                vals=(0,1)
            for v in vals:
                t=assignment.copy()
                t[j]=v
                visit(at+1,{**seen,a:v,b:1-v},t)
        original=next(r for r in same if r[0]==slot)
        visit(0,{root:0,original[2-x]:1},[None]*len(grouping))
    return tuple(sorted(offered,key=str))

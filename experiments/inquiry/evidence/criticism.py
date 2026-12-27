"""A new, supplied practice of questioning a proposed connection.
It builds possible records from the old local conditions.
No replay, actual trial labels or lists of matches are inputs."""
from dataclasses import dataclass
from itertools import product
@dataclass(frozen=True)
class Reading:
    assignment:tuple
    old:tuple
    continued:bool

class Reconsider:
    def __init__(self,kinds,anchor,shared=False,both=False,reverse=False,single=False):
        self.kinds=kinds
        self.i=anchor
        self.shared=shared
        self.both=both
        self.reverse=reverse
        self.single=single
        self.marks={}
        self.proposal=None
        assert kinds.count(kinds[anchor])*2==len(kinds) and len(set(kinds))==2
    def accept(self,position,bit):
        assert position not in self.marks and bit in (0,1)
        self.marks[position]=bit
    def examine(self,j):
        assert j is None or self.kinds[self.i]!=self.kinds[j]
        self.proposal=j
    def records(self):
        # A rule for composing histories, not a list of histories received.
        pos=tuple(k for k,f in enumerate(self.kinds) if f==self.kinds[self.i])
        rest=tuple(k for k,f in enumerate(self.kinds) if f!=self.kinds[self.i])
        old=[None]*len(self.kinds)
        assignment=[None]*len(self.kinds)
        def grow(left,other,first=None):
            if not left:
                value=bool(old[self.i] or old[assignment[self.i]])
                yield Reading(tuple(assignment),tuple(old),value)
                return
            i=left[0]
            for j in other:
                for x,y in product((0,1),repeat=2):
                    if x and y and not self.both:continue
                    if self.shared and first is not None and first!=bool(x or y):continue
                    if self.marks.get(i,x)!=x or self.marks.get(j,y)!=y:continue
                    assignment[i]=j;assignment[j]=i
                    old[i],old[j]=x,y
                    yield from grow(left[1:],tuple(k for k in other if k!=j),bool(x or y))
        yield from grow(pos,rest)
    def separate(self,a,b):
        # A prospect consists of unread places and possible old signs.
        # Retain a difference while deleting parts in a fixed order.
        places=sorted(set(range(len(self.kinds)))-self.marks.keys(),reverse=self.reverse)
        def readings(group):
            return {tuple((k,x.old[k]) for k in places) for x in group}
        left,right=readings(a),readings(b)
        for origin,rival,label in [(right,left,'opposes'),(left,right,'supports')]:
            if self.single:
                for i in places:
                    for v in (0,1):
                        if any((i,v) in z for z in origin) and all((i,v) not in z for z in rival):
                            return (label,((i,v),))
            elif origin-rival:
                prospect=list(sorted(origin-rival)[0])
                for item in reversed(prospect.copy()):
                    candidate=[k for k in prospect if k!=item]
                    if not any(all(pair in row for pair in candidate) for row in rival):
                        prospect=candidate
                assert prospect
                return (label,tuple(prospect))
    def consider(self):
        p=self.proposal
        if p is None:return dict(state='no proposal',request=None)
        rows=list(self.records())
        same=[x for x in rows if x.assignment[self.i]==p]
        other=[x for x in rows if x.assignment[self.i]!=p]
        possible=sorted(set(x.assignment[self.i] for x in rows))
        use={x.continued for x in rows}
        worked=('continued' if True in use else 'stopped') if len(use)==1 else 'open'
        record=dict(candidate=p,marks=tuple(sorted(self.marks.items())),possible=possible,
                    alternatives=(len(same),len(other)),old=worked,prospect=None,request=None)
        if not rows:return dict(record,state='inconsistent')
        if not same:return dict(record,state='withdraw')
        if not other:return dict(record,state='required')
        generated=self.separate(same,other)
        if not generated:return dict(record,state='open')
        record.update(prospect=generated,request=generated[1][0][0])
        return dict(record,state='ask')

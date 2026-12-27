"""Generate local possibilities from the old operations.
Re-use the new critic's consideration of a claim and its test procedure."""
import itertools
from criticism import Reconsider,Reading
from early import compare,sense

def indications(order,pos):
    word=(0,0,1)
    steps=compare(order,word)
    visible=sense(order,word,pos)
    return dict(second=visible[1],visible_first=visible[0],visible_last=visible[2],
           participation=int(pos in steps[0][0]),lead=int(pos==steps[0][0][0]))
def allowed(constraint=True):
    for names in itertools.permutations('PMY'):
        o=''.join(names)
        if constraint and any(sense(o,(0,1,1),p)!=(1,0,0) for p in names):continue
        yield o
class FromOrder(Reconsider):
    """The first locations are actual P or M occurrences, followed by
    possible further observations *of* those very local occurrences."""
    def __init__(self,local,anchor,extra=(),reverse=False,single=False,constraint=True):
        super().__init__(local,anchor,reverse=reverse,single=single)
        self.local=local
        self.fields=tuple((i,'second') for i in range(len(local)))+tuple(extra)
        # The inherited comparison uses len(kinds) to list unobserved fields.
        self.kinds=tuple(local[i] for i,field in self.fields)
        self.bound=constraint
    def records(self):
        n=len(self.local)
        left=tuple(i for i in range(n) if self.local[i]=='P')
        right=tuple(i for i in range(n) if self.local[i]=='M')
        patterns=tuple(allowed(self.bound))
        signs={(o,p):indications(o,p) for o in patterns for p in 'PM'}
        link=[None]*n;at=[None]*n
        # Build each possible collection of orders from the procedure,
        # with no input specifying the true collection or local exclusions.
        for other in itertools.permutations(right):
            for x,y in zip(left,other):link[x]=y;link[y]=x
            for orders in itertools.product(patterns,repeat=len(left)):
                for x,y,o in zip(left,other,orders):at[x]=at[y]=o
                values=tuple(signs[at[k],self.local[k]][key] for k,key in self.fields)
                if any(values[i]!=v for i,v in self.marks.items()):continue
                continued=len(compare(at[self.i],(0,0,1)))>1
                yield Reading(tuple(link),values,continued)

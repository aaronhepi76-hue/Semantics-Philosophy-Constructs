"""An earlier delivery and an additional fact. Admission indices
record order at the recipient. No parent or trial index arrives."""
from itertools import product
from role import allowed,indications
from fragments import complete
class Gather:
    def __init__(self,limit,requires_prior,old_constraint=True):
        self.bound=limit
        self.requires=requires_prior
        self.received=[]
        self.law={o:{k:indications(o,k) for k in 'PM'} for o in allowed(old_constraint)}
    def hear(self,kind,what,value):
        self.received.append((kind,what,value))
    def placements(self):
        rows=self.received
        def construct(part,available,parents):
            j=len(part)
            if j==len(rows):
                yield (part,tuple(tuple(sorted(x)) for x in available),parents)
                return
            kind,what,bit=rows[j]
            for which in range(min(len(available)+1,self.bound)):
                # Each source can issue repeated reports about the old place.
                # Never require two positions to have distinct causes by name.
                old=set(self.law) if which==len(available) else available[which]
                fit={o for o in old if self.law[o][kind][what]==bit}
                if not fit:continue
                parent=()
                if what=='lead' and self.requires:
                    parent=tuple(k for k,s in enumerate(part) if which==s
                          and rows[k][0]==kind and rows[k][1]=='second')
                    if not parent:continue
                other=available[:which]+[fit]+available[which+1:]
                yield from construct(part+(which,),other,parents+(parent,))
        yield from construct((),[],())
    def state(self):
        ways=list(self.placements())
        same=[];apart=[]
        for i in range(len(self.received)):
            for j in range(i+1,len(self.received)):
                known={r[0][i]==r[0][j] for r in ways}
                if known=={True}:same.append((i,j))
                elif known=={False}:apart.append((i,j))
        return dict(has=tuple(self.received),possibilities=ways,joined=same,
                    distinct=apart,problem=not ways)
    def prepare(self,target,values):
        active=self.state()
        group=tuple(k for k in range(len(self.received)) if k==target or
                    tuple(sorted((k,target))) in active['joined'])
        return complete([group],{k:v[0] for k,v in enumerate(self.received)},values,target)

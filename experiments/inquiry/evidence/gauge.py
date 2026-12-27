"""Only here are acts of production, retained operands and the counting law.
Each new act has disjoint places. A copy permits local edits. The optional
argument 'later' reconnects those places before their joint work can be read.
"""
class Gauge:
    def __init__(self,origin,values,kind='any',later=None,invert=False):
        assert len(origin)==len(values)
        self.copy=[None]*len(values)
        self.issues=[]
        for k in sorted(set(origin)):
            self.produce([(i,v) for i,v in enumerate(values) if origin[i]==k])
        self.links=self.issues if later is None else [
            tuple(i for i,j in enumerate(later) if j==k) for k in sorted(set(later))]
        self.law=kind
        self.inv=invert
    def produce(self,entries):
        self.issues.append(tuple(i for i,v in entries))
        for i,v in entries:
            assert self.copy[i] is None
            self.copy[i]=v
    def turn(self,i):
        self.copy[i]=1-self.copy[i]
        return self.level()
    def level(self):
        ordered=[tuple(self.copy[i] for i in job) for job in self.links]
        if self.law=='any':z=sum(any(row) for row in ordered)
        elif self.law=='all':z=sum(all(row) for row in ordered)
        elif self.law=='disagree':z=sum(len(set(row))>1 for row in ordered)
        elif self.law=='marks':z=sum(map(sum,ordered))
        elif self.law=='saturate':z=min(1,sum(any(row) for row in ordered))
        else:raise ValueError(self.law)
        return len(self.copy)-z if self.inv else z

"""A different operation on unchanged reports, introduced after the
failure of the first filing procedure. Only direct incompatibilities and
the consequence of at most two original sources are used here."""
from itertools import combinations

class ComparePending:
    def __init__(self,bound):
        self.bound=bound
        self.enquiries={}
        self.edges=[]
    def admit(self,k,possibilities):
        possible=set(possibilities)
        if k in self.enquiries:possible&=self.enquiries[k]
        for j,other in self.enquiries.items():
            if j!=k and not possible.intersection(other) and (k,j) not in self.edges and (j,k) not in self.edges:
                self.edges.append((j,k))
        self.enquiries[k]=possible
    def current(self):
        propagation=[]
        if any(not v for v in self.enquiries.values()):return self.report([],[],[],True)
        if self.bound==1:
            return self.report([tuple(self.enquiries)],[],[],bool(self.edges))
        if self.bound!=2:
            # No inference by alternation is licensed. Keep the differences.
            return self.report([(k,) for k in self.enquiries],self.edges,[],False)
        used=set()
        groups=[];apart=[]
        for first in self.enquiries:
            if first in used:continue
            sides={first:0}
            todo=[first]
            while todo:
                x=todo.pop(0);used.add(x)
                for a,b in self.edges:
                    if x not in (a,b):continue
                    y=a if x==b else b
                    if y not in sides:
                        sides[y]=1-sides[x];todo.append(y)
                        propagation.append((first,x,y,sides[y]))
                    elif sides[y]==sides[x]:return self.report([],[],propagation,True)
            go=[tuple(k for k,v in sides.items() if v==x) for x in (0,1)]
            groups.extend(g for g in go if g)
            apart.extend((x,y) for x in go[0] for y in go[1])
        return self.report(groups,apart,propagation,False)
    def report(self,groups,apart,proof,problem):
        return dict(bound=self.bound,possible=tuple((k,tuple(sorted(v))) for k,v in self.enquiries.items()),
            edges=tuple(self.edges),same=tuple(groups) if not problem else (),
            apart=tuple(apart) if not problem else (),deductions=proof,problem=problem)

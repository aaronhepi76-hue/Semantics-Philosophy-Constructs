"""The external toy, kept separate from the visitor. Parameters here belong
to the investigator. A sign is delivered via the earlier passive receptor.
"""
from sense import Receptor

def partitions(n):
    # Restricted growth strings, no reliance on names of hidden operations.
    if not n:yield ();return
    for p in partitions(n-1):
        for a in range(2+max(p,default=-1)):
            yield p+(a,)

def from_word(w):
    m={}
    return tuple(m.setdefault(k,len(m)) for k in w)

def related(p):
    return tuple(tuple(i for i,v in enumerate(p) if v==u) for u in p)

class Surface:
    """A single issue leaves an expression with individually readable places.
    A later coupling, if provided, replaces its ordinary pattern of movement.
    """
    def __init__(self,issued,signs,wiring=None):
        assert len(signs)==len(issued)
        self.signs=[None]*len(signs)
        self.issues=[]
        self.faces=[]
        for k in sorted(set(issued)):
            self.issue([(i,v) for i,v in enumerate(signs) if issued[i]==k])
        self.after=None if wiring is None else tuple(tuple(g) for g in wiring)
        self.sensor=Receptor('instant',period=1)
    def issue(self,printing):
        places=[]
        for i,sign in printing:
            assert self.signs[i] is None
            self.signs[i]=int(sign)
            places.append(i)
        self.issues.append(tuple(places))
        self.faces.append(0)
    def expose(self,i):
        return self.sensor.step(9*self.signs[i])
    def exercise(self,i):
        if self.after is None:
            group=next(t for t,part in enumerate(self.issues) if i in part)
            self.faces[group]=1-self.faces[group]
            moves=self.issues[group]
        else:
            moves=self.after[i]
        for j in moves:self.signs[j]=1-self.signs[j]
        return self.expose(i)

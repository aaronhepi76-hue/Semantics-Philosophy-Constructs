"""The whole first recipient. A local name is the position assigned on receipt.
No surface, partition, correctness bit, clock, investigator's notes or future
observations enter this file. Each visit has one pending place and one reply.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Comparison:
    left: int                # local contact number
    right: int
    moves: tuple
    different: bool

@dataclass(frozen=True)
class Demand:
    place: int
    examples: tuple          # right endpoints of actual earlier comparisons
    settled_by: tuple        # differences currently retained at that place
    intervened: tuple
    reading: int             # last local indication
    expectation: object      # next local indication if any
    trial: object            # an unfinished check, if any

def distinct_examples(rows,project):
    """Two examples currently treated alike which differed in consequence."""
    seen={}
    for row in rows:
        tag=project(row.moves)
        other=seen.get(tag)
        if other is None:
            seen[tag]=row
        elif other.different!=row.different:
            return other,row

def path(u,v,keep):
    """Retain a common subsequence, deleting unexpected material from the right.
    The choice of direction belongs to the design.
    """
    def from_word(w):
        result=[w]
        for i in range(len(w)-1,-1,-1):
            if w[i] not in keep:
                w=w[:i]+w[i+1:]
                result.append(w)
        return result
    s,t=from_word(u),from_word(v)
    assert s[-1]==t[-1]
    return tuple(s+t[-2::-1])

def extra(shorter,longer):
    # Repeated identical letters can give several possible positions.
    # Only the name of the additional operation is used.
    candidates=[(i,k) for i,k in enumerate(longer) if longer[:i]+longer[i+1:]==shorter]
    assert candidates and len({k for i,k in candidates})==1
    return candidates[0][1],tuple(i for i,k in candidates)

class Visitor:
    def __init__(self):
        self.last=[]            # local receipt, value, number of visits then
        self.strokes=[]
        self.rows=[]
        self.uses=[]            # for each place, a dictionary of retained operations
        self.unsettled={}
        self.ordinary=[]
        self.pending=None
        self.program=()
        self.check=None

    def admit(self,signal):
        assert self.pending is None and not self.strokes and signal in (0,1)
        i=len(self.last)
        self.last.append((i,signal,0))
        self.rows.append([])
        self.uses.append({})
        return i

    def build_ordinary(self):
        # An occupation supplied equally in all worlds. Its recurrence is
        # neither a hypothesis about what made the marks nor an answer.
        items=list(range(len(self.last)))
        return [k for k in items for _ in (0,1)]+items

    def project(self,x,w):
        return tuple(a for a in w if a in self.uses[x])

    def unexamined(self,x,moves):
        """Prepare a word for trial. Reuse the last visit if available.
        It is still one visit and one effect at a time. No reset.
        """
        need_start=() if self.strokes and self.strokes[-1]==x else (x,)
        return need_start+moves+(x,)

    def resolve(self):
        """Work only from completed comparisons. Return the actual reasoning
        steps for the examiner. The return value is never read by the visitor.
        """
        decisions=[]
        if self.program:return decisions
        for x,rows in enumerate(self.rows):
            if x in self.unsettled:continue
            clash=distinct_examples(rows,lambda w:w)
            if clash:
                self.unsettled[x]=tuple(c.right for c in clash)
                decisions.append(('suspend',x,self.unsettled[x]))
                continue
            while True:
                conflict=distinct_examples(rows,lambda w:self.project(x,w))
                if conflict is None:break
                p,q=conflict
                chain=path(p.moves,q.moves,self.uses[x])
                known={}
                for row in rows:known.setdefault(row.moves,row)
                why=(x,p.right,q.right,chain)
                for u,v in zip(chain,chain[1:]):
                    if u not in known or v not in known:continue
                    i,j=known[u],known[v]
                    if i.different==j.different:continue
                    if len(u)>len(v):i,j=j,i
                    a,positions=extra(i.moves,j.moves)
                    assert a not in self.uses[x]
                    reason=(i.right,j.right,positions)
                    self.uses[x][a]=reason
                    decisions.append(('retain',why,a,reason))
                    break
                else:
                    w=next(u for u in chain if u not in known)
                    self.program=self.unexamined(x,w)
                    self.check=(why,w)
                    decisions.append(('try',why,w,self.program))
                    return decisions
        return decisions

    def forecast(self,x):
        last,value,count=self.last[x]
        moves=tuple(self.strokes[count:])
        heard=[]
        if x not in self.unsettled:
            tag=self.project(x,moves)
            heard=[r for r in self.rows[x] if self.project(x,r.moves)==tag]
        alternatives={int(value!=r.different) for r in heard}
        guess=next(iter(alternatives)) if len(alternatives)==1 else None
        return Demand(x,tuple(r.right for r in heard),tuple(self.uses[x]),moves,
                      value,guess,self.check)

    def next_place(self):
        assert self.last and self.pending is None
        decisions=self.resolve()
        if self.program:
            x,*todo=self.program
            self.program=tuple(todo)
        else:
            if not self.ordinary:self.ordinary=self.build_ordinary()
            x=self.ordinary.pop(0)
        self.pending=self.forecast(x)
        return x,decisions

    def receive(self,signal):
        assert self.pending is not None and signal in (0,1)
        t=self.pending
        x=t.place
        l=self.last[x][0]
        r=len(self.last)+len(self.strokes)
        item=Comparison(l,r,t.intervened,signal!=t.reading)
        self.rows[x].append(item)
        self.strokes.append(x)
        self.last[x]=(r,signal,len(self.strokes))
        self.pending=None
        if not self.program:self.check=None
        return item

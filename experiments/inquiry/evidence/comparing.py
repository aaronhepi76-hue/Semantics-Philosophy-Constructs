"""Third recipient. It is never given a list of groups or a count of groups.
Only values, one per admission, then a scalar at the start and after each turn.
A position is a right to modify that one working copy of an earlier indication.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Occasion:
    index:int
    prior:tuple
    effect:int

def change(values,j):
    result=list(values)
    result[j]=1-result[j]
    return tuple(result)

def neighbours(p,q):
    todo=list(p)
    path=[tuple(p)]
    for index,v in enumerate(q):
        if todo[index]!=v:
            todo[index]=v
            path.append(tuple(todo))
    return tuple(path)

def mismatch(rows,read):
    seen={}
    for row in rows:
        k=read(row.prior)
        earlier=seen.setdefault(k,row)
        if earlier.effect!=row.effect:
            return earlier,row

class Examine:
    def __init__(self):
        self.ink=[]           # immutable admissions
        self.changes=[]       # alterations the recipient has made
        self.rows=[]
        self.keep=[]
        self.meter=None
        self.pending=None
        self.ordinary=[]
        self.agenda=()
        self.examination=None
        self.unsettled={}
        self.number=0

    def admit(self,bit):
        assert self.meter is None and bit in (0,1)
        self.ink.append(bit)
        self.changes.append(0)
        self.rows.append([])
        self.keep.append({})
        return len(self.ink)-1

    def open(self,value):
        assert self.meter is None and self.ink
        self.meter=value

    def now(self,i):
        return self.ink[i] if not self.changes[i] else 1-self.ink[i]

    def all_now(self):
        return tuple(self.now(i) for i in range(len(self.ink)))

    def occupation(self):
        places=list(range(len(self.ink)))
        return [i for i in places for _ in (1,2)]+places

    def compare_at(self,i):
        # Attempt to use the same old effects, now conditioned by retained
        # differences. No conclusion or membership target is an argument.
        fields=tuple(self.keep[i])
        # Read just these particular indications and their subsequent changes.
        samples=tuple((f,self.ink[f],self.changes[f]) for f in fields)
        key=tuple(self.now(f) for f in fields)
        relevant=[r for r in self.rows[i] if tuple(r.prior[f] for f in fields)==key]
        effects={r.effect for r in relevant}
        expectation=next(iter(effects)) if len(effects)==1 and i not in self.unsettled else None
        return dict(fields=fields,samples=samples,context=key,
                    examples=tuple(row.index for row in relevant),expectation=expectation)

    def check(self):
        # Returned annotations are for inspection only.
        events=[]
        if self.agenda:return events
        for i,rows in enumerate(self.rows):
            if i in self.unsettled:continue
            clash=mismatch(rows,lambda u:u)
            if clash:
                self.unsettled[i]=tuple(r.index for r in clash)
                events.append(('suspend',i,self.unsettled[i]))
                continue
            while True:
                conflict=mismatch(rows,lambda u:tuple(u[k] for k in self.keep[i]))
                if conflict is None:break
                l,r=conflict
                path=neighbours(l.prior,r.prior)
                known={}
                for rec in rows:known.setdefault(rec.prior,rec)
                why=(i,l.index,r.index,path)
                for a,b in zip(path,path[1:]):
                    if a not in known or b not in known:continue
                    p,q=known[a],known[b]
                    if p.effect==q.effect:continue
                    j,=[k for k,(u,v) in enumerate(zip(a,b)) if u!=v]
                    assert j not in self.keep[i]
                    self.keep[i][j]=(p.index,q.index)
                    events.append(('retain',why,j,(p.index,q.index)))
                    break
                else:
                    new=next(row for row in path if row not in known)
                    # Even getting there uses only ordinary single turns.
                    self.agenda=tuple(k for k,v in enumerate(new) if self.now(k)!=v)+(i,)
                    self.examination=why,new
                    events.append(('try',why,new,self.agenda))
                    return events
        return events

    def take(self,i):
        # Each use of an old distinction is recorded apart from the full
        # working material which will support possible future criticism.
        assert self.pending is None and self.meter is not None
        result=self.compare_at(i)
        self.pending=(i,self.all_now())
        return result

    def request(self):
        assert self.pending is None
        decisions=self.check()
        if self.agenda:
            i=self.agenda[0]
            self.agenda=self.agenda[1:]
        else:
            if not self.ordinary:self.ordinary=self.occupation()
            i=self.ordinary.pop(0)
        return i,decisions,self.take(i)

    def receive(self,signal):
        assert self.pending is not None
        i,then=self.pending
        direction=int(signal>self.meter)-int(signal<self.meter)
        self.meter=signal
        self.number+=1
        self.rows[i].append(Occasion(self.number,then,direction))
        self.changes[i]=1-self.changes[i]
        self.pending=None
        if not self.agenda:self.examination=None
        return direction

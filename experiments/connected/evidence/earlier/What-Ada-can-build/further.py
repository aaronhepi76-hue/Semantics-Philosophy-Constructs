"""The same form of automatic reuse, this time on ordered groups of
registrations. Obligation to share a column across every use is supplied."""
from itertools import product


def acquired(ledger):
    result={}
    for (label,x),values in ledger:
        result.setdefault(label,{})[tuple(x)]=tuple(values)
    return result


class Further:
    def __init__(self,ledger):
        self.rules=acquired(ledger)
        self.rows=[]
        self.connections={}
        self.events=[]

    def admit(self,data,what,inputs):
        if data not in self.connections:
            self.connections[data]=len(self.rows)
            self.rows.append((data,what,inputs))
            return True
        return False

    def begin(self,constant,partial):
        self.admit((constant,)*len(partial),'given',())
        for index,slot in enumerate(zip(*partial)):
            self.admit(tuple(slot),'port',(index,))

    def combine(self,name,left,right):
        table=self.rules[name]
        readings=tuple(table[a,b] for a,b in zip(left,right,strict=True))
        if any(len(o)!=1 for o in readings):raise ValueError('unavailable reading')
        return tuple(o[0] for o in readings)

    def go(self):
        entries={(a,b) for a,b in product((0,1),repeat=2)}
        if set(self.rules)!={'X','Y'} or any(set(t)!=entries for t in self.rules.values()):
            return 'missing table'
        if any(len(v)!=1 for q in self.rules.values() for v in q.values()):
            return 'conflict'
        done=0
        while done<len(self.rows):
            end=len(self.rows)
            for i,j in product(range(end),repeat=2):
                if i<done and j<done:continue
                for name in self.rules:
                    candidate=self.combine(name,self.rows[i][0],self.rows[j][0])
                    fresh=self.admit(candidate,name,(i,j))
                    self.events.append((name,i,j,self.connections[candidate],fresh))
            done=end
        return 'closed'

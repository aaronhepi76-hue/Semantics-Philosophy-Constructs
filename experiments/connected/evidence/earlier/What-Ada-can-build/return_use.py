"""A temporary working copy, a rule for forming substitutions, and a
possible return from a changed record. Only the source field is itself
open to another use of the same operation in this version."""
from itertools import combinations
from typing import NamedTuple
from uses import FollowEffect,Copy


class Change(NamedTuple):
    at:int
    role:int
    former:int
    source:int

    def row(self):
        return (self.at,(self.source,))


def replace(rows,change):
    # Addresses always refer to this particular ordered record.
    a,j,old,new=change
    token,ports=rows[a]
    if ports[j]!=old:raise ValueError('different original')
    return rows[:a]+((token,ports[:j]+(new,)+ports[j+1:]),)+rows[a+1:]


def substitute(book,values,bounds):
    for at,(_,roles) in enumerate(book):
        for j,old in enumerate(roles):
            for source in range(bounds[at]):
                if source!=old and values[source]==values[old]:
                    yield Change(at,j,old,source)


def vary(record):
    # All subsets of earlier results, including no change.
    for n in range(len(record)+1):
        for indices in combinations(range(len(record)),n):
            yield tuple((k,1-record[k][2]) for k in indices)


class Return:
    def __init__(self,ordinary,ledger):
        self.read=FollowEffect(ordinary)
        self.original=ordinary
        self.ledger=ledger
        self.values=tuple(y for n,x,y in ordinary)

    def inspect(self):
        for i,x in enumerate(self.values):
            reply=yield (i,1-x)
            self.read.receive(i,reply)

    def prepare(self):
        if len(self.read.variants)!=len(self.original):return 'missing'
        roles=self.read.agreement()
        if any(None in line for line in roles):return 'unseparated'
        self.rows=tuple((x[0],line) for x,line in zip(self.original,roles,strict=True))
        self.operations=tuple(substitute(self.rows,self.values,range(len(self.rows))))
        self.fields=tuple(task.row() for task in self.operations)
        self.further=tuple(substitute(self.fields,self.values,
            tuple(task.at for task in self.operations)))
        return 'ready'

    def transmit(self,second,passage=True):
        # A later change can alter which source the first change will
        # install. The first change's destination is kept fixed.
        fields=replace(self.fields,second) if passage else self.fields
        first=self.operations[second.at]
        return first._replace(source=fields[second.at][1][0])

    def formed(self):
        return self.operations+tuple(self.transmit(s) for s in self.further)

    def calculate(self,op=None):
        rows=self.rows if op is None else replace(self.rows,op)
        d=Copy(self.original,tuple(r for n,r in rows),self.ledger)
        return tuple(d.changed(dict(m)) for m in vary(self.original))

    def compare(self):
        usual=self.calculate()
        changes=[]
        for op in self.formed():
            trial=self.calculate(op)
            if any(row is None for row in trial):raise ValueError('incomplete')
            delta=tuple(tuple(i for i in range(len(a)) if a[i]!=b[i])
                        for a,b in zip(usual,trial,strict=True))
            changes.append((op,trial,delta))
        return usual,changes

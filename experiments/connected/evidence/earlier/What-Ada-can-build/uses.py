"""Registration of a use and a separate recipient of its product.
A row of an active record is (operation, delivered arguments, value).
No address of an argument's origin occurs in this interface.
"""
from grouping import Together


def ordinary(steps):
    return tuple((op,tuple(steps[k][2] for k in keys),result)
                 for op,keys,result in steps)


class FollowEffect:
    def __init__(self,given):
        self.reference=given
        self.links=[[[] for _ in x] for _,x,y in given]
        self.variants=set()
        self.same=Together()
        self.same.take(self.flatten(given))

    def flatten(self,log):
        return tuple(y for op,x,y in log)+tuple(s for op,x,y in log for s in x)

    def receive(self,changed,log):
        assert changed not in self.variants
        assert len(self.reference)==len(log)
        self.variants.add(changed)
        for i,((op,x,_),(name,u,_)) in enumerate(zip(self.reference,log)):
            assert op==name
            for role,(a,b) in enumerate(zip(x,u,strict=True)):
                if a!=b:
                    if changed>=i:raise ValueError('outside earlier-only condition')
                    self.links[i][role].append(changed)
        self.same.take(self.flatten(log))

    def latest(self):
        if len(self.variants)!=len(self.reference):
            raise ValueError('unexamined possible source')
        return tuple(tuple(max(changes) if changes else None for changes in roles)
                     for roles in self.links)

    def agreement(self):
        groups=self.same.deliver()
        n=len(self.links)
        suppliers=groups[:n]
        after=iter(groups[n:])
        result=[]
        for roles in self.links:
            line=[]
            for _ in roles:
                tag=next(after)
                choices=[k for k,h in enumerate(suppliers) if h==tag]
                line.append(choices[0] if len(choices)==1 else None)
            result.append(tuple(line))
        return tuple(result)


class Copy:
    """A new local calculation. The real clock, source and table are absent."""
    def __init__(self,recorded,roles,acquired):
        self.operations=tuple(z[0] for z in recorded)
        self.initial=recorded[0][2]
        self.roles=roles
        self.table=dict(acquired)

    def changed(self,replace=None,rewire=None,detail=False):
        replace=replace or {}
        rewire=rewire or {}
        result=[]
        log=[]
        for i,(name,roles) in enumerate(zip(self.operations,self.roles)):
            keys=tuple(rewire.get((i,j),ref) for j,ref in enumerate(roles))
            if any(k is None or k>=i or k<0 for k in keys):
                raise ValueError('missing or invalid operand')
            values=tuple(result[k] for k in keys)
            if i in replace:mark=replace[i]
            elif name=='given':mark=self.initial
            else:
                data=self.table.get((name,values),())
                if len(data)!=1:return None
                mark=data[0]
            result.append(mark)
            if detail:log.append((name,keys,values,mark))
        return tuple(log if detail else result)

    def effects(self,changes):
        return tuple(self.changed(row) for row in changes)

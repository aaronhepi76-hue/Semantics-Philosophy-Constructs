"""Re-use of a supposed occurrence, within its own organisation.
Names are the marks themselves. An address by text is licensed here
by a fixed table on the given values plus a fixed reading order."""
from still_possible import split


class Within:
    def __init__(self,tokens,counts,book):
        self.counts=counts
        self.roles=dict(zip(tokens,counts))
        self.observed=book
        self.values={}
        self.edges={}
        self.events=[]
        self.reasons={}
        self.clash=[]
        self.indices={}
        self.carry()
        if not self.clash:self.complete()

    def enter(self,k,v,how,sources):
        previous=self.values.get(k)
        if v is None:raise ValueError('missing mark')
        if previous==v:return False
        here=len(self.events)
        why=tuple(self.indices[q] for q in sources)
        self.events.append((k,v,how,why))
        if previous is not None:
            self.clash.append((self.indices[k],here))
            return False
        self.indices[k]=here
        self.values[k]=v
        return True

    def parts(self,w):
        if w not in self.edges:
            children=split(w,self.roles)
            self.edges[w]=children
            if children is not None:
                for t in children:self.parts(t)
        return self.edges[w]

    def carry(self):
        for w,v in self.observed.items():
            self.enter(('text',w),v,'arrived',())
            if self.parts(w) is None:
                self.enter(('bad',),v,'incomplete',(('text',w),))
            if self.clash:break

    def complete(self):
        while True:
            added=False
            for w,parts in self.edges.items():
                if parts is None:continue
                x=('text',w)
                links=tuple(('text',p) for p in parts)
                if any(q not in self.values for q in links):continue
                action=('use',w[0],tuple(self.values[q] for q in links))
                if x in self.values:
                    added|=self.enter(action,self.values[x],'table',(x,)+links)
                if action in self.values:
                    added|=self.enter(x,self.values[action],'composed',(action,)+links)
                if self.clash:return
            if not added:return

    def offer(self,connected=True):
        if self.clash or not connected:return
        active=[w for w in self.observed if self.edges.get(w) is not None]
        for whole in active:
            for start in range(1,len(whole)):
                tail=whole[start:]
                k=1
                while split(tail[:k],self.roles) is None:k+=1
                old=tail[:k]
                old_key=('text',old)
                if old_key not in self.values:continue
                for donor in active:
                    if self.observed[donor]!=self.values[old_key] or donor==old:continue
                    changed=whole[:start]+donor+tail[k:]
                    if changed in self.observed:continue
                    yield (changed,self.observed[whole],whole,start,old,donor,
                           tuple(self.indices[('text',u)] for u in (whole,old,donor)))

    def supporting(self,ends):
        pending=list(ends)
        seen=set()
        while pending:
            k=pending.pop()
            if k in seen:continue
            pending.extend(self.events[k][-1])
            seen.add(k)
        return tuple((k,self.events[k]) for k in sorted(seen))

"""Only partial records of individually possible sources.
No list of report pairs. No request to find any particular connection."""
from role import allowed,indications
from early import compare

class File:
    def __init__(self,constraint=True):
        self.bound=0
        self.local={o:{p:indications(o,p) for p in 'PM'} for o in allowed(constraint)}
        self.pieces={}
        self.unplaced=[]
        self.groups=[]
        self.history=[]
        self.inconsistent=False
    def opening(self):
        assert not self.pieces
        self.bound+=1
    def compatible(self,k):
        kind,facts=self.pieces[k]
        return {o for o in self.local if all(self.local[o][kind][f]==x for f,x in facts.items())}
    def views(self):
        return [sorted(set(self.local).intersection(*(self.compatible(k) for k in group))) for group in self.groups]
    def see(self,k,kind,**facts):
        if k not in self.pieces:
            self.pieces[k]=kind,{}
            self.unplaced.append(k)
        old,seen=self.pieces[k]
        assert old==kind and set(facts).isdisjoint(seen)
        seen.update(facts)
        self.reconcile()
    def reconcile(self):
        while not self.inconsistent:
            options=self.views()
            if any(not row for row in options):
                self.inconsistent=True
                self.history.append(('lost local fit',tuple(tuple(b) for b in self.groups)))
                break
            for k in self.unplaced:
                allowed_here=self.compatible(k)
                eligible=[i for i,g in enumerate(options) if allowed_here.intersection(g)]
                free=self.bound-len(options)
                if not allowed_here or (not eligible and not free):
                    self.inconsistent=True
                    self.history.append(('no room',k));return
                if not eligible:
                    self.groups.append([k])
                    self.history.append(('open',k,len(options)))
                elif len(eligible)==1 and not free:
                    self.groups[eligible[0]].append(k)
                    self.history.append(('add',k,eligible[0]))
                else:
                    continue
                self.unplaced.remove(k)
                break
            else:return
    def current(self):
        return dict(bound=self.bound,formed=tuple(tuple(g) for g in self.groups),
               local=self.views(),waiting=tuple(self.unplaced),inconsistent=self.inconsistent,
               changes=tuple(self.history))
    def release(self):
        return () if self.inconsistent else tuple(tuple(g) for g in self.groups)

def complete(groups,kind,values,asked):
    # No old signs, local histories, rival pairings or assignments
    # from the investigator can be used by this later operation.
    assert kind[asked]=='P'
    connected=next((g for g in groups if asked in g),())
    found=[x for x in connected if kind[x]=='M' and x in values]
    if not found or len({values[k] for k in found})!=1:
        return dict(used=(),word=None,expectation=None)
    j=found[0]
    w=values[asked],values[j],1
    return dict(used=(asked,j),word=w,expectation=int(len(compare('PMY',w))==3))

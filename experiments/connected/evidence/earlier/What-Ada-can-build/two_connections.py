"""Two connection rules supplied in advance. All comparisons are automatic.
The incoming frame is the current decoded display only. No previous
count, comparison with an earlier mean or member identity enters here.
"""
from itertools import permutations


class Connection:
    def __init__(self,kind):
        assert kind in ('light','place')
        self.kind=kind
        self.last={}

    def take(self,frame):
        places=tuple(j for j,x in frame)
        if self.kind=='place':
            prior={p:p for p in places if p in self.last}
        elif not self.last:
            prior={}
        else:
            maps=[source for source in permutations(self.last)
                  if len(source)==len(places)
                  and all((s-p)%6 in (0,1,5) for s,p in zip(source,places))]
            if len(maps)!=1:
                raise ValueError('outside the unique-movement comparison')
            prior=dict(zip(places,maps[0]))
        log=[]
        for j,x in frame:
            if j not in prior:
                log.append((j,x,None,None,None))
            else:
                p=prior[j]
                v=self.last[p]
                log.append((j,x,p,v,(x>v)-(x<v)))
        if self.kind=='place':self.last.update(frame)
        else:self.last=dict(frame)
        return tuple(log)


class Passage:
    def __init__(self):
        self.alive={k:Connection(k) for k in ('light','place')}
        self.used=set()

    def take(self,frame):
        log={}
        for k in tuple(self.alive):
            event=self.alive[k].take(frame)
            log[k]=event
            if any(s is not None for *_,s in event):self.used.add(k)
            if any(s for *_,s in event):del self.alive[k]
        return log

    def status(self):
        return tuple(sorted(self.alive))

    def release(self,require_repeat=False):
        if len(self.alive)!=1:return
        k=next(iter(self.alive))
        if not require_repeat or k in self.used:return k

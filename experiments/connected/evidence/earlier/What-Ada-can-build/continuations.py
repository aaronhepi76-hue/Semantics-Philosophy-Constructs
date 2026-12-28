"""Automatic extension, grouping by what follows, and use of that grouping.
A reset is one supplied move, outside the examined alphabet."""
from itertools import product


def words(acts,n):
    for length in range(n+1):
        yield from product(acts,repeat=length)


class After:
    def __init__(self,acts,earlier,further):
        self.acts=tuple(acts)
        self.p=earlier
        self.q=further
        self.effects={}
        self.trials=[]
        self.conflict=[]

    def accept(self,word,v):
        if self.effects.setdefault(word,v)!=v:
            self.conflict.append((word,self.effects[word],v))

    def activity(self):
        # All shorter experiments occur as actual prefixes.
        for seq in product(self.acts,repeat=self.p+1+self.q):
            opening=yield None
            seen=[opening]
            self.accept((),opening)
            for i,act in enumerate(seq):
                now=yield act
                self.accept(seq[:i+1],now)
                seen.append(now)
            self.trials.append((seq,tuple(seen)))

    def form(self,depth=None):
        if depth is None:depth=self.q
        before=tuple(words(self.acts,self.p))
        after=tuple(words(self.acts,depth))
        names={}
        address={}
        classes=[]
        def at(seq):return tuple(self.effects[seq+more] for more in after)
        if self.conflict:return 'inconsistent',self.conflict
        try:
            for w in before:
                s=at(w)
                if s not in names:
                    names[s]=len(classes)
                    classes.append([s[0],[-1]*len(self.acts)])
                address[w]=names[s]
            for w,k in address.items():
                for j,a in enumerate(self.acts):
                    destination=at(w+(a,))
                    if destination not in names:return 'unreached',(w,a)
                    target=names[destination]
                    old=classes[k][1][j]
                    if old not in (-1,target):
                        return 'incompatible',(w,j,old,target)
                    classes[k][1][j]=target
        except KeyError as e:return 'missing',e.args[0]
        return 'formed',dict(groups=tuple(address.items()),table=classes,
                            outcomes=tuple(names),acts=self.acts)


def follow(packet,seq):
    table=packet['table']
    k=0
    history=[(k,table[k][0])]
    for act in seq:
        i=packet['acts'].index(act)
        k=table[k][1][i]
        history.append((k,table[k][0]))
    return tuple(history)

"""Automatic extension of the form of the earlier recipient. It can now
use the same correspondence between a part and the mark it delivers at
different occurrences. No verdict or grammatical status comes in."""
from itertools import product


def split(word,counts):
    pieces=[]
    for i in reversed(range(len(word))):
        k=counts[word[i]]
        if k>len(pieces):return None
        parts=tuple(pieces.pop() for _ in range(k))
        end=i+1+sum(map(len,parts))
        pieces.append(word[i:end])
    return parts if len(pieces)==1 else None


def partial(counts,book):
    table={}
    bad=set()
    for w,v in book.items():
        s=split(w,counts)
        if s is None:bad.add(v)
        elif all(x in book for x in s):
            key=(w[0],tuple(book[x] for x in s))
            if table.setdefault(key,v)!=v:return False
    return len(bad)<2


def predict(model,word,bad):
    counts,calls=model
    stack=[]
    for name in reversed(word):
        k=counts[name]
        if k>len(stack):return bad
        args=tuple(stack.pop() for i in range(k))
        value=calls[name,args]
        stack.append(value)
    return stack[0] if len(stack)==1 else bad


class Still:
    def __init__(self,first):
        self.text=first.word
        self.tokens=first.tokens
        self.history=[]
        self.states=[]
        self.alternatives=tuple(x for x,line in first.choices)
        self.book={}
        for _,_,prefix,marks,_ in first.trials:
            for name,x in zip(self.tokens,marks):
                if x is not None:self.accept(prefix+(name,),x)
        self.models={}

    def accept(self,w,v):
        # The extension is for the deterministic, completely reached case.
        if self.book.setdefault(w,v)!=v:raise ValueError('changed correspondence')

    def attempt(self,w):
        if w not in self.book:
            v=yield w
            if v is None:raise ValueError('not delivered')
            self.accept(w,v)
            self.history.append((w,v))
        return self.book[w]

    def filter(self,name):
        self.alternatives=tuple(a for a in self.alternatives if partial(
            dict(zip(self.tokens,a)),self.book))
        self.states.append((name,len(self.book),len(self.history),self.alternatives))

    def finish(self,name):
        self.alternatives=tuple(a for a in self.alternatives if all(
            predict(self.models[a],w,self.bad)==v for w,v in self.book.items()))
        self.states.append((name,len(self.book),len(self.history),self.alternatives))

    def fill(self,slots):
        counts=dict(zip(self.tokens,slots))
        active={}
        local={}
        while True:
            size=len(active)
            existing=tuple(active)
            for name,k in counts.items():
                for group in product(existing,repeat=k):
                    if (name,group) in local:continue
                    seq=(name,)+sum((active[v] for v in group),())
                    mark=yield from self.attempt(seq)
                    local[name,group]=mark
                    active.setdefault(mark,seq)
            if len(active)==size:break
        self.models[slots]=(counts,local)

    def activity(self):
        self.states.append(('received',len(self.book),0,self.alternatives))
        self.filter('combine')
        self.bad=yield from self.attempt(self.text+self.text[-1:])
        self.filter('extension')
        for n in (1,2,3):
            for w in product(self.tokens,repeat=n):yield from self.attempt(w)
        self.filter('three')
        for counts in self.alternatives:yield from self.fill(counts)
        self.finish('compose')

    def further(self,n):
        for w in product(self.tokens,repeat=n):yield from self.attempt(w)
        self.finish('length '+str(n))

    def packet(self):
        return dict(opening=self.text,bad=self.bad,stages=self.states,
                    later=self.history,models=tuple((a,tuple(t.items()))
                       for a,(_,t) in self.models.items()))

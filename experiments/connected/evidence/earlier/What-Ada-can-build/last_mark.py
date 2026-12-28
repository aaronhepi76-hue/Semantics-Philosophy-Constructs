"""Two automatic recipients of ordered contacts. No rejection mark.
First keep bounds on the end of each unit. Then impose a supplied
fixed number of arguments per mark across the WHOLE record."""
from functools import lru_cache
from itertools import product
from stretches import organise


def owes(prefix,required,want):
    slots=1
    for token in prefix:
        if slots<=0:return False
        slots+=required[token]-1
    return slots==want


def read_shape(word,required):
    def end(start):
        n=1
        for i in range(start,len(word)):
            n+=required[word[i]]-1
            if not n:return i+1
        raise ValueError('unfinished')
    return tuple(end(s) for s in range(len(word)))


@lru_cache(None)
def start(word):
    alphabet=tuple(dict.fromkeys(word))
    records=[]
    for counts in product(range(len(word)),repeat=len(alphabet)):
        a=dict(zip(alphabet,counts))
        if owes(word,a,0):records.append((counts,read_shape(word,a)))
    return tuple(records)


def substitute_all(word,shapes):
    last=word[-1:]
    return tuple(tuple(word[:i]+last+word[j:] for i,j in enumerate(shape))
                 for _,shape in shapes)


class LastMark:
    def __init__(self):
        self.word=()
        self.trials=[]
        self.good=[]
        self.stages=[]

    def take(self,mark):
        self.word+=(mark,)

    def sample(self,kind,position,prefix):
        received=[]
        for t in self.tokens:
            x=yield prefix+(t,)
            received.append(x)
        hit=len({z for z in received if z is not None})>1
        row=kind,position,prefix,tuple(received),hit
        self.trials.append(row)
        if hit:self.good.append(row)

    def limit(self):
        word=self.word
        n=len(word)
        low=list(range(1,n+1))
        high=[n]*n
        for kind,pos,prefix,reply,v in self.good:
            if kind=='alone':
                i,j=pos
                low[i]=max(low[i],j)
        certain={word[-1]}
        while True:
            for kind,pos,prefix,reply,v in self.good:
                if kind=='inside':
                    i,j,token=pos
                    if token in certain:high[i]=min(high[i],j)
            expanded=certain|{word[i] for i in range(n) if high[i]==i+1}
            if expanded==certain:break
            certain=expanded
        return tuple(zip(low,high)),tuple(t for t in self.tokens if t in certain)

    def keep(self,name):
        viable=[]
        for counts,shape in self.choices:
            arities=dict(zip(self.tokens,counts))
            if all(owes(p,arities,1) for _,_,p,_,_ in self.good):
                viable.append((counts,shape))
        self.choices=tuple(viable)
        self.stages.append((name,len(self.trials),len(self.good),self.choices))

    def activity(self):
        w=self.word
        n=len(w)
        self.tokens=tuple(dict.fromkeys(w))
        self.choices=start(w)
        self.keep('opening')
        for i in range(n):
            for j in range(i+1,n+1):
                yield from self.sample('alone',(i,j),w[i:j-1])
        self.low=tuple(a for a,b in self.limit()[0])
        self.early=organise(n,tuple(enumerate(self.low)))
        self.keep('alone')
        for i in range(n):
            for j in range(i+1,n+1):
                for token in self.tokens:
                    altered=w[:i]+(token,)+w[j:]
                    yield from self.sample('inside',(i,j,token),altered[:-1])
        self.bounds,self.ends=self.limit()
        self.keep('inside')
        for token in self.tokens:
            for count in range(n-1):
                yield from self.sample('repeat',(token,count),(token,)+(w[-1],)*count)
        self.keep('again')
        self.replacements=substitute_all(self.word,self.choices)

    def packet(self,detail=False):
        result=dict(text=self.word,tokens=self.tokens,sets=self.stages,
                    lower=self.low,early=self.early,bounds=self.bounds,atoms=self.ends,
                    proposals=self.replacements)
        if detail:result['trials']=self.trials
        return result

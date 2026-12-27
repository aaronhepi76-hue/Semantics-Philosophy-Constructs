"""One occasion is two views of adjacent totals. No positions or names enter.
The transition law and means of separating the sums are supplied.
"""
from itertools import product
from course import add,compare


def separate(views):
    (a,b,c),(d,e,f)=views
    assert all(type(x)==int and 0<=x<=6 for x in (a,b,c,d,e,f))
    # Starting with each possible level at 0, use the sums successively.
    answers=[]
    for x in range(4):
        vals=[x]
        for total in (a,e,b,f,c):
            vals.append(total-vals[-1])
        if vals[-1]+x==d and all(0<=v<=3 for v in vals):
            answers.append(tuple(vals))
    return tuple(answers)


def extend(previous,now,exclusive,limit):
    # The caller provides the positions deduced on THIS occasion.
    # No history of the original readings enters.
    eligible=[[(i,n,s,seen) for i,n,s,seen in previous
               if min((i-j)%6,(j-i)%6)<=limit] for j,x in now]
    for choice in product(*eligible):
        if exclusive and (len(choice)!=len(previous) or len({t[0] for t in choice})<len(choice)):
            continue
        values=[]
        effects=[]
        for (_,n,total,seen),(j,x) in zip(choice,now):
            values.append((j,*compare((n,total,seen),(j,x))))
            effects.append((j,*add((n,total,seen),(j,x))))
        yield tuple(effects),tuple(values)


class Circle:
    def __init__(self,exclusive=True,limit=1):
        self.exclusive=exclusive
        self.limit=limit
        self.effects=None
        self.stopped=False

    def step(self,views):
        if self.stopped:
            return None
        patterns=separate(views)
        if len(patterns)!=1:
            self.stopped=True
            return None
        now=tuple((j,x) for j,x in enumerate(patterns[0]) if x)
        if self.effects is None:
            self.effects=(tuple((j,1,x,1<<j) for j,x in now),)
            return now,()
        future=set()
        reports=set()
        for past in self.effects:
            for after,observation in extend(past,now,self.exclusive,self.limit):
                future.add(after)
                reports.add(observation)
        self.effects=tuple(sorted(future))
        self.stopped=not bool(self.effects)
        return now,tuple(sorted(reports))

    def state(self):
        return self.stopped,self.effects

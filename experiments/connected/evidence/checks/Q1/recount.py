"""Coordinator's arithmetic check of Q1 and its relation to the four grants in 27."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path

cells=tuple(product(range(2),repeat=2))
maps=tuple(product(range(2),repeat=4))

def trials(law):
    for x,y in cells:
        for u,v in cells:
            if law=='C' and u!=v:continue
            yield x,y,(u*x,(1-v)*y)

def support(law,bits,save):
    r=frozenset((x,y) for x,y,z in trials(law) if z==bits)
    return frozenset(cells) if save=='F' and len(r)==3 else r

def result(r,f,g):
    ans={int(f(x)==g(y)) for x,y in r}
    return '!' if not ans else '?' if len(ans)>1 else str(ans.pop())

def tables(run,arm,slot):
    totals=Counter()
    focus=Counter()
    for a,d in cells:
        for x,y,z in trials(run[0]):
            r=support(run[1],z,arm)
            if slot!='empty':
                bit=x if slot=='x' else d
                r=[(i,j) for i,j in r if i==bit]
            for f,g in product(maps,repeat=2):
                ans=result(r,lambda i:f[2*a+i],lambda j:g[2*j+d])
                totals[ans]+=1
                if ans in '01' and int(ans)!=(f[2*a+x]==g[2*y+d]):
                    totals['wrong']+=1
            ans=result(r,lambda i:i,lambda j:j)
            focus[ans]+=1
            if ans in '01' and int(ans)!=(x==y):focus['wrong'+ans]+=1
    return ([totals[k] for k in '01?!']+[totals['wrong']],
            [focus[k] for k in '01?!']+[focus['wrong0'],focus['wrong1']])

checked=0
for line in Path(__file__).with_name('proof.md').read_text().splitlines():
    if not line.startswith(('| CC |','| II |','| IC |')):continue
    tag,arm,slot,*numbers=[s.strip() for s in line.strip('|').split('|')]
    for variant in ('EF' if arm=='*' else arm):
        got=tables(tag,variant,slot)
        assert got[len(numbers)-5]==list(map(int,numbers)),(line,variant,got)
        checked+=1
assert checked==36
print('Recounted all Q1 table cells including both arms of each common line.')

# Only the true sets reachable with full coverage in this new apparatus.
available={support(law,obs,'E') for law in 'CI' for obs in cells}-{frozenset()}
assert len(available)==5
for p,needed in zip('ABCD',(4,5,3,5)):
    answers={}
    for r in available:
        rows={}
        for delivered in ([None] if p=='A' else [None,0,1] if p=='B' else [0,1]):
            rr=[(x,y) for x,y in r if delivered is None or x==delivered]
            if not rr and p!='D':continue
            for f,g in product(cells,repeat=2):
                rows[delivered,f,g]=result(rr,f.__getitem__,g.__getitem__)
        answers[r]=rows
    def separates(r,s):
        a,b=answers[r],answers[s]
        return any(a[t]!=b[t] for t in a.keys() & b.keys())
    def partitions(rest,groups):
        if not rest:
            yield len(groups)
            return
        r=rest[0]
        for k,g in enumerate(groups):
            if all(not separates(r,s) for s in g):
                yield from partitions(rest[1:],groups[:k]+[g+[r]]+groups[k+1:])
        yield from partitions(rest[1:],groups+[[r]])
    upper=min(partitions(list(answers),[]))
    lower=max(k for k in range(1,6) for subset in combinations(answers,k)
              if all(separates(r,s) for r,s in combinations(subset,2)))
    assert upper==lower==needed
    print('Five possible sets in the restricted family',p,lower)

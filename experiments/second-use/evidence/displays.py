"""Reproducible search among two-light displays, both strengths 2.
Use --deep for the supplementary equal-count search through length 11.
The keys are sets of pairs of visited masks. An ordinary membership report
for a pair is made before entering its two new positions.
"""
from itertools import combinations,product

SITES=tuple(combinations(range(6),2))

def adjacent(x,y):
    return (x-y)%6 in (0,1,5)

def transitions(p):
    for q in SITES:
        match=tuple((i,j) for i,j in ((0,1),(1,0))
                    if adjacent(p[i],q[0]) and adjacent(p[j],q[1]))
        if match:
            yield q,match

EDGES={p:tuple(transitions(p)) for p in SITES}


def menu(k,i,j):
    return tuple(sorted({((a>>i)&1,(b>>j)&1) for a,b in k}))


def joint(k):
    return tuple(sorted({(a&1,(a>>2)&1) for a,b in k}))


def entire(k):
    return tuple(menu(k,i,j) for i in range(6) for j in range(6) if i!=j)


def lengthen(p,k):
    for q,orders in EDGES[p]:
        pairs=[(x[i],x[j]) for i,j in orders for x in k]
        out=tuple(sorted({(a|(1<<q[0]),b|(1<<q[1])) for a,b in pairs}))
        yield q,out,pairs


def search(limit=7):
    states={(p,((1<<p[0],1<<p[1]),)):(p,) for p in SITES}
    summary=[]
    matches={}
    final=None
    for t in range(2,limit+1):
        dest={}
        groups=[{}, {}, {}]
        final={}
        for (p,old),prefix in states.items():
            for q,k,pairs in lengthen(p,old):
                dest.setdefault((q,k),prefix+(q,))
                if q!=(1,4):continue
                last=menu(pairs,1,4)
                if (k,last) in final:continue
                final[k,last]=prefix+(q,)
                sig=entire(k)
                for i,key in enumerate(((last,menu(k,0,4),menu(k,2,4)),(last,sig),
                                         (last,len(k),sig))):
                    if str(i) in matches:continue
                    known=groups[i].setdefault(key,{})
                    goal=joint(k)
                    if goal not in known:
                        if known:
                            first=next(iter(known.values()))
                            matches[str(i)]=[t,first,[prefix+(q,),k]]
                        else:
                            known[goal]=[prefix+(q,),k]
        summary.append([t,len(dest),len(final)])
        states=dest
    return dict(levels=summary,first=matches),final


if __name__=='__main__':
    import sys,json
    n=11 if sys.argv[1:]==['--deep'] else 7
    report,example=search(n)
    print(json.dumps(report,indent=1))

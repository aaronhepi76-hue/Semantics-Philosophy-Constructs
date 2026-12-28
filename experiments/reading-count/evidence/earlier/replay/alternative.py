
"""Independent, list-based implementation for checking raw action records.
Uses no code from the worker or generator, and no bitset relations.
"""
from itertools import combinations

def law(lines,i,j,mode):
    a,b=lines[i],lines[j]
    common=[pos for pos,(x,y) in enumerate(zip(a,b)) if x!=None and y!=None]
    if not common:return
    eq=[p for p in common if a[p]==b[p]]
    dif=[p for p in common if a[p]!=b[p]]
    if not dif:
        yield -1,-1
        return
    if not eq or mode in ('fresh','rows','both'):return
    others=[u for u in range(len(lines)) if u not in (i,j)]
    def sides():
        for g in others: yield g, lines[g]
        if mode=='derive':
            for x,y in combinations(others,2):
                z=[None if first==None or second==None else int(first==second)
                   for first,second in zip(lines[x],lines[y])]
                yield 16+16*x+y,z
    for g,e in sides():
        for v in (0,1):
            if not all(e[p]==1-v for p in dif):continue
            if mode in ('pieces','scope'):
                if all(e[p]==v for p in eq):yield g,v
                continue
            seen={a[p] for p in eq if e[p]==v}
            if len(seen)>=(1 if mode=='local' else 2):yield g,v

def close(data,mode):
    row=len(data)-1
    cols=[list(c) for c in zip(*data)]
    links={}
    for axis,lines in [(0,data),(1,cols)]:
        if axis==1 and mode in ('fresh','rows','pieces'):continue
        for i,j in combinations(range(len(lines)),2):
            if not axis and j!=row: continue
            for g,b in law(lines,i,j,mode):
                links.setdefault((axis,i),[]).append((j,g,b))
                links.setdefault((axis,j),[]).append((i,g,b))
    return links

def components(g):
    return [g] if g<16 else list(divmod(g-16,16))
def see(data,g,where,axis):
    cells=[data[p][where] if axis==0 else data[where][p] for p in components(g)]
    if None in cells:return None
    return cells[0] if len(cells)==1 else int(cells[0]==cells[1])
def lend(data,links,t,interrupt=None):
    known,possible=[],{}
    row=len(data)-1
    for axis,f,pos in [(0,row,t),(1,t,row)]:
        for d,g,b in links.get((axis,f),[]):
            if axis and g==interrupt:continue
            if g!=-1:
                mark=see(data,g,pos,axis)
                if mark==None and axis:
                    for p in components(g):
                        if data[row][p]==None:
                            possible.setdefault(p,[]).append(['condition',axis,d,g,b])
                if mark!=b:continue
            u=see(data,d,pos,axis)
            if u!=None:known.append([axis,d,g,b,u])
            elif axis:possible.setdefault(d,[]).append(['donor',axis,d,g,b])
    return known,possible
def decide(terms):
    marks={t[-1] for t in terms}
    return next(iter(marks)) if len(marks)==1 else None
def choices(data,links,t,interrupt=None):
    known,possible=lend(data,links,t,interrupt)
    sources=sorted(r for r in known if r[0]==0)
    for (_,x,g,b,v),(_,y,h,c,u) in combinations(sources,2):
        if v==u:continue
        for k in range(9):
            if k==t or data[-1][k]!=None:continue
            if g!=-1 and see(data,g,k,0)!=b:continue
            if h!=-1 and see(data,h,k,0)!=c:continue
            if {data[x][k],data[y][k]}=={0,1}:
                possible.setdefault(k,[]).append(['divide',x,g,b,y,h,c])
    assert all(0<=k<9 and data[-1][k]==None and k!=t for k in possible)
    return known,possible
def equivalent(s):
    if s[0]!='divide': return tuple(s)
    return ('divide',)+tuple(sorted([tuple(s[1:4]),tuple(s[4:])]))
def initial(public):
    return [[(m//(2**row))%2 for m in public] for row in range(8)]
def inspect(record,mode):
    public,pages=record
    data=initial(public)
    checked=0
    for (target,bare),steps in pages:
        if mode=='fresh':data=initial(public)
        data.append([None]*9+[bare])
        for n,e in enumerate(steps):
            stage=close(data,mode)
            ready,opts=choices(data,stage,target)
            q=min(opts) if opts and n<6 else None
            assert q==e[0]['ask'] and sorted(opts)==e[0]['menu']
            assert sorted(ready)==sorted(e[0]['grounds'])
            assert decide(ready)==e[0]['forecast']
            sources=[] if q==None else lend(data,stage,q)[0]
            assert sorted(sources)==sorted(e[0]['premises']) and decide(sources)==e[0]['predict']
            assert sorted(map(equivalent,opts.get(q,[])))==sorted(map(equivalent,e[0]['why']))
            if q!=None:
                assert len(e)==2
                data[-1][q]=e[1]
            else:assert n==len(steps)-1
            checked+=1
    return checked

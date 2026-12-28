"""Plan 08. The examiner searches displays. Circle and Join get only sums.
An abstract search follows each position's possible visits to 0 and 1.
"""
from collections import deque,Counter
from itertools import combinations,permutations,product
from bench import Circle
from circle import separate
from matched import Join,category


def sight(q):
    a=[2*int(x in q) for x in range(6)]
    return tuple(tuple(a[i]+a[(i+1)%6] for i in k) for k in ((0,2,4),(5,1,3)))


def maps(n):
    fields=tuple(q for q in combinations(range(6),n) if len(separate(sight(q)))==1)
    ways=tuple(permutations(range(n)))
    edges={}
    for p in fields:
        options=[]
        for q in fields:
            links=tuple(w for w in ways if all((q[i]-p[k])%6 in (0,1,5)
                                                 for i,k in enumerate(w)))
            if links:options.append((q,links))
        edges[p]=options
    return fields,edges


def add(a,dest):
    return tuple(sorted({v|((1<<dest)&3) for v in a}))


def paths(places):
    # Track each external light from its opening position. No such
    # persistent labels are an input to the tested apparatus.
    out=[places[:1]]
    for p in places[1:]:
        out=[r+(s,) for r in out for s in permutations(p)
            if all((a-b)%6 in (0,1,5) for a,b in zip(r[-1],s))]
    return out


def replay_three(past,road,strict):
    receiver=Circle()
    seen=[]
    for q in past:
        v=sight(q)
        report=receiver.step(v)
        assert report is not None and not receiver.stopped
        seen.append((v,report,receiver.state()))
    here=receiver.state()[1]
    assert {next(row[3] for row in group if row[0]==2)&3 for group in here}=={0,1,2}
    extra=Join(receiver.state())
    log=[]
    for q in road:
        v=sight(q)
        original=receiver.step(v)
        visited=extra.step(v)
        assert original==visited and receiver.state()==extra.state()
        log.append((v,original,receiver.state(),tuple(extra.hold.values())))
    table=[]
    for r in paths(past+road):
        f=r[-3].index(2)
        assert (r[-2][f],r[-1][f])==(1,0)
        tags=tuple(tuple(int(p in [earlier[i] for earlier in r[:j]])
                    for i,p in enumerate(r[j])) for j in (len(past),len(past)+1))
        focus=tuple(row[f] for row in tags)
        flags=tuple(int(all(row)) for row in tags)
        table.append(dict(path=r,focus=f,tags=tags,visits=focus,flags=flags))
    want={(0,0),(0,1),(1,0)}
    assert {t['visits'] for t in table}==want
    assert {t['flags'] for t in table}==set(extra.pairs)
    strong=all(all(bit for i,bit in enumerate(row) if i!=t['focus'])
               for t in table for row in t['tags'])
    if strict and not strong:return None
    if strong:assert set(extra.pairs)==want
    return dict(past=past,road=road,earlier=seen,trace=log,pairs=extra.pairs,
                use=category(extra.pairs),whole=table,all_companions_repeat=strong)


def advance(packets,q,links):
    return tuple(add({a for way in links for a in packets[way[i]]},j)
                 for i,j in enumerate(q))


def later(q,edges):
    for z,first in edges[q]:
        if 1 not in z or any(q[order[z.index(1)]]!=2 for order in first):continue
        for w,second in edges[z]:
            if 0 not in w or any(z[order[w.index(0)]]!=1 for order in second):continue
            yield z,w


def closure(n,verbose=False):
    fields,edges=maps(n)
    initial={(p,tuple(add((0,),q) for q in p)):(p,) for p in fields}
    queue=deque(initial)
    ways=Counter()
    observed=set()
    visited=0
    first=strong=None
    while queue:
        p,old=queue.popleft()
        route=initial[p,old]
        ways[len(route)]+=1
        visited+=1
        for i,j in enumerate(p):observed.add((j,old[i]))
        if 2 in p and old[p.index(2)]==(0,1,2):
            assert n==3
            for road in later(p,edges):
                if first is None:
                    first=replay_three(route,road,False)
                    if verbose:print('first',route,road,flush=True)
                strong=replay_three(route,road,True)
                if strong is not None:break
        if strong is not None:break
        for q,links in edges[p]:
            new=advance(old,q,links)
            if (q,new) not in initial:
                initial[q,new]=route+(q,)
                queue.append((q,new))
    if n==2:
        assert visited==len(initial)==609 and not queue
        assert all(k!=(0,1,2) for p,k in observed)
    if verbose:print(n,len(fields),visited,ways,'strong',strong and (strong['past'],strong['road'],len(strong['whole'])))
    return dict(fields=len(fields),examined=visited,complete=not queue and strong is None,
                levels=sorted(ways.items()),seen=sorted(observed),first=first,strong=strong)


def scope(verbose=False):
    return [closure(n,verbose) for n in (2,3)]


if __name__=='__main__':
    scope(True)

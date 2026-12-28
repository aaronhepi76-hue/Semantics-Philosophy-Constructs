"""The further search after removing the fixed endpoint and focal-light
restriction. Keep a common size and a common family of ordinary projections.
"""
from displays import SITES,EDGES,menu,lengthen
from collections import deque


def signature(k):
    return bytes(sum(1<<(a*2+b) for a,b in menu(k,i,j))
                 for i in range(6) for j in range(6) if i!=j)


def distinguish(p,k,h):
    """A path along which nothing new occurs leaves visited masks constant,
    though the current places can change. Search these finite possibilities."""
    queue=deque([(p,k,h,())])
    used=set()
    while queue:
        p,x,y,z=queue.popleft()
        if (x,y,p) in used:continue
        used.add((x,y,p))
        for q,order in EDGES[p]:
            def old(t):
                return tuple(sorted(set((v[i],v[j]) for v in t for i,j in order
                       if ((v[i]>>q[0])&1) and ((v[j]>>q[1])&1))))
            a,b=old(x),old(y)
            if bool(a)!=bool(b):return z+(q,)
            if a and a!=b:queue.append((q,a,b,z+(q,)))


def find(limit=8):
    states={(p,((1<<p[0],1<<p[1]),)):(p,) for p in SITES}
    counts=[]
    for t in range(2,limit+1):
        dest={}
        buckets={}
        seen=set()
        for (p,old),prefix in states.items():
            for q,k,pairs in lengthen(p,old):
                dest.setdefault((q,k),prefix+(q,))
                if q[0]!=0 or q[1]>3 or len(k)<2:continue
                last=menu(pairs,*q)
                if (q,k,last) in seen:continue
                seen.add((q,k,last))
                key=(q,len(k),signature(k),last)
                pkt=buckets.setdefault(key,[])
                for xt,prior in pkt:
                    path=distinguish(q,k,xt)
                    if path:
                        return dict(first=prior,second=prefix+(q,),after=path,
                                    left=xt,right=k,finished_levels=counts)
                pkt.append((k,prefix+(q,)))
        counts.append((t,len(dest),len(seen),len(buckets)))
        states=dest
    raise ValueError('no witness in the declared search')

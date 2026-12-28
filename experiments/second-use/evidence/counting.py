"""Plan 07, tested after learning how the matched pair worked.
A possible earlier display sequence is still supplied by the examiner.
Every witness must pass through the original receiving process.
"""
from itertools import product,combinations
from collections import defaultdict
from displays import SITES,lengthen,menu
from matched import follow,field_paths,function_images
from hidden import prefix

CUT=(0,2)
ROAD=((0,1),(0,5))
PAIRS=tuple(product((0,1),repeat=2))
ALL=tuple(k for n in (2,3,4) for k in combinations(PAIRS,n)
          if all(set(v)=={0,1} for v in zip(*k)))


def identify(k):
    # Stored masks are listed in current place order. For each alternative
    # the light at 0 must have visited all places. The other must have
    # visited places 2, 3, 4 and 5. Project visits to 1 and 0 in that order.
    if not all(a==63 and (b&60)==60 for a,b in k):
        return None
    f=tuple(sorted({((b>>1)&1,b&1) for a,b in k}))
    return f if f in ALL else None


def search_counts(limit=11,verbose=False):
    states={(p,((1<<p[0],1<<p[1]),)):(p,) for p in SITES}
    levels=[]
    winner={}
    key=None
    for t in range(2,limit+1):
        dest={}
        groups=defaultdict(dict)
        for (p,old),route in states.items():
            for q,k,pairs in lengthen(p,old):
                dest.setdefault((q,k),route+(q,))
                if q!=CUT:continue
                f=identify(k)
                if f is not None:
                    groups[menu(pairs,*q)].setdefault(f,route+(q,))
        levels.append([t,len(dest),[[k,sorted(g)] for k,g in sorted(groups.items())]])
        if verbose:print(t,len(dest),{k:len(g) for k,g in groups.items()},flush=True)
        for k,g in sorted(groups.items()):
            if len(g)>len(winner):
                winner=g
                key=k
        if len(winner)==len(ALL):break
        states=dest
    return levels,key,winner


def run():
    levels,key,examples=search_counts()
    lost=tuple(k for k in ALL if k not in examples)
    assert lost==(((0,0),(0,1),(1,0)),)
    rows=[]
    for family,route in sorted(examples.items(),key=lambda t:(len(t[0]),t[0])):
        ordinary,previous=prefix(route)
        summary=follow(ordinary,ROAD)
        assert summary['pairs']==family
        assert len(ordinary.state()[1])==len(family)
        assert follow(ordinary,ROAD,reverse=True)==summary
        full=field_paths(route+ROAD,cut=len(route))
        assert all(z['track'][-3:]==(2,1,0) and z['flags']==z['focus'] for z in full)
        assert {z['focus'] for z in full}==set(family)
        rows.append(dict(past=route,earlier=previous,joined=summary,whole=full,
                         binary=function_images(family)))
    def one(f):
        return len({f(row) for row in rows})==1
    assert one(lambda row:row['earlier'][-1][1])
    for i in (0,1):
        assert one(lambda row:row['joined']['trace'][i]['report'])
        assert one(lambda row:row['joined']['trace'][i]['state'])
    assert len({r['joined']['use'] for r in rows})==3
    assert len({(len(r['joined']['pairs']),r['joined']['use']) for r in rows})==4
    assert all(((1,1) in r['joined']['pairs'])==('same' in r['joined']['use']) for r in rows)
    assert len({r['joined']['trace'][0]['flags'] for r in rows})==6
    return dict(abstract=ALL,levels=levels,last=key,examples=rows,missing=lost,road=ROAD)


if __name__=='__main__':
    result=run()
    for r in result['examples']:
        print(r['past'],r['joined']['pairs'],r['joined']['use'])

"""Joint uses for all eight band classes and a field with unused code.

The short device and the rival retain different information. The examiner
can use ordinary pictures, the physical reference and its own set of trials.
The device receives no preselected acceptance bit or physical paths.
"""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from physical import solve
from classes import scenes, STEP, wiremaps
from class_controls import prepare, Late


def placements(name,k):
    w,h,_,X,Y,_ = next(scenes('solid' if name=='inactive' else name,k))
    l = 1 if h==3 else 3
    marks = [(l,0),(l,h-1),(0,1),(6,1),(0,0),(6,0),(0,h-1),(6,h-1)]
    if name == 'inactive':
        X = frozenset([(2,2),(4,4),(2,4),(4,2)])
        Y = frozenset([(3,3),(2,4),(4,2)])
    assert all(max(abs(x-a),abs(y-b))>1 for a,b in X for x,y in marks)
    for mask in range(256):
        extra = {m for j,m in enumerate(marks) if mask>>j & 1}
        yield (w,h,k,X,Y|extra,None)


def equipment(scene):
    dev, base = prepare(scene)
    w,h,k,X,Y,_ = scene
    paths, legal = solve(w,h,k,X,Y)
    M = frozenset((x+w*y,v) for x,y,v in paths)
    assert M == frozenset((p,v) for p,m in enumerate(base.routes)
                          for v in range(9) if m>>v & 1)
    assert k > 1 and dev.decode(base)==sum(1<<a for a in legal)
    return dev,base,M,legal


def inert():
    scenes_ = list(placements('inactive',4))
    ready = [equipment(scene) for scene in scenes_]
    records = {record for dev,record,_,_ in ready}
    dev,base,M,legal = ready[0]
    assert len(records)==47
    assert all(r.routes==base.routes and P==legal for _,r,_,P in ready)
    # The earlier 22 and 44 have to reach 33. Earlier 24 and 42 must
    # stay to supply themselves. The extra NE and SW can only be added
    # one at a time after those three distinct compulsory movements.
    assert M == {(16,8),(32,0),(30,4),(18,4),(30,2),(18,6)}
    assert all(m & 273 == 273 for m in legal)
    a,b = (30,2,0),(18,6,-6)
    for record in records:
        assert dev.release(record,(a,))==(0,)
        assert dev.release(record,(b,))==(-6,)
        assert dev.release(record,(a,b)) is None
    return dict(placements=len(ready),codes=sorted(r.code for r in records),
                common_paths=sorted(M),allowances=sorted(legal),requests=(a,b),
                result=[[0],[-6],None])


def wires(name, M, k):
    fixed = wiremaps(name)
    sites = defaultdict(list)
    for p,v in sorted(M):
        if fixed is not None:
            x,y = divmod(fixed[STEP[v]],10)
            if p!=x+7*y:
                continue
        sites[v].append(p)
    assert set(sites) == {v for p,v in M}
    if fixed:
        assert len({s[0] for s in sites.values()})==len(sites)
        assert len({s[0]+v%3-1+7*(v//3-1) for v,s in sites.items()})==len(sites)
    def choose(vs,used):
        if not vs:
            return ()
        for p in sites[vs[0]]:
            if p not in used:
                more = choose(vs[1:],used|{p})
                if more is not None:
                    return ((p,vs[0]),)+more
        return None
    for d in range(k+1):
        for vs in combinations(sorted(sites),d):
            group = choose(vs,set())
            if group is not None:
                yield group


def permits(M,P,group):
    steps = sum(1<<v for v in {v for _,v in group})
    return set(group)<=M and any(steps&mask==steps for mask in P)


def answer(passes,data):
    return tuple(v for _,_,v in data) if passes else None


def copies(dev,base,donor):
    source,replacement = dev.write(base),dev.write(donor)
    split = len(base.routes)*9
    assert source[:split]==replacement[:split]
    swapped = dev.read(source[:split]+replacement[split:])
    back = dev.read(dev.write(swapped)[:split]+source[split:])
    assert back==base and swapped==donor and base!=donor
    return base,swapped,back


class Wrong(Late):
    """A control that breaks only when the displayed word is accurate."""
    def release(self,data):
        _,ordinary = prepare(self.scene)
        actual = super().release(data)
        if ordinary.code == self.display:
            return None if actual is not None else tuple(v for _,_,v in data)
        return actual


def inspect_pair(left,right,group,negative=False):
    # No activation has been presented to this receiver when the
    # exchanged record and the restoration are formed.
    scene,other = left[0],right[0]
    dev,base,M,P = left[1]
    alt,donor,M2,P2 = right[1]
    assert dev==alt and M==M2
    allow,deny = permits(M,P,group),permits(M,P2,group)
    assert allow != deny and len(group)>=2
    trials = copies(dev,base,donor)
    rival = Late(scene,base)
    bad = Wrong(scene,base) if negative else None
    assert scene[-1] is None and other[-1] is None
    # Two new payload orders and two wire orders after exchange.
    vs = tuple(-7-j if j%2 else 8+j for j in range(len(group)))
    count = 0
    for order in (group,group[::-1]):
        for values in (vs,vs[::-1]):
            data = tuple((p,v,t) for (p,v),t in zip(order,values))
            keep = answer(allow,data)
            for j,record in enumerate(trials):
                expected = answer(deny if j==1 else allow,data)
                assert dev.release(record,data)==expected
                rival.display = record.code
                assert rival.release(data)==keep
                if bad is not None:
                    bad.display = record.code
                    assert (bad.release(data)==keep)==(j==1)
            count += 1
    return count


def compare(name,k):
    by_M = defaultdict(list)
    for scene in placements(name,k):
        eq = equipment(scene)
        by_M[eq[2]].append((scene,eq))
    out = []
    for M,movies in by_M.items():
        patterns = defaultdict(list)
        probes = list(wires(name,M,k))
        for movie in movies:
            _,(_,r,_,P) = movie
            patterns[tuple(permits(M,P,g) for g in probes)].append(movie)
        n = len(patterns)
        distinct = {r.code for _,(_,r,_,_) in movies}
        assert len(distinct)==n
        for records in patterns.values():
            assert len({r.code for _,(_,r,_,_) in records})==1
        pairs,one,changes,physical = 0,Counter(),0,0
        for (a,u),(b,v) in combinations(patterns.items(),2):
            active = next(g for g,x,y in zip(probes,a,b) if x!=y)
            for left,right in ((u[0],v[0]),(v[0],u[0])):
                changes += inspect_pair(left,right,active,pairs==0)
            pairs += 1
            physical += len(u)*len(v)
            delta = u[0][1][1].code ^ v[0][1][1].code
            if delta.bit_count()==1:
                one[delta.bit_length()-1] += 1
        all_pairs = len(movies)*(len(movies)-1)//2
        out.append(dict(band=name,k=k,placements=len(movies),paths=len(M),
                        codes=sorted(distinct),distinct=n,groups=len(probes),
                        placement_pairs=all_pairs,separable_placements=physical,
                        representatives_tested=pairs,one_place=dict(one),trials=changes))
    return out


def extra_marks(k,shared):
    h = 2 if shared else 6
    X = frozenset((x,y) for y in range(2 if shared else 3)
                  for x in range(3 if shared else 6))
    marks = [(4,0),(4,1)] if shared else [(5,4),(0,4)]
    films = [(6,h,k,X,X|{m},None) for m in marks]
    left,right = [(f,equipment(f)) for f in films]
    if shared:
        sources = [(1,0),(1,1),(0,0),(2,0),(0,1),(2,1)][:k]
        groups = [tuple((6*y+x,5-x-3*y) for x,y in sources),
                  tuple((6*(1-y)+x,5-x+3*y) for x,y in sources)]
    else:
        groups = [((13,4),(14,5),(7,1),(10,2),(8,7),(9,8))[:k]]
    return sum(inspect_pair(a,b,u,True) for u in groups
               for a,b in ((left,right),(right,left)))


if __name__ == '__main__':
    bands = [('short',2),('alternating',2)]+[('solid',k) for k in range(3,7)]
    tested = [case for name,k in bands for case in compare(name,k)]
    assert sorted(c['distinct'] for c in tested)==[4,4,16,16,43,43,47,47]
    assert sum(c['representatives_tested'] for c in tested)==4220
    assert sum(sum(c['one_place'].values()) for c in tested)==514
    extra = sum(extra_marks(k,s) for k in range(2,7) for s in [False,True])
    print(json.dumps(dict(bands=tested,inactive=inert(),extra_trials=extra),
                     indent=1,sort_keys=True))

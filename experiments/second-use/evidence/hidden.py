"""Studies 6 and 7. An old relation invisible in every ordinary future.
Compare report-only reception with a bit that travels within each possibility.
"""
from itertools import combinations,product
from collections import Counter
from copy import copy,deepcopy
from bench import Circle,pair
from carry import Running,OnlyReports
from displays import search,EDGES,entire,joint

PAST={str(x+1):((0,1),(x,2),(1,2),(0,1),(0,1),(1,5),(1,4)) for x in (0,1)}
ROAD=((0,4),(1,4),(2,4))


def table():
    # Family stipulations are used only in this introductory calculation.
    possible=list(product((0,1),repeat=2))
    rows=[]
    for k in range(1,5):
        for sub in combinations(possible,k):
            menus=tuple(tuple(sorted(set(r[i] for r in sub))) for i in range(2))
            outcomes=tuple((s,1,t) for s,t in sub)
            rows.append((sub,menus,outcomes))
    assert len(rows)==15 and len(set(row[1] for row in rows))==9
    return rows


def prefix(places):
    r=Circle()
    data=[]
    for z in places:
        v=pair(*z)
        report=r.step(v)
        assert report is not None and not r.stopped
        data.append((v,report,r.state()))
    return r,data


def whole(positions,cut):
    """Every path compatible with each display. No call to the old update."""
    paths=[(positions[0],)]
    for pair_ in positions[1:]:
        paths=[history+(arrangement,) for history in paths for arrangement in (pair_,pair_[::-1])
               if all((b-a)%6 in (0,1,5) for a,b in zip(history[-1],arrangement))]
    possible=[]
    for history in paths:
        previously=[set(row[i] for row in history[:cut]) for i in (0,1)]
        trail=[]
        for pair_ in history[cut:]:
            trail.append(tuple(sorted((p,p in previously[i]) for i,p in enumerate(pair_))))
            for i,p in enumerate(pair_):previously[i].add(p)
        possible.append((history,tuple(trail)))
    assert possible
    return possible


def actual(paths):
    return any(all(flag for row in trajectory for j,flag in row) for _,trajectory in paths)


def display(rec,after,swap_after=None,reverse=False,flatten=False):
    old=copy(rec)
    new=Running(rec.state())
    per=OnlyReports()
    out=[]
    for t,p in enumerate(after,1):
        v=pair(*p)
        earlier=old.step(v)
        got,bit=new.step(v,reverse=reverse,flatten=flatten)
        assert earlier==got and old.state()==new.state()
        if swap_after==t:
            keys=sorted(new.live)
            assert len(keys)==2 and new.live[keys[0]]!=new.live[keys[1]]
            new.live[keys[0]],new.live[keys[1]]=new.live[keys[1]],new.live[keys[0]]
        out.append(dict(view=v,report=earlier,state=old.state(),per=per.step(earlier),
                        bits=tuple(new.live[p] for p in sorted(new.live)),kept=bit))
    return out


def cases():
    story={}
    for tag,seq in PAST.items():
        w,history=prefix(seq)
        x=display(w,ROAD)
        assert display(w,ROAD,reverse=True)==x
        trail=whole(seq+ROAD,len(seq))
        assert x[-1]['kept']==actual(trail)
        unguided=display(w,ROAD,flatten=True)
        assert all(t['kept']==t['per'] for t in unguided)
        choices=[]
        for delay in range(4):
            r,_=prefix(seq+ROAD[:delay])
            test=display(r,ROAD[delay:])
            choices.append(test[-1]['kept'] if test else None)
        story[tag]=dict(earlier=history,sequence=seq,course=ROAD,main=x,cut=unguided,
                        paths=trail,start_after=choices,
                        other=display(w,((1,4),)*3))
    a,b=story['1'],story['2']
    assert a['earlier'][-1][1]==b['earlier'][-1][1]
    assert [t['report'] for t in a['main']]==[t['report'] for t in b['main']]
    assert a['main'][-1]['state']==b['main'][-1]['state']
    assert not a['main'][-1]['kept'] and b['main'][-1]['kept']
    w=prefix(PAST['1'])[0]
    swapped=display(w,ROAD,1)
    assert swapped[-1]['kept']
    assert all(t['state']==s['state'] and t['report']==s['report']
               for t,s in zip(swapped,a['main']))
    assert display(w,ROAD)==a['main']
    exchange=[]
    for tag,other in (('1','2'),('2','1')):
        x=prefix(PAST[tag])[0]
        donor=prefix(PAST[other])[0]
        orig=x.effects
        x.effects=donor.effects
        modified=display(x,ROAD)
        x.effects=orig
        restored=display(x,ROAD)
        assert modified==story[other]['main'] and restored==story[tag]['main']
        exchange.append((tag,other,modified[-1]['kept'],restored[-1]['kept']))
    return dict(main=story,swap_after_one=swapped,transfer=exchange)


def menus(heaps):
    return tuple(sorted(tuple(p[3] for p in group) for group in heaps))


def continuations(n):
    present=[((1,4),)]
    for _ in range(n):
        present=[route+(q,) for route in present for q,_ in EDGES[route[-1]]]
    return [p[1:] for p in present]


def varied():
    # This finite cross-check supplements the proof. Distinct paths at
    # each step are represented, including all new adjacent ambiguities.
    roots=[prefix(PAST[c])[0] for c in ('1','2')]
    assert entire(menus(roots[0].effects))==entire(menus(roots[1].effects))
    assert joint(menus(roots[0].effects))!=joint(menus(roots[1].effects))
    counts=Counter()
    book=[]
    for i,future in enumerate(continuations(4)):
        for amplitude in (0,1):
            old=[copy(root) for root in roots]
            add=[Running(copy(root).state()) for root in roots]
            loose=OnlyReports()
            track=[]
            for t,(p,q) in enumerate(future):
                a,b=(2,2) if not amplitude else (1+((i+t)%3),1+((i//3+2*t)%3))
                v=pair(p,q,a,b)
                reports=[c.step(v) for c in old]
                assert reports[0]==reports[1]
                bits=[]
                for k in (0,1):
                    r,active=add[k].step(v)
                    assert old[k].state()==add[k].state() and r==reports[k]
                    bits.append(active)
                independently=loose.step(reports[0])
                assert not bits[0] or bits[1]
                assert not bits[1] or independently
                track.append([int(z) for z in (*bits,independently)])
                counts['positions']+=1
            counts['paths']+=1
            counts['separated_at_end']+=bits[0]!=bits[1]
            counts['separated_at_some_point']+=any(a!=b for a,b,c in track)
            book.append([future,amplitude,track])
    return dict(counts),book


def survey_states():
    find,representatives=search(7)
    for tag,entry in zip(('1','2'),find['first']['1'][1:]):
        assert entry[0]==PAST[tag]
    examples={}
    totals=Counter()
    rows=[]
    for (masks,previous),past in representatives.items():
        baseline,history=prefix(past)
        assert menus(baseline.effects)==masks
        assert tuple(sorted({tuple(int(x[-1]=='again') for x in group)
                      for group in history[-1][1][1]}))==previous
        trial=display(baseline,ROAD)
        truth=actual(whole(past+ROAD,7))
        assert truth==trial[-1]['kept']
        n=len(masks)
        totals[(n,truth,trial[-1]['per'])]+=1
        examples.setdefault((n,truth),(past,masks))
        rows.append((past,masks,previous,int(truth),int(trial[-1]['per'])))
    return dict(search=find,total=len(representatives),
                sizes=[list(k)+[v] for k,v in sorted(totals.items())],
                controls=[[n,int(k),p] for (n,k),p in sorted(examples.items()) if n in (2,3)]),rows

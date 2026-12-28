"""Plan 09. Can the two cases disagree on the possibility of two repeats?"""
from scope import maps,sight,paths
from bench import Circle
from matched import Join,category
from carry import Running

CUT=(2,3,5)
ROAD=((0,1,3),(0,3,5))
MISSING=((0,0),(0,1),(1,0))


def extend(k,q,match):
    packets=tuple((1<<j) for j in q)
    source=[tuple(old[i] for i in order) for old in k for order in match]
    after=tuple(sorted({tuple(a|b for a,b in zip(m,packets)) for m in source}))
    return after,source


def select(k):
    if not all(h[2]&1 for h in k):return
    pairs=tuple(sorted({((a>>1)&1,a&1) for a,b,c in k}))
    return pairs if len(pairs)==3 else None


def measure(k,source):
    last=tuple(sorted({tuple(int(bool(a&(1<<q))) for q,a in zip(CUT,row)) for row in source}))
    after=tuple(sorted({(c,a|2,b) for a,b,c in k}))
    flags=tuple(sorted({(c,a|2,b,(a>>1)&1) for a,b,c in k}))
    return last,len(k),after,flags


def search(limit=7,verbose=False,at_least=5):
    fields,edges=maps(3)
    states={(p,(tuple(1<<j for j in p),)):(p,) for p in fields}
    steps=[]
    for t in range(2,limit+1):
        dest={}
        yes={}
        no={}
        for (p,k),prefix in states.items():
            for q,orders in edges[p]:
                if t==limit and q!=CUT:continue
                if t>=5 and q!=CUT:continue
                new,prior=extend(k,q,orders)
                dest.setdefault((q,new),prefix+(q,))
                if q!=CUT:continue
                relation=select(new)
                if relation:
                    sig=measure(new,prior)
                    book=no if relation==MISSING else yes
                    book.setdefault(sig,prefix+(q,))
        steps.append((t,len(yes),len(no)))
        if verbose:print(t,len(dest),len(yes),len(no),flush=True)
        if t>=at_least and yes and no:
            wanted=[('last count after and marks',(0,1,2,3)),('last count after',(0,1,2)),
                    ('count after',(1,2)),('after',(2,)),('last count',(0,1)),('last',(0,)),('count',(1,)),('any',())]
            options={}
            for name,idx in wanted:
                def cut(sig):return tuple(sig[i] for i in idx)
                left={}
                right={}
                for j,r in no.items():left.setdefault(cut(j),(j,r))
                for j,r in yes.items():right.setdefault(cut(j),(j,r))
                joint=sorted(left.keys()&right.keys())
                if joint:
                    key=joint[0]
                    options[name]=(left[key],right[key])
                if verbose:print(name,len(joint),flush=True)
            return steps,options
        if t>=5 and t<limit:
            for (p,k),prefix in states.items():
                for q,orders in edges[p]:
                    if q==CUT:continue
                    new,_=extend(k,q,orders)
                    dest.setdefault((q,new),prefix+(q,))
        states=dest
    return steps,{}


def check_example(route):
    r=Circle()
    prior=[]
    for q in route:
        v=sight(q)
        report=r.step(v)
        assert not r.stopped
        prior.append((v,report,r.state()))
    run=Running(r.state())
    carry=Join(r.state())
    after=[]
    for q in ROAD:
        view=sight(q)
        old=r.step(view)
        extra=carry.step(view)
        report,repeats=run.step(view)
        assert report==old==extra and r.state()==run.state()==carry.state()
        after.append(dict(view=view,report=report,state=r.state(),
                          flags=tuple(carry.hold.values()),continuous=repeats))
    records=[]
    for path in paths(route+ROAD):
        i=path[-3].index(2)
        track=tuple(x[i] for x in path)
        assert track[-3:]==(2,1,0)
        tags=tuple((int(1 in track[:-2]),int(0 in track[:-2])))
        for j in range(3):
            if j==i:continue
            assert all(path[t][j] in {p[j] for p in path[:t]}
                       for t in (len(route),len(route)+1))
        records.append(dict(path=path,track=track,marks=tags))
    assert {z['marks'] for z in records}==set(carry.pairs)
    assert len(carry.pairs)==3 and category(carry.pairs)==('different','same')
    assert repeats==((1,1) in carry.pairs)
    return dict(past=route,prior=prior,extra=after,whole=records,
                pairs=carry.pairs,relation=category(carry.pairs),two_repeats=repeats)


def run(up_to=7):
    trials=[]
    for size in range(5,up_to+1):
        levels,options=search(size,False,size)
        assert 'last count' in options and 'after' not in options
        left,right=[check_example(route) for k,route in options['last count']]
        assert left['prior'][-1][1]==right['prior'][-1][1]
        assert len(left['prior'][-1][2][1])==len(right['prior'][-1][2][1])
        assert left['pairs']==MISSING and left['two_repeats'] is False
        assert right['two_repeats'] is True
        assert left['extra'][0]['state']!=right['extra'][0]['state']
        assert all(u['report']==v['report'] for u,v in zip(left['extra'],right['extra']))
        trials.append(dict(length=size,search=levels,matched=sorted(options),cases=[left,right]))
    return dict(road=ROAD,trials=trials)


if __name__=='__main__':
    print([(r['length'],r['matched']) for r in run()['trials']])

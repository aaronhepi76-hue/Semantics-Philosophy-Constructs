"""Examiners for plans 00 to 02. No labelled path is given to Circle."""
from itertools import combinations,permutations,product,chain
from collections import Counter
from copy import deepcopy
from record import record,sight,Circle
from two_connections import Passage,Connection

LEVELS=(1,2,3)
BASE=(0,1,2,3,2)
EXTRA=(0,1,1,2,3,2)


def tape(path,xs,ys):
    return tuple(((j,x),((j+3)%6,y)) for j,x,y in zip(path,xs,ys,strict=True))


def named():
    return {'A':tape(BASE,[1]*5,[3]*5),
            'B':tape(BASE,(1,1,1,3,1),(3,3,3,1,3)),
            'C':tape(EXTRA,[1]*6,[2]*6),
            'D':tape(EXTRA,[1]*6,(1,3,3,2,1,2)),
            'both':tape(BASE,[2]*5,[2]*5),
            'neither':tape(BASE,(1,1,1,2,1),(3,3,3,2,3)),
            'untested':tape(BASE[:3],(1,3,2),(3,1,3))}


def expected(rows):
    # A check using the outside positions, independent of the live comparison.
    answers=[]
    if all(len({row[i][1] for row in rows})==1 for i in range(2)):answers.append('light')
    if all(len({x for row in rows for p,x in row if p==j})<=1 for j in range(6)):
        answers.append('place')
    return tuple(answers)


def earlier(tape,trace=False):
    lower=Circle()
    g=Passage()
    log=[]
    for f in tape:
        v=sight(f)
        report=lower.step(v)
        assert report is not None and not lower.stopped
        assert report[0]==tuple(sorted(f))
        comparisons=g.take(report[0])
        if trace:
            log.append(dict(views=v,ordinary=report,memory=lower.state(),extra=comparisons,
                            still=g.status(),contact=tuple(sorted(g.used))))
    status=g.status()
    assert status==expected(tape)
    return dict(series=log,status=status,passed=g.release(),after_repeat=g.release(True)),lower


def later(connection,frames):
    lower=Circle()
    extra=Connection(connection) if connection else None
    plain=Circle()
    log=[]
    for f in frames:
        v=sight(f)
        control=plain.step(v)
        report=lower.step(v)
        assert report is not None and not lower.stopped
        rows=extra.take(report[0]) if extra else None
        assert control==report and plain.state()==lower.state()
        log.append(dict(views=v,ordinary=report,memory=lower.state(),event=rows))
    return log


def signs(log):
    event=log[-1]['event']
    return tuple((p,y) for p,*_,y in event) if event else None


def run_named(save=False):
    prep={}
    for name,track in named().items():
        prep[name]=earlier(track,True)[0]
    record("01-prepared.json",prep,save=save)
    return prep


def follow(prep,save=False):
    # Later displays are constructed only after committing the earlier results.
    route=tape((0,5,4,3),(1,1,1,2),(3,3,3,2))
    trials={x:later(row['passed'],route) for x,row in prep.items()}
    original=[(x['ordinary'],x['memory']) for x in trials['A']]
    assert all([(x['ordinary'],x['memory']) for x in z]==original for z in trials.values())
    assert signs(trials['A'])==signs(trials['C'])==((0,-1),(3,1))
    assert signs(trials['B'])==signs(trials['D'])==((0,1),(3,-1))
    assert prep['untested']['passed']=='place' and prep['untested']['after_repeat'] is None
    assert prep['both']['status']==('light','place') and prep['neither']['status']==()
    assert trials['both']==trials['neither']
    edits=[]
    for a,b in [('A','B'),('B','A'),('C','D'),('D','C')]:
        current=prep[a]['passed']
        donor=prep[b]['passed']
        copy=later(donor,route)
        assert copy==trials[b] and copy!=trials[a]
        restored=later(current,route)
        assert restored==trials[a]
        edits.append([a,b,signs(trials[a]),signs(copy),signs(restored)])
    tails=[]
    for k in (0,1,2,4,10,30):
        s={}
        for name,q in named().items():
            if name not in 'ABCD':continue
            r,c=earlier(q+q[-1:]*k,True)
            assert r['passed']==prep[name]['passed']
            s[name]=(r['series'][-1],c)
        for a,b in [('A','B'),('C','D')]:
            left,right=s[a][0],s[b][0]
            tails.append([a,b,k,*[left[key]==right[key] for key in ('views','ordinary','memory')]])
            assert left['views']==right['views']
            if a=='C':assert left['ordinary']==right['ordinary'] and left['memory']==right['memory']
    _,x=earlier(named()['C'])
    _,y=earlier(named()['D'])
    futures=0
    for p,q in combinations(range(6),2):
        for a,b in product(LEVELS,repeat=2):
            v=sight(((p,a),(q,b)))
            left,right=deepcopy(x),deepcopy(y)
            assert left.step(v)==right.step(v) and left.state()==right.state()
            futures+=1
    agree=tape((0,5,4,3),(2,2,2,1),(2,2,2,3))
    same=[signs(later(k,agree)) for k in ('light','place')]
    assert same[0]==same[1]
    record("01-transfer.json",dict(runs=trials,swaps=edits,tails=tails,
                                common_ends=futures,coinciding=same),save=save)


def explore(save=False):
    counts=Counter()
    evidence=[]
    for i,d in product(range(6),product((-1,0,1),repeat=4)):
        route=[i]
        for v in d:route.append((route[-1]+v)%6)
        for a,b in permutations(LEVELS,2):
            const=tape(route,(a,)*5,(b,)*5)
            by_site={}
            for j,x in chain.from_iterable(const):by_site.setdefault(j,x)
            placed=tuple(tuple((j,by_site[j]) for j,_ in z) for z in const)
            for code,trial in [('L',const),('P',placed)]:
                info,_=earlier(trial,True)
                failures=[i for i,t in enumerate(info['series'],1) if len(t['still'])<2]
                t=failures[0] if failures else 0
                counts[code+str(t)]+=1
                evidence.append([code,route,a,b,t,info['status']])
    record("01-journeys.jsonl.gz",evidence,save=save)
    wide=[]
    outcomes=Counter()
    for values in product(LEVELS,repeat=10):
        trial=tape(BASE,values[::2],values[1::2])
        info,_=earlier(trial)
        outcomes['+'.join(info['status']) or 'neither']+=1
        wide.append([''.join(map(str,values)),info['status'],info['after_repeat']])
    record("01-levels.jsonl.gz",wide,save=save)
    book=dict(journeys=dict(counts),strengths=dict(outcomes))
    record("01-counts.json",book,save=save)
    return book


def run(save=False):
    packet=run_named(save)
    follow(packet,save)
    return explore(save)

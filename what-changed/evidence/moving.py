"""A second world with bounded motion. Independent controls remain outside."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from copy import deepcopy
from itertools import product,combinations
from collections import Counter,defaultdict
from apparatus import plan,record,digest,encode
from circle import Circle,separate

START=(0,3)
FIXED=(START,)*4
ROUND=(START,(1,4),(2,5),START)
NEAR=(START,(1,2),(1,2),START)
LEVELS=((1,3),(2,2),(2,2),(2,2))


def view(field):
    a,b,c,d,e,f=field
    return ((a+b,c+d,e+f),(f+a,b+c,d+e))


def stimulus(path,levels=LEVELS):
    out=[]
    for pos,amp in zip(path,levels,strict=True):
        x=[0]*6
        for i,v in zip(sorted(pos),amp,strict=True):
            x[i]=v
        out.append(view(x))
    return tuple(out)


def run(tape,exclusive=True,limit=1):
    w=Circle(exclusive,limit)
    frames=[]
    for pair in tape:
        reading=w.step(pair)
        assert reading is not None
        frames.append(dict(views=pair,reports=reading,state=w.state()))
    return frames


def spatial():
    both=defaultdict(list)
    all_values=list(product(range(4),repeat=6))
    for field in all_values:
        both[view(field)].append(field)
    separate_count=Counter()
    ambiguity=Counter()
    for pair,sources in both.items():
        assert separate(pair)==tuple(sources)
        separate_count[len(sources)]+=1
        if len(sources)>1:
            for f in sources:
                n=sum(v>0 for v in f)
                assert n>=3
                ambiguity[n]+=1
    v=view((1,0,1,0,1,0))
    assert v==view((0,1,0,1,0,1))
    assert Circle().step(v) is None
    return dict(classes_by_size=separate_count,ambiguous_patterns_by_occupied=ambiguity,
                total_classes=len(both),three=dict(views=v,possible=both[v]))


def routes(first,limit=1):
    steps=list(product(range(-limit,limit+1),repeat=2))
    for changes in product(steps,repeat=3):
        route=[first]
        for move in changes:
            u,v=tuple((j+d)%6 for j,d in zip(route[-1],move))
            if u==v:break
            route.append((u,v))
        if len(route)==4:
            yield tuple(route)


def required(path,levels=LEVELS):
    # The examiner follows each outside control, using its COMPLETE path.
    # This deliberately does not use the receiver's continuation procedure.
    reports=[]
    for control,pos in enumerate(path[-1]):
        past=[a[control] for a in path[:-1]]
        prev=sum(amp[sorted(places).index(places[control])]
                 for places,amp in zip(path[:-1],levels[:-1],strict=True))
        now=levels[-1][sorted(path[-1]).index(pos)]
        s=now*len(past)-prev
        reports.append((pos,len(past),'above' if s>0 else 'below' if s<0 else 'equal',
                        'again' if pos in past else 'new'))
    return tuple(sorted(reports))


def endpoints():
    ways=[p for p in routes(START) if tuple(sorted(p[-1]))==START]
    data=[]
    for p in ways:
        data.append(dict(path=p,views=stimulus(p),needed=required(p),switch=p[-1]!=START))
    results={}
    for key,show in [('fixed',FIXED),('round',ROUND),('near',NEAR)]:
        images=stimulus(show)
        conditions={'first':lambda x:tuple(v[0] for v in x),
                    'second':lambda x:tuple(v[1] for v in x),
                    'both':lambda x:x,'ends':lambda x:(x[0],x[-1])}
        found={}
        for kind,select in conditions.items():
            matches=[i for i,r in enumerate(data) if select(images)==select(r['views'])]
            found[kind]=dict(matches=matches,exchange=sorted(set(data[i]['switch'] for i in matches)),
                             answers=sorted(set(data[i]['needed'] for i in matches)))
        loose=[p for p in routes(START,2) if stimulus(p)==images]
        results[key]=dict(same=found,observed=run(images),local=run(images,False),
                          two_steps=run(images,True,2),extended=loose)
        assert list(results[key]['observed'][-1]['reports'][1])==found['both']['answers']
        assert set(results[key]['two_steps'][-1]['reports'][1])=={required(p) for p in loose}
    specific=results['round']['same']
    assert all(specific[k]['exchange']==[False,True] for k in ('first','second','ends'))
    assert specific['both']['exchange']==[True]
    assert results['fixed']['same']['both']['exchange']==[False]
    assert results['near']['same']['both']['exchange']==[False,True]
    return dict(trajectories=data,examples=results)


def worlds():
    # All starts and all three-step paths. Grouping by the entire unlabelled
    # stimulus is done outside the receiver.
    lookup=defaultdict(list)
    for first in combinations(range(6),2):
        for p in routes(first):
            lookup[stimulus(p)].append(p)
    result=[]
    counts=Counter()
    for tape,possible in sorted(lookup.items()):
        reports=run(tape)[-1]['reports'][1]
        local=run(tape,False)[-1]['reports'][1]
        actual={required(p) for p in possible}
        assert set(reports)==actual and actual.issubset(local)
        counts['different_reports']+=len(reports)>1
        counts['different_routes']+=len(possible)>1
        counts['local_extra']+=len(local)>len(reports)
        counts['observed_histories']+=1
        counts['routes']+=len(possible)
        result.append(dict(views=tape,possible=possible,observations=reports,local=local))
    return counts,result


def swap():
    raw=stimulus(ROUND)
    w=Circle()
    for frame in raw[:-1]:
        w.step(frame)
    ((a,b),)=w.effects
    cases={}
    for field in ('whole','places','strength','identity'):
        v=deepcopy(w)
        def move(old,new):
            if field=='whole':
                return old[:1]+new[1:]
            if field=='strength':
                return (*old[:2],new[2],old[3])
            if field=='places':
                return (*old[:3],new[3])
            return old
        v.effects=((move(a,b),move(b,a)),)
        back=deepcopy(v)
        before=v.state()
        r=v.step(raw[-1])
        back.effects=w.effects
        res=back.step(raw[-1])
        cases[field]=dict(before=before,observed=r,restored=res)
    # Post-run correction explained in plans/08a-exchange-check.txt.
    for key,test in cases.items():
        obs,=test['observed'][1]
        assert [v[2] for v in obs]==(['above','below'] if key in ('strength','whole') else ['below','above'])
        assert [v[3] for v in obs]==(['again']*2 if key in ('places','whole') else ['new']*2)
    assert all(u['restored']==cases['identity']['observed'] for u in cases.values())
    return cases


def variations():
    out=[]
    for values in product(range(1,4),repeat=8):
        levels=tuple(zip(values[::2],values[1::2]))
        answers=[]
        for k,path in [('fixed',FIXED),('round',ROUND),('near',NEAR)]:
            physical={'fixed':[FIXED],
                      'round':[(START,(1,4),(2,5),START[::-1])],
                      'near':[NEAR,(START,(1,2),(2,1),START[::-1])]}[k]
            z=run(stimulus(path,levels))[-1]['reports'][1]
            assert set(z)=={required(p,levels) for p in physical}
            answers.append(z)
        out.append([levels,answers])
    return out


def examples():
    # The first transition can be resolved without naming either source.
    x=stimulus(((0,2),(1,3)),LEVELS[:2])
    good,permissive=run(x),run(x,False)
    assert len(good[-1]['reports'][1])==1 and len(permissive[-1]['reports'][1])==2
    # A new pair of outside controls is introduced after two earlier steps.
    ordered=(START,(1,4),(2,5),START[::-1])
    positions=[dict(zip(ids,where)) for ids,where in zip(('ab','ab','ab','cd'),ordered)]
    rebuilt=stimulus(tuple(tuple(k.values()) for k in positions))
    assert rebuilt==stimulus(ROUND)
    return dict(exclusion=dict(joint=good,local=permissive),
                replacement=dict(external=positions,required=('first','first'),received=run(rebuilt)))


def main():
    s=spatial()
    e=endpoints()
    print('inversion',s)
    print('same endpoints',len(e['trajectories']))
    for key,q in e['examples'].items():
        print(key,{k:(len(t['matches']),t['exchange']) for k,t in q['same'].items()},
              q['observed'][-1]['reports'][1])
    w,worlddata=worlds()
    print(w)
    v=variations()
    out=dict(plan=plan('08'),correction=plan('08a'),spatial=s,endpoints=e,worlds=w,swap=swap(),**examples())
    for label,rows in [('motion',worlddata),('motion_levels',v)]:
        record(label,rows,True)
        out[label+'_unpacked']=digest(b''.join(encode(q)+b'\n' for q in rows))
    record('moving',out)


if __name__=='__main__':
    main()

"""Examiner for plans 09 and 10. The recipient of the fixed sequence can
see the changed arguments and results but has no access to the routes."""
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
from record import record,read
from acts import Expressions,encode
from expressions import TABLES,X,Y,activity,call
from uses import Copy,ordinary,FollowEffect


class Latest(Expressions):
    def send(self):
        request=super().send()
        if request is None:return
        name,args=request
        recent={v:i for i,(_,_,v) in enumerate(self.events)}
        self.pending=name,tuple(recent[x] for x in args),args
        return request


def alternate(earlier,x,y,seed):
    a=Latest(seed)
    while True:
        pair=a.send()
        if pair is None:break
        name,args=pair
        result=call(x if name=='X' else y,args)
        a.arrive(encode(result,1))
    assert ordinary(a.events)==ordinary(earlier)
    return tuple(a.events)


def actual(steps,x,y,changes=None,ports=None):
    changes=changes or {}
    ports=ports or {}
    @lru_cache(None)
    def sources(i):
        return tuple(current(ports.get((i,p),k)) for p,k in enumerate(steps[i][1]))
    @lru_cache(None)
    def current(i):
        if i in changes:return changes[i]
        nm=steps[i][0]
        if nm=='given':return steps[i][2]
        return call({'X':x,'Y':y}[nm],sources(i))
    return tuple((steps[i][0],sources(i),current(i)) for i in range(len(steps)))


def outputs(log):
    return tuple(v for _,_,v in log)


def infer(steps,x,y,full=False):
    base=ordinary(steps)
    assert actual(steps,x,y)==base
    observer=FollowEffect(base)
    single=[]
    for i in reversed(range(len(steps))):
        row=actual(steps,x,y,{i:1-steps[i][2]})
        observer.receive(i,row)
        if full:single.append((i,row))
    inferred=observer.latest()
    matching=observer.agreement()
    if full:
        return dict(ordinary=base,exposures=single,affected=observer.links,
                    recent=inferred,agreement=matching)
    return inferred,matching


def rerouted(base,at,place,donor):
    copy=list(base)
    op,p,z=copy[at]
    new=p[:place]+(donor,)+p[place+1:]
    assert copy[donor][2]==copy[p[place]][2] and donor<at
    copy[at]=op,new,z
    return tuple(copy)


def examples():
    first=activity()
    source=tuple(first['acts'])
    second=rerouted(source,4,0,2)
    last=alternate(source,X,Y,0)
    return (source,second,last),first['known']


def early(save=False):
    books,table=examples()
    received=[infer(book,X,Y,True) for book in books]
    assert all(r['ordinary']==received[0]['ordinary'] for r in received)
    assert all(outputs(x)==outputs(y) for (i,x),(j,y) in zip(received[0]['exposures'],received[1]['exposures']))
    assert received[0]['exposures']!=received[1]['exposures']
    for r in received:assert r['recent']==r['agreement']
    record('07-formed.json',dict(known=table,logs=received),save=save)
    return [Copy(r['ordinary'],r['recent'],table) for r in received]


def assignments(values):
    return tuple({a:1-values[a],b:1-values[b]} for a,b in combinations(range(len(values)),2))


def prepare(copies,save=False):
    records=[]
    for agent in copies:
        usual=agent.changed()
        changes=assignments(usual)
        together=agent.effects(changes)
        # A use of one recorded outcome as a whole, and just one of two
        # occurrences at which its value arrives.
        separate=agent.changed(replace={1:0},detail=True)
        one=agent.changed(rewire={(7,0):0},detail=True)
        both=agent.changed(rewire={(7,0):0,(7,1):0},detail=True)
        assert agent.changed()==usual
        records.append(dict(usual=usual,changes=[(tuple(x.items()),y) for x,y in zip(changes,together)],
                            first_change=separate,one_role=one,two_roles=both))
    record('07-before.json',records,save=save)
    return records


def test(predicted,save=False):
    books,_=examples()
    results=[]
    for steps,data in zip(books,predicted):
        expected=tuple(t[1] for t in steps)
        assert expected==infer(steps,X,Y)[0]
        pairs=[]
        for modifications,formed in data['changes']:
            observed=outputs(actual(steps,X,Y,dict(modifications)))
            assert observed==formed
            pairs.append(observed)
        for key,ed,rew in [('one_role',{}, {(7,0):0}),('two_roles',{}, {(7,0):0,(7,1):0}),
                           ('first_change',{1:0},{})]:
            here=actual(steps,X,Y,ed,rew)
            assert outputs(here)==tuple(q[-1] for q in data[key])
        results.append(dict(actual=steps,replies=pairs))
    first,twin,later=results
    diffs=[]
    for i,(a,b) in enumerate(zip(first['replies'],twin['replies'])):
        if a!=b:
            diffs.append([predicted[0]['changes'][i][0],a,b])
    assert diffs and first['replies'][0][4]==1 and twin['replies'][0][4]==0
    assert predicted[0]['one_role'][7][-1]==0 and predicted[0]['two_roles'][7][-1]==1
    record("07-after.json",dict(results=results,separate=diffs),save=save)
    return diffs


def wider(save=False):
    totals=Counter()
    packets=[]
    for seed,x,y in product((0,1),TABLES,TABLES):
        activity_log=activity(x,y,seed)
        if len(activity_log['known'])!=8:continue
        source=tuple(activity_log['acts'])
        later=alternate(source,x,y,seed)
        variations=assignments(tuple(z[2] for z in source))
        results=[]
        single=[]
        for book in (source,later):
            earlier,by_recurrence=infer(book,x,y)
            assert earlier==by_recurrence==tuple(q[1] for q in book)
            sim=Copy(ordinary(book),earlier,activity_log['known'])
            formed=sim.effects(variations)
            results.append(formed)
            actual_values=tuple(outputs(actual(book,x,y,m)) for m in variations)
            assert formed==actual_values
            single.append([outputs(actual(book,x,y,{ix:1-v})) for ix,(_,_,v) in enumerate(book)])
            totals['reconstructions']+=1
            totals['double_changes']+=len(formed)
        codes=[int(a!=b) for a,b in zip(*results)]
        totals['different_on_some_joint']+=int(any(codes))
        totals['different_on_some_single']+=int(single[0]!=single[1])
        packets.append([seed,x,y,[q[1] for q in source],[q[1] for q in later],
                        ''.join(map(str,codes)),int(single[0]!=single[1])])
    record("07-more.jsonl.gz",packets,save=save)
    record("07-counts.json",dict(totals),save=save)
    return totals


def run(save=False):
    copies=early(save)
    planned=prepare(copies,save)
    diff=test(planned,save)
    return diff,wider(save)

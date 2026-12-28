"""Examiner. The response on a new course may leave fewer acts to make."""
from itertools import product
from collections import Counter
from record import record
from availability import Opening,Deadline,opening_record
from acts import encode
from expressions import X,Y,call,activity,TABLES
from edits import actual
from uses import FollowEffect


def course(x=X,y=Y,seed=0,wait=False,change=None,report=None,prevent=(),missing=()):
    a=Opening(seed,wait)
    acts=[]
    change=change or {}
    report=report or {}
    t=0
    while True:
        z=a.send()
        if z is None:break
        t+=1
        n,v=z
        mark=call(x if n=='X' else y,v)
        sent=change.get(t,mark) if t not in missing else None
        observation=report.get(t,sent)
        a.arrive_at(encode(sent,1),encode(observation,1),t not in prevent)
        acts.append((z,mark,sent,observation,a.after[-1][0]))
    return dict(acts=acts,events=tuple(a.events),ready=a.after,registered=a.log.carry())


def expose(save=False):
    old=course()
    assert old['events']==tuple(activity()['acts'])
    stable=(0,)+X[1:]
    changed=dict(ordinarily=old,actual_return=course(change={1:0}),report_only=course(report={1:0}),
       not_admitted=course(prevent=(1,)),absent=course(missing=(1,)),later=course(change={6:0}),
       stable_rule=course(x=stable),waiting=course(wait=True))
    fixed=actual(old['events'],X,Y,{1:0})
    assert len(fixed)==9
    assert all(len(changed[k]['events'])==3 for k in ('actual_return','not_admitted','absent','stable_rule'))
    assert changed['report_only']['events']==old['events']
    assert changed['report_only']['registered']!=old['registered']
    assert changed['later']['ready']==old['ready']
    assert old['events']==changed['waiting']['events']
    assert old['ready'][0]!=changed['waiting']['ready'][0]
    assert old['ready'][1:]==changed['waiting']['ready'][1:]
    record('08-course.json',dict(activity=changed,fixed=fixed,
                 fixed_stable=actual(old['events'],stable,Y)),save=save)


def acquire(save=False):
    learned=[]
    public=[]
    hidden=[]
    for wait in (False,True):
        pulses=[]
        other=[]
        detail=[]
        for seed,i,j in product((0,1),repeat=3):
            q=course(seed=seed,wait=wait,change={1:i,2:j})
            pulses.append((seed,i,q['ready'][0][0]))
            other.append((seed,i,None))
            detail.append((seed,i,j,q['events'],tuple(u[0] for u in q['ready'][:2])))
        learned.append(opening_record(pulses))
        hidden.append(opening_record(other))
        public.append(detail)
    assert hidden[0]==hidden[1]
    assert [row[:4] for row in public[0]]==[row[:4] for row in public[1]]
    assert learned[0]!=learned[1]
    record('08-early.json',dict(inputs=public,formed=learned,without=hidden),save=save)
    return learned,hidden


def during(data,save=False):
    learned,hidden=data
    delivery=[]
    for seed,first in product((0,1),repeat=2):
        versions=[Deadline(b[0]).enter(seed,first) for b in (learned[0],learned[1],learned[0],hidden[0])]
        assert versions[0]==versions[2] and versions[1]==() and versions[3] is None
        assert bool(versions[0])==(seed!=first)
        delivery.append((seed,first,versions))
    record('08-transfer.json',delivery,save=save)


def sweep(save=False):
    rows=[]
    counts=Counter()
    for seed,x,y in product((0,1),TABLES,TABLES):
        a=course(x,y,seed)
        b=course(x,y,seed,True)
        assert a['events']==b['events'] and a['registered']==b['registered']
        assert a['ready'][1:]==b['ready'][1:]
        earlier=a['ready'][0]!=b['ready'][0]
        assert earlier==(call(x,(seed,seed))!=seed)
        first=course(x,y,seed,change={1:1-call(x,(seed,seed))})
        fixed=actual(a['events'],x,y,{1:1-call(x,(seed,seed))})
        n=len(a['events'])
        m=len(first['events'])
        assert n==len(fixed)
        counts[n,m]+=1
        rows.append([seed,x,y,n,m,int(earlier)])
    record('08-wide.jsonl.gz',rows,save=save)
    return sorted(counts.items())


def departures(save=False):
    # Two nominal input suppliers. An extra condition in the second
    # mechanism can never be seen under a single change at this baseline.
    def delivery(bits,mixed):
        a,b,c=bits
        return a if not mixed else int(bool(a or (b and c)))
    def seen(bits,mixed):
        z=delivery(bits,mixed)
        return (('given',(),bits[0]),('given',(),bits[1]),('given',(),bits[2]),('read',(z,),z))
    probes=[]
    for mixed in (False,True):
        z=FollowEffect(seen((0,0,0),mixed))
        for i in range(4):
            v=tuple(int(i==j) for j in range(3))
            trial=seen(v,mixed)
            if i==3:trial=trial[:-1]+(('read',(0,),1),)
            z.receive(i,trial)
        probes.append((z.latest(),z.agreement()))
    assert probes[0]==probes[1]
    outputs=[(b,delivery(b,False),delivery(b,True)) for b in product((0,1),repeat=3)]
    assert [b for b,x,y in outputs if x!=y]==[(0,1,1)]
    record("08-limit.json",dict(formed=probes,observed=outputs),save=save)


def run(save=False):
    expose(save)
    data=acquire(save)
    during(data,save)
    departures(save)
    return sweep(save)

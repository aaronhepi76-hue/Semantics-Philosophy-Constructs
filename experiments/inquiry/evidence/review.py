"""Investigator's use of the new critic. The critic never receives the
answer sheet or the apparatus. Only the already made proposal is considered."""
from pathlib import Path
import sys,itertools
from copy import deepcopy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from old_trials import setup,goes,stops,common,apart,exercise,sha,dump
from interrupts import ready
from criticism import Reconsider
plan=sha('Before-trusting-a-return.txt')
assert plan=='3cf24a6514e132ae01a06290b63c21581dbef536d919251727fc52b510d6a91d'

def proceed(critic,obtain):
    events=[]
    for _ in range(len(critic.kinds)+1):
        b=critic.consider()
        events.append(dict(judgement=b))
        asked=b['request']
        if asked is None:break
        assert asked not in critic.marks
        actual=obtain(asked)
        events[-1]['reply']=actual
        critic.accept(asked,actual)
    assert events[-1]['judgement']['request'] is None
    return events

def invoke(orders,slots,cross,shared=False,reverse=False,single=False,both=False,cut=False):
    first=exercise(orders,slots,0,cross)
    when=next(row['before'] for row in first['steps'] if row['use']['at']['companion'] is not None)
    # Re-enter just before the first use. No next reading is available.
    from one_edit import advance,prepare
    a,e,u=setup(orders,slots,0,cross)
    for _ in range(when-1):advance(a,e)
    prepare(a)
    if cut:a.keep[e.anchor].clear()
    judgement=u.consider(a)
    earlier=dict(at=judgement)
    if judgement['request'] is not None:
        i=judgement['request']
        v=e.old(i);u.hear(i,v)
        earlier['asked']=i
        earlier['received']=v
        earlier['now']=u.consider(a)
    present=u.consider(a)
    critic=Reconsider(u.kinds,u.anchor,shared,both,reverse,single)
    for i,v in u.slips.items():critic.accept(i,v)
    critic.examine(present['companion'])
    events=proceed(critic,e.old)
    latest=events[-1]['judgement']
    if 'old' in latest:
        assert latest['old'] in ('open',first['did'])
        assert first['actual_m'] in latest['possible']
        if latest['state']=='withdraw':assert present['companion']!=first['actual_m']
        if latest['state']=='required':assert present['companion']==first['actual_m']
    return dict(layout=slots,orders=orders,crossed=cross,shared=shared,reverse=reverse,
             single=single,allow_both=both,blocked=cut,truth=first['actual_m'],did=first['did'],
             before=when,earlier=earlier,without_review=present,review=events)

def varying(n,values,shared=False,both=False,reverse=False,single=False):
    # Independent illustrations of the criticism operation. Positions
    # from one kind are listed first. Here the investigator supplies
    # the challenged connection from 0 to n.
    c=Reconsider('P'*n+'M'*n,0,shared,both,reverse,single)
    c.examine(n)
    for k in [0,n]:c.accept(k,values[k])
    return dict(n=n,unopened_sheet=values,shared=shared,both=both,reverse=reverse,single=single,
                log=proceed(c,values.__getitem__))

def examples():
    cases=[]
    for n in (1,2,3,4):
        v=(0,)+(1,)*(n-1)+(0,1)[:n]+(0,)*max(0,n-2)
        for shared,both,single in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)):
            for v1 in ((0,)*(2*n),v):
                cases.append(varying(n,v1,shared=bool(shared),both=bool(both),single=bool(single)))
    return cases

def main():
    cases=[]
    for t in [(stops,common,False),(goes,apart,False),(stops,apart,False),
                  (goes,apart,True),(stops,apart,True)]:
        for kw in ({},{'reverse':True},{'shared':True},{'single':True},
                      {'both':True},{'cut':True}):
            cases.append(invoke(*t,**kw))
    print(dump(dict(plan=plan,cases=cases,other=examples())))
if __name__=='__main__':main()

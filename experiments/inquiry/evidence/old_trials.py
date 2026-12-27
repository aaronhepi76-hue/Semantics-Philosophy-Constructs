"""Investigator's audit. No crossing between the two uses except via
the explicitly read comparisons and the supplied local addresses."""
import sys,itertools,hashlib
from pathlib import Path
from collections import Counter
from copy import deepcopy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from comparing import Examine
from one_edit import advance,kept,sha,dump
from early import Earlier,compare,sense
from borrowing import Use,supported
plan=sha('Before-the-old-second-step.txt')
assert plan=='1fd7fb81c9ee3a2e2c6465c6bda1c26e68620093ae10e509e141123884cf2232'
common=((0,'M'),(1,'M'),(0,'P'),(1,'P'))
apart=((1,'M'),(0,'M'),(0,'P'),(1,'P'))
stops=('PYM','PYM')
goes=('MPY','PMY')
def setup(orders,layout,m,swap=False,quiet=False):
    e=Earlier(orders,layout,swap=swap,quiet=quiet)
    a=Examine()
    for k in e.copy:a.admit(k)
    a.open(e.level())
    u=Use(e.anchor,tuple(kind for t,kind in layout))
    for i in (e.anchor,m):u.hear(i,e.old(i))
    assert all(sense(order,(0,1,1),s)==(1,0,0) for order in orders for s in 'PMY')
    for i,(t,kind) in enumerate(layout):
        actual=int(len(e.original[t])>=2 and kind in e.original[t][1][0])
        assert e.old(i)==actual
    return a,e,u
def describe(e,m,swap,quiet):
    true=next(i for i,item in enumerate(e.layout) if item==(e.watching,'M'))
    return dict(orders=e.orders,old=e.original,old_traces=e.reports,
            anchor=e.anchor,layout=e.layout,initial_m=m,actual_m=true,
            swapped=swap,disabled=quiet,issued=[e.old(e.anchor),e.old(m)],
            did='continued' if len(e.original[e.watching])>1 else 'stopped')
def result(u,a,e):
    b=u.consider(a)
    log=dict(at=b)
    if b['request'] is not None:
        new=b['request']
        v=e.old(new)
        u.hear(new,v)
        log.update(reply=v,now=u.consider(a))
    return log
def exercise(orders,layout,m,swap=False,quiet=False,bound=48,cap=240):
    a,e,u=setup(orders,layout,m,swap,quiet)
    info=describe(e,m,swap,quiet)
    n=0;rows=[];changes=[]
    prior=None
    for k in range(cap):
        if n>=bound and not a.agenda:break
        # The second process may use only distinctions already available
        # when Examine has prepared its move. No next reading is supplied yet.
        from one_edit import prepare
        b=prepare(a)
        assert b['copy']==tuple(e.copy)
        check=result(u,a,e)
        if check!=prior:
            changes.append(dict(before=k+1,use=check))
            prior=check
        v=e.turn(b['turn'])
        effect=a.receive(v)
        rows.append(dict(before=b,reading=v,effect=effect))
        n+=int(b['question'] is None)
    last=u.consider(a)
    info.update(events=rows,steps=changes,final=last,held=kept(a),ordinary=n,unfinished=a.agenda)
    if not swap:
        if last['companion'] is not None:assert last['companion']==info['actual_m']
        if last['state'] in ('continued','stopped'):assert last['state']==info['did']
    return info
def signature(x):
    first=x['steps'][0]['use']['at']
    waiting=[r for r in x['steps'] if r['use']['at']['state']=='wait']
    outcome=x['final']['state']
    return dict(orders=x['orders'],layout=x['layout'],show=x['initial_m'],
          issued=x['issued'],first=first['state'],size=len(x['events']),end=outcome,
          actual=x['did'],relation=x['final']['companion'],true=x['actual_m'],
          wanted=[(r['before'],r['use']['at']['request']) for r in waiting],
          settled=next((d['before'] for d in x['steps'] if d['use']['at']['state'] in ('continued','stopped','wait')),None),
          swapped=x['swapped'],trace=hashlib.sha256(dump(x).encode()).hexdigest())
def main_cases():
    cases=[]
    for orders,slots,twist,mute in [(stops,common,False,False),(goes,apart,False,False),
                   (stops,apart,False,False),(goes,apart,True,False),
                   (stops,common,False,True),(goes,apart,False,True)]:
        cases.append(exercise(orders,slots,0,twist,mute))
    same,other,otherstop,mixed,no,none=cases
    assert same['events']==mixed['events'] and same['steps']==mixed['steps']
    assert same['issued']==other['issued']==mixed['issued']==otherstop['issued']==[0,0]
    assert other['events']==otherstop['events']
    assert no['events']==none['events'] and no['steps']==none['steps']
    assert same['events'][:11]==other['events'][:11]
    return cases
def census():
    items=[]
    for choices in [('PYM','YPM'),('PMY','MPY')]:
        for orders in itertools.product(choices,repeat=2):
            for order in itertools.permutations(common):
                for m in [i for i,(_,kind) in enumerate(order) if kind=='M']:
                    for crossed in (False,True):
                        t=exercise(orders,order,m,crossed)
                        items.append(signature(t))
    return items
def main():
    print(dump(dict(plan=plan,examples=main_cases(),all=census())))
if __name__=='__main__':main()

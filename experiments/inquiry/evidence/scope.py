"""Investigator's copies. Committed measurement first, changes second."""
from pathlib import Path
from dataclasses import asdict,replace
from itertools import product
from copy import deepcopy
from collections import Counter
import sys,hashlib,json
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
from returns import *
plan=sha('Before-the-use.txt')
assert plan=='56df525d3723ec241fe945408c64c49cc26af8182ca1d59e83b55da55e3dd43b'
P=(0,0,1,2);S=(0,1,1,0)
reference=run(P,S)
def stop(k):
    env=Surface(P,S)
    visitor=start(env)
    for j in range(k):
        assert activate(visitor,env)==reference['events'][j]
    return visitor,env
def decision(a):
    x,d=a.next_place()
    return dict(x=x,forecast=asdict(a.pending),todo=a.program,changes=d)
def what_launched():
    a,e=stop(9)
    tenth=decision(a)
    signal=e.exercise(tenth['x'])
    events=[]
    for reply in [0,1]:
        for prediction in [None,0,1]:
            b=deepcopy(a)
            b.pending=replace(b.pending,expectation=prediction)
            rec=b.receive(reply)
            r=decision(b)
            events.append(dict(replaced_by=prediction,received=reply,record=asdict(rec),next=r))
    # Alter only the writer's notes before continuing.
    revised=deepcopy(tenth);revised['forecast']['expectation']='unknown'
    a.receive(signal)
    return dict(step10=tenth,ordinary_reply=signal,checks=events,amended_report=revised,after_amendment=decision(a))
def after_request():
    a,e=stop(10)
    committed=decision(a)
    reply1=e.exercise(committed['x'])
    result=[]
    for left in (0,1):
        a1=deepcopy(a);a1.receive(left)
        nxt=decision(a1)
        e1=deepcopy(e)
        reply2=e1.exercise(nxt['x'])
        for right in (0,1):
            a2=deepcopy(a1);a2.receive(right)
            j=decision(a2)
            result.append(dict(gave=(left,right),real=(reply1,reply2),next=nxt,
                       on_completion=j,kept=detail(a2)))
    return dict(step11=committed,possibilities=result)
def particular():
    a,e=stop(14)
    trials={}
    assert a.next_place()[0]==0
    original=deepcopy(a.uses[0])
    def save(key):
        t=a.forecast(0)
        trials[key]=asdict(t)
    save('actual')
    a.uses[0].clear()
    save('blocked during application')
    a.uses[0][2]=original[1]
    save('C in use instead')
    a.uses[0]={1:('other description',)}
    save('description alone')
    a.uses[0]=original
    save('restored')
    actual=a.strokes[:]
    a.strokes[-3]=2
    save('substitute C for B in current memory')
    a.strokes=actual
    # Hold every actual choice in place and let a fresh sensory reply reach
    # the new numerical forecast, before resuming unaided business.
    return dict(variants=trials,real_reply=e.exercise(0))
def held_moves():
    # Examiner fixes the settings to the original first 14. Every other
    # reading can vary independently. No stored use at A is installed.
    moves=tuple(r['before']['motion'] for r in reference['events'][:14])
    marks=tuple(r['reply'] for r in reference['events'][:14])
    counts=Counter()
    n=sum(x!=0 for x in moves)+3
    for values in product((0,1),repeat=n):
        val=iter(values)
        a=Visitor()
        for i in range(4):a.admit(next(val) if i else S[0])
        for x,actual in zip(moves,marks):
            a.program=()
            a.check=None
            a.resolve()
            a.pending=a.forecast(x)
            a.receive(next(val) if x else actual)
        a.program=()
        a.check=None
        a.resolve()
        t=a.forecast(0)
        counts[t.examples,t.settled_by,t.expectation]+=1
    return dict(moves=moves,free=n,results=[(k,v) for k,v in counts.items()])
def free_moves():
    # Single changes in a fresh prefix. Thereafter all requests and
    # replies arise on that copy. Stop at the first new request difference.
    data=[]
    for j in range(14):
        a,e=stop(j)
        question=decision(a)
        v=e.exercise(question['x'])
        a.receive(1-v)
        for k in range(j+1,15):
            before=decision(a)
            expected=reference['events'][k]['before']
            if before['x']!=expected['motion'] or k==14:break
            a.receive(e.exercise(before['x']))
        data.append(dict(changed_visit=j+1,place=question['x'],step=k+1,next=before['x'],
                         ordinary=expected['motion'],value=before['forecast']['expectation']))
    return data
def change():
    tests=[]
    for j in [11,14,25]:
        a,e=stop(j)
        # From this point movement at B ceases to turn A. The two local
        # signs do not change at disconnection. All deliveries are faithful.
        e.after=((0,1),(1,),(2,),(3,))
        later=[]
        for k in range(90):
            s=activate(a,e);later.append(s)
            if 0 in a.unsettled and k>28:break
        tests.append(dict(after=j,later=later,unused=a.unsettled,retains=detail(a),
                      last_forecast=asdict(a.forecast(0))))
    return tests
def main():
    print(dump(dict(plan=plan,initial=what_launched(),response=after_request(),
         step15=particular(),controlled=held_moves(),free=free_moves(),cut=change())))
if __name__=='__main__':main()

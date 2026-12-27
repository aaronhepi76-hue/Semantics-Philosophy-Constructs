"""Examiner-only emitters. No assignment appears in a sample."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product
from collections import Counter
from apparatus import (microphones,trial,SCENES,SHAPES,plan,record,encode,digest,sparse)
from listener import Side
from use import deliver

TIMES=(20,22,30)
# Each pair names the independent controls at left and right at one time.
def identities():
    for mid in ('ab','ba'):
        for last in ('ab','ba','cd'):
            yield ('ab',mid,last)


def physical(seq,wiring):
    return {(u,k):(wiring[k].index(u),values[wiring[k].index(u)])
            for k,(_,values) in enumerate(seq) for u in wiring[k]}


def actual(events):
    seq=[]
    for (_,k),(site,v) in sorted(events.items()):
        seq.append((TIMES[k], (v,0) if site==0 else (0,v)))
    return seq


def measure(events,shape):
    mix=microphones(actual(events),shape)
    w=Side(shape=='signed')
    log=deliver(w,mix)
    return dict(pressure=sparse(mix),report=log,state=w.state())


def truth(events,wiring):
    out=[]
    for name in wiring[2]:
        if (name,1) not in events:
            out.append('first')
        else:
            v=events[name,2][1]-events[name,1][1]
            out.append('rise' if v>0 else 'fall' if v<0 else 'level')
    return tuple(out)


def test(seq,shape):
    ref=None
    answers=[]
    for wiring in identities():
        events=physical(seq,wiring)
        log=measure(events,shape)
        if ref is None:
            ref=log
        assert log==ref
        operations=[]
        for (name,k),(site,v) in sorted(events.items()):
            altered=events.copy()
            altered[name,k]=(site,3 if v!=3 else 1)
            copy=measure(altered,shape)
            assert copy['pressure']!=ref['pressure']
            changed=[(a[0],a[1]) for a,b in zip(log['report'],copy['report'],strict=True)
                     if a!=b]
            assert (TIMES[k]+5,site) in changed
            assert all(t>=TIMES[k]+5 and j==site for t,j in changed)
            if k==0:assert (35,site) not in changed
            operations.append(dict(emitter=name,time=TIMES[k],varied_place=site,
                                   changed_entries=changed,actual_later=truth(altered,wiring),
                                   recorded_later=[s[-1] for s in copy['report'][-2:]]))
        answers.append(dict(path=wiring,required_at_places=truth(events,wiring),edits=operations))
    return dict(ordinary=ref,alternatives=answers)


def main():
    rows=[]
    counts=Counter()
    for name,z,shape in product(SCENES,product((1,2,3),repeat=2),SHAPES):
        testrow=test(trial(name,z),shape)
        possibilities=set(m['required_at_places'] for m in testrow['alternatives'])
        counts[len(possibilities)]+=1
        rows.append(dict(scene=name,final=z,shape=shape,possibilities=sorted(possibilities),**testrow))
    record('outside',dict(plan=plan('03'),counts=counts,cases=rows))
    print(counts)
    a=next(r for r in rows if (r['scene'],r['final'],r['shape'])==('A',(2,2),'short'))
    print(a['ordinary']['report'])
    for k in a['alternatives']:
        print(k['path'],k['required_at_places'])


if __name__=='__main__':
    main()

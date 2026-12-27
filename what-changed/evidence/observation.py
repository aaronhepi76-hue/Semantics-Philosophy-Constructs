"""Report interventions in the finite scope of plan 11.
The reporting function is replaced only for the duration of one step
on a receiving copy. All examiner comparisons happen outside that step.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import json
from itertools import product
from copy import deepcopy
from collections import Counter
from contextlib import contextmanager
import course,circle
from apparatus import plan,record,digest,encode,SHAPES,ZERO,microphones
from assignment import scene,X,Y,CUT,END,exchange,check_rows
from moving import stimulus,FIXED,ROUND,NEAR
from use import deliver

WORDS=('below','equal','above')
PLACES=('new','again')
MARKS=tuple(product(WORDS,PLACES))
SINGLE=(ZERO,(0,1),(0,2),(0,3),(1,0),(2,0),(3,0))


@contextmanager
def reporting(module,function):
    ordinary=module.compare
    module.compare=function
    try:
        yield
    finally:
        module.compare=ordinary


def association(w,advanced=0):
    # Advance the address by one after the step. The history is one tick older.
    ((site,value,tails),)=w.slots[8+advanced]
    assert site==0 and value==2
    assert [(d,n,total) for d,n,total,seen in tails]==[(9,8,15),(9,8,17)]
    return tuple(row[3] for row in tails)


def output(rows):
    if not rows:return ()
    ((j,x,entries),)=rows
    assert len(entries)==2 and all(q[:2]==(9,8) for q in entries)
    return tuple(y[2:] for y in entries)


def downstream(results):
    bits=tuple((int(a=='below'),int(b=='again')) for a,b in results)
    r=check_rows(bits)
    return dict(bits=bits,kept=r['kept'],next=[p['forecast'] for p in r['later']])


def project(results):
    return tuple(tuple(sorted(z)) for z in zip(*results)) if results else ((),())


def modified(original,name):
    def altered(payload,here):
        n,total,seen=payload
        if isinstance(name,tuple):
            k={15:0,17:1}[total]
            return (n,*name[k])
        count,a,b=original(payload,here)
        if name=='invert_strength':
            a=WORDS[2-WORDS.index(a)]
        if name=='invert_places':
            b=PLACES[1-PLACES.index(b)]
        return count,a,b
    return altered


def first(shape):
    z=[]
    counts=Counter()
    present=[]
    definitions=list(product(MARKS,repeat=2))+['invert_strength','invert_places']
    ordinary=course.compare
    history=microphones(scene(X),shape,END)[:CUT]
    base=course.Course(shape=='signed')
    deliver(base,history)
    original=base.state()
    for arriving in SINGLE:
        results=[]
        tape=microphones(scene(X,arriving),shape,END)
        assert tape[:CUT]==history
        frame=tape[CUT]
        for alt in (False,True):
            before=deepcopy(base)
            if alt:exchange(before)
            counterpart=course.Course(shape=='signed')
            deliver(counterpart,microphones(scene(Y if alt else X),shape,END)[:CUT])
            assert counterpart.state()==before.state()
            q=association(before)
            ref=deepcopy(before)
            expected=output(ref.step(frame))
            assert association(ref,1)==q
            results.append(expected)
            follow=arriving==(0,2)
            baseline=downstream(expected) if follow else None
            unique=set()
            edits=[]
            for act in definitions:
                run=deepcopy(before)
                assert run.state()==before.state()
                with reporting(course,modified(ordinary,act)):
                    changed=output(run.step(frame))
                assert course.compare is ordinary
                assert run.state()==ref.state()
                assert association(run,1)==q
                assert frame==tape[CUT] and base.state()==original
                if isinstance(act,tuple):
                    assert changed==(tuple(sorted(act)) if any(arriving) else ())
                    unique.add(changed)
                if changed!=expected:counts['changed_joint']+=1
                old=downstream(changed) if follow else None
                if old!=baseline:counts['changed_worker']+=1
                counts['reverse_comparisons']+=1
                edits.append(dict(edit=act,answer=changed,old=old))
            assert len(unique)==(21 if any(arriving) else 1)
            if follow:
                assert edits[-1]['answer']!=expected
                assert edits[-1]['old']['kept']!=baseline['kept']
            z.append(dict(shape=shape,association=q,arrival=arriving,frame=frame,
                          answer=expected,worker=baseline,edits=edits))
        p1,p2=map(project,results)
        assert p1==p2
        if results[0]!=results[1]:present.append(arriving)
        assert (results[0]!=results[1])==(arriving==(0,2))
    return dict(single_events_changing_joint=present,counts=counts),z


def position(rows):
    return sorted({r[2] for group in rows[1] for r in group if r[0]==0})


def motion():
    rows=[]
    ordinary=circle.compare
    counts=Counter()
    for name,way in [('clockwise',ROUND),('still',FIXED),('approach',NEAR)]:
        across=[]
        for strength in (1,2,3):
            first=(strength,2) if name=='still' else (2,strength)
            tape=stimulus(way,(first,)+( (2,2), )*3)
            w=circle.Circle()
            for pair in tape[:-1]:
                w.step(pair)
            saved=w.state()
            base=deepcopy(w)
            seen=base.step(tape[-1])
            across.append(position(seen))
            cuts=[]
            for word in WORDS:
                def changed(payload,now):
                    n,a,b=ordinary(payload,now)
                    return n,(word if now[0]==0 else a),b
                alternative=deepcopy(w)
                with reporting(circle,changed):
                    result=alternative.step(tape[-1])
                assert w.state()==saved and alternative.state()==base.state()
                assert result[0]==seen[0] and position(result)==[word]
                assert {group[1] for group in result[1]}=={group[1] for group in seen[1]}
                assert circle.compare is ordinary
                counts['reverse_comparisons']+=1
                counts['different']+=result!=seen
                cuts.append(dict(word=word,report=result))
            rows.append(dict(path=name,first=first,zero=position(seen),normal=seen,
                             views=tape,edits=cuts))
        assert across==([['above'],['equal'],['below']] if name!='approach' else
                         [['above','equal'],['equal'],['below','equal']])
    return dict(counts=counts,cases=rows)


def outside():
    previous=json.loads((Path(__file__).resolve().parent/'records/outside.json').read_text())
    rows=previous['cases']
    # These earlier cases were run and explicitly checked in outside.py.
    assert len(rows)==72
    assert all(len(k['alternatives'])==6 and len(k['possibilities'])>=2 for k in rows)
    return dict(scenes=len(rows),outside_assignments_per_scene=6)


def main():
    out=dict(plan=plan('11'),motion=motion(),external=outside())
    lines=[]
    for shape in SHAPES:
        info,z=first(shape)
        print(shape,info)
        out[shape]=info
        lines+=z
    print(out['motion']['counts'])
    record('report_edits',lines,True)
    out['edits_unpacked']=digest(b''.join(encode(v)+b'\n' for v in lines))
    record('observation',out)


if __name__=='__main__':
    main()

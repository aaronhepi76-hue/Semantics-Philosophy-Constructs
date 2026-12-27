"""Interventions and tests for the interval continuation in course.py."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from copy import deepcopy
from itertools import product
from collections import Counter
from apparatus import (SHAPES,plan,record,ZERO,microphones,sparse,encode,digest)
from listener import Side
from interval import Local
from course import Course
from use import deliver

A=(14,24,33,43,52,62)
B=(17,27,36,46,55,65)
COMMON=tuple(sorted(A+B))
BEFORE=67
END=80
E=(1,3)   # site 1, strength 3


def click(time,site,strength):
    return time, ((0,strength) if site else (strength,0))


def scene(first=E,second=None,events=COMMON,origin=0,edits=None):
    edits=edits or {}
    levels={5:first,8:second}
    levels.update((t,(int(t in events[-2:]),2)) for t in events)
    levels.update(edits)
    return tuple(click(t+origin,*v) for t,v in sorted(levels.items()) if v)


def simulate(seq,shape,end=END,cut=BEFORE,mode='normal'):
    raw=microphones(seq,shape,end=end)
    signed=shape=='signed'
    agent={'normal':lambda:Course(signed),'exact':lambda:Course(signed,0),
           'fresh':lambda:Course(signed,fresh=True),'local':lambda:Local(signed),
           'side':lambda:Side(signed)}[mode]()
    earlier=deliver(agent,raw[:cut])
    fork=deepcopy(agent)
    later=deliver(agent,raw[cut:],cut)
    return earlier,fork,later


def main_cases(shape):
    book={}
    for key,p in [('5',(E,None)),('8',(None,E)),('both',(E,(0,1))),('neither',(None,None))]:
        seq=scene(*p)
        book[key]=dict(source=seq,pressure=sparse(microphones(seq,shape,end=END)))
        for kind in ('normal','exact','fresh','local','side'):
            a,w,b=simulate(seq,shape,mode=kind)
            book[key][kind]=dict(before=a,at_cut=w.state(),after=b)
    one,two=book['5'],book['8']
    assert [e for e in one['pressure'] if e[0]>=18]==[e for e in two['pressure'] if e[0]>=18]
    assert one['local']['at_cut']==two['local']['at_cut']
    assert one['side']['at_cut']==two['side']['at_cut']
    assert one['normal']['at_cut']!=two['normal']['at_cut']
    return book


def incoming(w):
    # At tick 67, events at sample 57 and 60 are still present. Look
    # inside those nodes without giving the receiver their time or name.
    assert [k+1 for k,row in enumerate(w.slots) if row]==[7,10]
    return tuple(next(t for t in w.slots[k][0][2] if t[0]==9) for k in (9,6))


def change(w,action):
    if action=='clear_all':
        w.slots=[tuple((j,x,()) for j,x,tails in group) for group in w.slots]
        return
    a,b=incoming(w)
    if action in ('strength','places'):
        assert a[1]==b[1]
    for k,old,other in ((9,a,b),(6,b,a)):
        ((j,x,tails),)=w.slots[k]
        q=set(tails)
        q.remove(old)
        if action=='opposite':
            new=other
        elif action=='strength':
            new=old[:2]+(other[2],old[3])
        elif action=='places':
            new=old[:3]+(other[3],)
        elif action=='cut_first' and k==9 or action=='cut_second' and k==6:
            new=None
        else:
            new=old
        if new is not None:
            q.add(new)
        w.slots[k]=((j,x,tuple(sorted(q))),)


def forks(shape,earlier):
    seq=scene(*earlier)+(click(71,1,2),click(74,1,2))
    stream=microphones(seq,shape,end=86)
    _,base,end=simulate(seq,shape,end=86)
    out={}
    both=all(earlier)
    for name in ['keep','opposite','cut_first','cut_second','clear_all']+(
                  ['strength','places'] if both else []):
        w=deepcopy(base)
        change(w,name)
        assert w.recent()==base.recent()
        altered=w.state()
        copy=deepcopy(w)
        copy.slots=base.slots.copy()
        assert copy.state()==base.state()
        assert deliver(copy,stream[BEFORE:],BEFORE)==end
        late=deliver(w,stream[BEFORE:],BEFORE)
        assert [r[:3] for r in late]==[r[:3] for r in end]
        out[name]=dict(earlier_links=altered[1],after=late,restored=end)
    assert all(r[-1] for r in end)
    assert [r[-1] for r in out['opposite']['after']]==[end[k][-1] for k in (1,0,3,2)]
    for k in (0,1):
        r=out[('cut_first','cut_second')[k]]['after']
        assert r[k][-1]==() and r[1-k]==end[1-k] and r[3-k]==end[3-k]
    silent=deliver(deepcopy(base),[ZERO]*(86-BEFORE),BEFORE)
    assert silent==[]
    return dict(initial=incoming(base),ordinary=end,changes=out,silent=silent)


def model(sig,side=1,now=2):
    # A separate sum and list of places along the specified six-event
    # family, for this illustrative comparison only.
    past=([sig] if sig is not None else [])+[(0,2)]*5
    counts=len(past)
    delta=now*counts-sum(v for j,v in past)
    return counts,('above' if delta>0 else 'below' if delta<0 else 'equal'),(
        'again' if any(m==side for m,v in past) else 'new')


def vary(shape):
    table=[]
    choices=list(product((0,1),(1,2,3)))
    earlier=[None]+choices
    for a,b in product(earlier,repeat=2):
        for later_a,later_b in product(choices,repeat=2):
            seq=scene(a,b,edits={62:later_a,65:later_b})
            w=Course(shape=='signed')
            r=deliver(w,microphones(seq,shape,end=END))[-2:]
            for observation,old,fresh in zip(r,(a,b),(later_a,later_b)):
                assert observation[-1]==((10,*model(old,*fresh)),)
            table.append([a,b,later_a,later_b,r])
    return table


def steps(shape):
    details=[]
    for t in COMMON[:-2]:
        for pos,x in product((0,1),(1,2,3)):
            seq=scene((0,2),(0,2),edits={t:(pos,x)})
            a,w,later=simulate(seq,shape)
            i=0 if t in A else 1
            same=(10,6,'equal','new')
            assert later[1-i][-1]==(same,)
            new=(10,6,('above','equal','below')[x-1],('new','again')[pos])
            assert later[i][-1]==(new,)
            details.append(dict(when=t,substitute=(pos,x),end=later))
    return details


def clocks(shape):
    summary=Counter()
    book=[]
    for gaps in product((9,10),repeat=6):
        t=5
        seq=[click(5,1,3),click(8,0,1)]
        for i,d in enumerate(gaps):
            t+=d
            seq.extend((click(t,int(i==5),2),click(t+3,int(i==5),2)))
        for offset in (0,3):
            what=tuple((k+offset,x) for k,x in seq)
            a,w,b=simulate(what,shape,end=89,cut=t+offset+5)
            exp=[(gaps[-1],6,'below','again'),(gaps[-1],6,'above','new')]
            outcome=[z[-1] for z in b]
            assert outcome==[(x,) for x in exp]
            book.append([gaps,offset,b])
            summary['checked']+=1
    return summary,book


def holes(shape):
    cases=[]
    for at in COMMON[:-2]:
        seq=scene(E,(0,1),edits={at:None})
        _,w,b=simulate(seq,shape)
        cases.append(dict(omitted=at,out=b))
    return cases


def main():
    out=dict(plan=plan('05'))
    tables=[]
    for shape in SHAPES:
        core=main_cases(shape)
        for k,v in core.items():
            print(shape,k,v['normal']['after'])
        assert all(not r[-1] for r in core['5']['exact']['after'])
        fork=forks(shape,(E,None))
        both=forks(shape,(E,(0,1)))
        assert core['5']['normal']['at_cut']==fork_state(shape)
        patterns,clock=clocks(shape)
        varied=vary(shape)
        edits=steps(shape)
        broken=holes(shape)
        tables.append(dict(varied=varied,steps=edits,clock=clock,broken=broken))
        out[shape]=dict(core=core,one=fork,two=both,periods=patterns,broken=broken)
        print(shape,'variants',len(varied),'clocks',patterns,'steps',len(edits))
    assert tables[0]==tables[1]
    lines=[dict(family=name,case=r) for name,l in tables[0].items() for r in l]
    record('lasting_variations',lines,True)
    out['variations_unpacked']=digest(b''.join(encode(r)+b'\n' for r in lines))
    record('lasting',out)


def fork_state(shape):
    _,w,_=simulate(scene(E,None),shape)
    a=deepcopy(w)
    change(a,'opposite')
    assert a.state()==simulate(scene(None,E),shape)[1].state()
    return w.state()


if __name__=='__main__':
    main()

"""Intervene at the point where two perceived values might be used.
Actual episodes, imposed memory changes and directed movement are separate."""
import sys,itertools,json
from pathlib import Path
from copy import deepcopy
from dataclasses import asdict,replace
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from signs import *
plan=sha('Before-the-two-records.txt')
assert plan=='c459a9adab22c19da53d638c1c539cbef46b62db19404c55b1a0a4c5de4cadef'
P=(0,0,1,2);S=(0,1,1,0)
def start_copy(k,p=P,s=S,u=1):
    a,e=make(p,s,u,WithSigns)
    course=[]
    for i in range(k):course.append(activate(a,e))
    return a,e,course
def at_use():
    a,e,t=start_copy(16)
    assert a.last[0]==(14,0,11)
    assert a.strokes[11:]==[(1,1),(2,0),(2,1),(3,1),(3,0)]
    asked=a.next_place()
    assert asked==(0,[]) and a.pending.expectation==0
    results=[]
    for vals in itertools.product((0,1),repeat=6):
        clone=deepcopy(a)
        clone.last[0]=(14,vals[0],11)
        for j,v in enumerate(vals[1:],11):
            clone.strokes[j]=(clone.strokes[j][0],v)
        f=clone.forecast(0)
        results.append((vals,f.expectation,f.examples))
    def see(b):return asdict(b.forecast(0))
    variants={}
    b=deepcopy(a)
    variants['base']=see(b)
    target=b.uses[0]
    note=target.pop((1,1))
    variants['withhold']=see(b)
    target[1,0]=note
    variants['opposite sign']=see(b)
    del target[1,0];target[1,1]=('amended evidence description',)
    variants['description']=see(b)
    target[1,1]=note
    variants['restore']=see(b)
    for j in (2,3,5,7,9,11):
        b=deepcopy(a)
        assert b.strokes[j][0]==1
        b.strokes[j]=(1,1-b.strokes[j][1])
        variants['just B at visit '+str(j+1)]=see(b)
    for j in (12,13,14,15):
        b=deepcopy(a)
        b.strokes[11],b.strokes[j]=b.strokes[j],b.strokes[11]
        variants['move B to '+str(j+1)]=see(b)
    b=deepcopy(a)
    b.strokes[9],b.strokes[11]=b.strokes[11],b.strokes[9]
    variants['exchange B across the last A']=see(b)
    return dict(prefix=t,step17=asdict(a.pending),variants=variants,point=results,returned=e.exercise(0))
def directed():
    a,e,prefix=start_copy(16)
    cases=[]
    for n in range(5):
        for intro in itertools.product((0,1),repeat=n):
            c,f=deepcopy((a,e))
            seq=intro+(0,1,2,3,0)
            transcript=[]
            for x in seq:
                ticket=impose(c,x)
                v=f.exercise(x)
                transcript.append((x,v,ticket.expectation))
                c.receive(v)
            cases.append(dict(intro=intro,contacts=transcript,prepared=asdict(ticket),
                            held=detail(c)))
    return cases
def natural():
    uses=[]
    for u in (1,0):
        for i,j in itertools.product((0,1),repeat=2):
            x=(i,j,1,0)
            path=run_case(P,x,u)
            joined=run_case((0,1,2,3),x,u,coupling=related(P))
            assert path['events']==joined['events']
            seen=set()
            taken=[]
            for n,c in enumerate(path['events']):
                f=c['before']['prepared']
                if f['place']!=0:continue
                inp=f['intervened'];other=[v for m,v in inp if m==1]
                if f['trial'] is None and f['settled_by'] and len(other)==1:
                    taken.append(dict(n=n+1,actual=c['reply'],signs=(f['reading'],other[0]),
                         new=inp not in seen,prepared=f))
                seen.add(inp)
            uses.append(dict(u=u,initial=x,held=path['used'],unfinished=path['ordinary']<24,
                             courses=taken))
    return uses
def apply_next(a):
    name,steps=a.next_place()
    return dict(next=name,prepared=asdict(a.pending),steps=steps,todo=a.program)
def earlier():
    answers=[]
    for k in (9,12,16,20):
        a,e,history=start_copy(k)
        changes={}
        for mode in ['actual','remove','obscure reference','block retention by omission of both confirming comparisons',
                     'obscure reference and omit confirmation','withhold every sign of B1 in earlier comparisons at A']:
            b=deepcopy(a)
            if mode in ['remove','block retention by omission of both confirming comparisons','withhold every sign of B1 in earlier comparisons at A']:
                b.uses[0].pop((1,1),None)
            if mode in ['obscure reference','obscure reference and omit confirmation'] and (1,1) in b.uses[0]:
                b.uses[0][(1,1)]=('annotation changed',)
            if 'confirm' in mode:
                b.rows[0]=[r for r in b.rows[0] if r.right not in (10,12)]
            if mode.startswith('withhold'):
                b.rows[0]=[r for r in b.rows[0] if (1,1) not in r.moves]
            trial=apply_next(b)
            changes[mode]=dict(before=trial,uses=detail(b))
        answers.append(dict(after=k,results=changes))
    withheld=[]
    for k in range(16):
        a,e,_=start_copy(k)
        a.next_place()
        if a.pending.expectation is None:continue
        b=deepcopy(a)
        b.pending=replace(b.pending,expectation=None)
        v=e.exercise(a.pending.place)
        assert a.receive(v)==b.receive(v)
        assert vars(a)==vars(b)
        withheld.append(k+1)
    return dict(bridges=answers,without_forecast=withheld)
def blocked():
    # A proposed sign is not a command. Maximal available prefixes.
    u=(0,1,0,2)
    t=run_case(u,S,1,cap=120)
    return dict(ordinary=t['ordinary'],pending=t['pending'],used=t['used'],
       completed=t['exercises'],last12=t['events'][-12:])
def main():
    print(dump(dict(plan=plan,point=at_use(),directed=directed(),
                     ordinary=natural(),previous=earlier(),unfinished=blocked())))
if __name__=='__main__':main()

"""Checks carried out by the investigator. The changes of past indications
on copies are kept separate from the ordinary deliveries."""
from pathlib import Path
import sys,json
from itertools import product,permutations
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest
from turning import blank,arrive,indications,trend,from_direction,from_values
plan=digest('Before-a-turn.txt')
assert plan=='6b24d8c6712d374d32a45579550dc984ed542647301eb106ab09bee7a81a5d00'
A=from_direction
B=from_values
earlier=((0,1),(3,5),(0,0),(1,3),(3,0),(2,3))
last=((3,2),(0,2))
identity=(0,1,2,3)


def finish(first):
    return ((first,0),(3,4),(3-first,0),(0,4))


def projection(raw):
    if raw is None:return None
    x,old=raw
    return x,trend(old,x)


def smaller(state):
    rows,wait=state
    assert all(r is None or projection(r[:2])[1]==r[-2] for r in rows)
    return tuple((r[0],r[-2],r[-1]) if r else None for r in rows),projection(wait)


def play(fn,sequence,state=None):
    if state is None:state=blank(4)
    for pair in sequence:
        state=arrive(state,pair,fn)
    return state


def record(sequence):
    rows=[]
    a=b=blank(4)
    for signal in sequence:
        a=arrive(a,signal,A)
        b=arrive(b,signal,B)
        assert smaller(b)==a and indications(a)==indications(b)
        rows.append(dict(delivery=signal,A=a,B=b,now=indications(a)))
    return rows


def local_check():
    # Any other positions stay as they were. An arbitrary current flag
    # is included here, even if a particular pair could never produce it.
    vals=range(1,6)
    waits=[None]+list(product(vals,[None,*vals]))
    actives=[None]+[(x,z,trend(z,x),flag) for (x,z),flag in product(waits[1:],(False,True))]
    count=0
    for w,row,x in product(waits,actives,range(6)):
        b=(row,),w
        a=smaller(b)
        assert smaller(arrive(b,(0,x),B))==arrive(a,(0,x),A)
        count+=1
    triples=0
    for a,b,c in product(vals,repeat=3):
        s=record([(0,a),(0,b),(0,c)])[-1]['now'][0]
        assert s==(trend(b,c), (b-a)*(c-b)<0)
        triples+=1
    return dict(local_transitions=count,positive_triples=triples)


def change_indication(state,how):
    rows,wait=state
    assert rows[1][0]==rows[2][0]==3 and wait is None
    assert {r[-2] for r in rows if r}=={'rise','fall'}
    def change(i,r):
        if not r:return r
        v=rows[3-i][-2] if how=='exchange' else 'first' if how=='clear' else r[-2]
        return r[:-2]+(v,r[-1])
    return tuple(change(i,r) for i,r in enumerate(rows)),wait


def at_turn(state):
    return [i for i,r in enumerate(indications(state)) if r and r[1]]


def example(first):
    sequence=earlier+finish(first)+last
    log=record(sequence)
    assert log[-3]['now'][0][0]==log[-3]['now'][3][0]=='rise'
    target=0 if first==1 else 3
    assert at_turn(log[-3]['A'])==[target]
    assert at_turn(log[-1]['A'])==[0,3]
    for perm in permutations(identity):
        trial=record([(perm[i],x) for i,x in sequence])
        for r,base in zip(trial,log):
            for key in ('A','B'):
                q,w=r[key]
                assert (tuple(q[i] for i in perm),w)==base[key]
    repeats=[]
    for x,y in product((1,2),(4,5)):
        old=((0,x),(3,y))+earlier[2:]
        now=record(old+finish(first))
        assert now[5]['A']==log[5]['A']
        assert (now[5]['B']==log[5]['B'])==(x==1 and y==5)
        assert now[-1]['B']==log[-3]['B']
        repeats.append(dict(starting_pair=(x,y),middle_A=now[5]['A'],middle_B=now[5]['B']))
    copies=[]
    for fn,name in ((A,'A'),(B,'B')):
        state=log[5][name]
        for how in ('unaltered','exchange','clear','restore'):
            if how=='restore':
                changed=change_indication(change_indication(state,'exchange'),'exchange')
                assert changed==state
            else:changed=change_indication(state,how)
            now=play(fn,finish(first),changed)
            which=at_turn(now)
            expect=[target] if fn==B or how in ('unaltered','restore') else [] if how=='clear' else [3-target]
            assert which==expect
            assert all(r is None or r[0]=='rise' for r in indications(now))
            copies.append(dict(device=name,change=how,prior=changed,final=now,reversed_at=which))
    # An ordinary way of exchanging the earlier directions.
    switched=record(((0,5),(3,1))+earlier[2:]+finish(first))
    assert switched[5]['A']==change_indication(log[5]['A'],'exchange')
    assert at_turn(switched[-1]['A'])==[3-target]
    assert switched[-1]['A']==next(x['final'] for x in copies if x['device']=='A' and x['change']=='exchange')
    return dict(ends_first=first,steps=log,starting_variations=repeats,copies=copies,
                exchanged_input=switched)


def constant_mean():
    rows=[]
    for exchange,reverse in product((False,True),repeat=2):
        lo,hi=(1,5,3),(5,1,3)
        if exchange:lo,hi=hi,lo
        assert (sum(lo),len(lo),lo[-1])==(sum(hi),len(hi),hi[-1])==(9,3,3)
        seq=[(i,x) for pair in zip(lo,hi) for i,x in zip((0,3),pair)]
        seq.extend(((3,4),(0,4)) if reverse else ((0,4),(3,4)))
        log=record(seq)
        final=log[-1]
        assert at_turn(final['A'])==([3] if exchange else [0])
        assert final['now'][0][0]==final['now'][3][0]=='rise'
        rows.append(dict(low=lo,high=hi,reverse=reverse,steps=log))
    return rows


def main():
    cases=[example(i) for i in (1,2)]
    left,right=[c['steps'] for c in cases]
    for fn in ('A','B'):
        assert left[-3][fn]!=right[-3][fn]
        assert left[-1][fn]==right[-1][fn]
    print(json.dumps(dict(plan=plan,cases=cases,checks=local_check(),fixed_mean=constant_mean()),
                     indent=1,sort_keys=True))


if __name__=='__main__':
    main()

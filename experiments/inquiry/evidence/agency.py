"""What occasioned the trial and what entered a later use?
No interventions in this file occur during the saved original courses."""
from pathlib import Path
import sys,hashlib,itertools
from copy import deepcopy
from contextlib import contextmanager
sys.path.insert(0,str(Path(__file__).resolve().parent))
import comparing
from one_edit import fresh,prepare,advance,from_word,dump,sha,kept,course
plan=sha('Before-following-the-comparison.txt')
assert plan=='0c99ba60eb83063e160249831f2271c355ec60c9357204e3ce40bddb82a3d031'
ac=from_word('ABAB')
bc=from_word('ABBA')
z=(0,)*4
def reach(p,count,signs=z):
    r,e=fresh(p,signs)
    t=[advance(r,e) for _ in range(count)]
    return r,e,t
def suppress(r,which):
    r.rows=[[row for row in rowset if row.index not in which] for rowset in r.rows]
def forced(p,sequence):
    # The auditor supplies each next movement. The recipient has no control
    # over the sequence. Incomplete proposals do not interrupt it.
    r,e=fresh(p,z)
    history=[]
    for i in sequence:
        ops=r.check()
        r.agenda=()
        r.examination=None
        issued=r.take(i)
        level=e.turn(i)
        direction=r.receive(level)
        history.append(dict(turn=i,reading=level,prepared=issued,effect=direction,
                                ops=ops,held=kept(r),copy=tuple(e.copy)))
    r.check()
    return dict(events=history,end=tuple(e.copy),held=kept(r))
def control():
    a,e,t=reach(ac,11)
    b,f,u=reach(bc,11)
    assert t==u and vars(a)==vars(b)
    v=prepare(a)
    assert v==prepare(b) and vars(a)==vars(b)
    route=a.occupation()*2
    o=forced(ac,route)
    assert o==forced(bc,route) and o['end']==z
    replay=[]
    for p in (ac,bc):
        main=course(p,z)
        seq=[ev['before']['turn'] for ev in main['events']]
        extra=forced(p,seq)
        assert [e['reading'] for e in extra['events']]==[e['reading'] for e in main['events']]
        replay.append(dict(p=p,ordinary=forced(p,route*2)['held'],replay=extra,active=main['held']))
    return dict(both_before_12=v,ordinary=o,replay=replay)
def omission(p,t):
    r,e,_=reach(p,t)
    changes=[]
    for drop in ((),(5,),(6,),(11,),(12,),(13,),(14,),(13,14)):
        if max(drop,default=0)>t:continue
        a,b=deepcopy((r,e));suppress(a,drop)
        steps=[advance(a,b) for _ in range(5)]
        changes.append(dict(omit=drop,steps=steps,held=kept(a),pending=a.agenda))
    return dict(p=p,t=t,changes=changes)
def report():
    r,e,_=reach(ac,10)
    original=prepare(r)
    assert original['prepared']['expectation']==1
    v=e.turn(original['turn'])
    out=[]
    for val in (1,-1,0,None):
        a=deepcopy(r);copy=deepcopy(original)
        copy['prepared']['expectation']=val
        a.receive(v)
        after=prepare(a)
        out.append(dict(issued=copy,after=after))
    assert all(u['after']==out[0]['after'] for u in out)
    return out
def application(p,k):
    a,e,log=reach(p,k-1)
    b=prepare(a)
    i=b['turn']
    f=b['prepared']
    assert f['expectation'] is not None and len(f['fields'])==2
    peer,=[x for x in f['fields'] if x!=i]
    table=[]
    for value in itertools.product((0,1),repeat=4):
        clone=deepcopy(a);clone.ink=list(value)
        table.append(dict(remembered=value,before=clone.all_now(),issued=clone.compare_at(i)))
    checks={}
    for j in f['fields']:
        clone=deepcopy(a)
        reason=clone.keep[i].pop(j)
        checks['omit '+str(j)]=clone.compare_at(i)
        clone=deepcopy(a);clone.keep[i][j]=('other name',)
        assert clone.compare_at(i)==f
        checks['caption '+str(j)]=clone.compare_at(i)
        clone.keep[i][j]=reason
        checks['restore '+str(j)]=clone.compare_at(i)
        assert clone.compare_at(i)==f
    next_reading=e.turn(i)
    effect=a.receive(next_reading)
    return dict(p=p,step=k,peer=peer,before=b,memory=table,controls=checks,
                reading=next_reading,effect=effect)
@contextmanager
def reverse():
    normal=comparing.neighbours
    def other(left,right):
        return tuple(reversed(normal(right,left)))
    comparing.neighbours=other
    try:yield
    finally:comparing.neighbours=normal
def order():
    examples=[]
    for p in [ac,bc,from_word('AABB')]:
        with reverse():
            rev=course(p,z)
        examples.append(rev)
    return examples
def vary():
    # All sign assignments, plus historical renaming and a permutation of
    # slots. Names that never cross the interface cannot act.
    tests=[];orders=[]
    for p in [ac,bc]:
        for w in itertools.product((0,1),repeat=4):
            t=course(p,w)
            reletter=course(tuple(8-3*x for x in p),w)
            later=course(tuple(range(4)),w,later=p)
            assert t['events']==reletter['events']==later['events']
            assert t['held']==later['held']
            tests.append(dict(p=p,values=w,count=len(t['events']),actual=t['held'],
                   uses_C=[(k,r['before']['copy'],r['before']['prepared']['expectation'],r['effect'])
                          for k,r in enumerate(t['events'],1)
                          if r['before']['turn']==2 and len(r['before']['prepared']['fields'])>1]))
        for perm in itertools.permutations(range(4)):
            q=tuple(p[i] for i in perm)
            t=course(q,z)
            back=[()]*4
            for k,line in enumerate(t['held']):back[perm[k]]=tuple(sorted(perm[j] for j in line))
            assert all(p[i]==p[j] for i,row in enumerate(back) for j in row)
            orders.append(dict(old=p,order=perm,new=q,local=t['held'],in_old_names=back))
    return dict(starting=tests,orders=orders)
def main():
    print(dump(dict(plan=plan,control=control(),omit=[omission(ac,11),omission(ac,14),omission(bc,14)],
             forecast=report(),at_use=[application(ac,29),application(bc,29),application(ac,20)],
             reverse=order(),other=vary())))
if __name__=='__main__':main()

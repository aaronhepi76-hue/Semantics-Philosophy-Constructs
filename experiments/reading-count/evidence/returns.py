"""Two different returns to the same visible readings. The examiner specifies both."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from relation import book,recipient,ports,key,m,r,w,task
design=sha256((here/'Before-the-return-to-start.txt').read_bytes()).hexdigest()
assert design=='43b8d974bcb18868d8a7570db0683a364f6632232791b86205a85aa0874d1bf8'
normal=json.loads((here/'relation.json').read_text())['ordinary']['turn']
reference=next(x for x in normal if x['kind']=='ask_R' and x['examiner_only']==[1,0,1])
tests=reference['copy_tests']

def full_states():
    # No restriction on the visible dependencies of M. R is fixed and W toggles.
    def step(a,t):
        return t[int(a,2)]+a[1]+str(1-int(a[2]))
    def at(s,n,t):
        for _ in range(n): s=step(s,t)
        return s
    def orbit(start,t):
        out=[]
        while start not in out:
            out.append(start)
            start=step(start,t)
        return out
    tables=[''.join(a) for a in product('01',repeat=8)]
    checks=[len(tables)]
    for x in tests:
        q=x['proposal']
        assert q['port']==m
        tables=[t for t in tables if int(at(q['start'],len(q['keys']),t)[0])==x['answer']]
        checks.append(len(tables))
    paths={tuple(tuple(orbit(s,t)) for s in book()['openings']) for t in tables}
    assert len(paths)==1
    return dict(counts=checks,tables=tables,paths=next(iter(paths)))

def machine(kind,n=3):
    # Nodes that are reachable from the two starts. No hidden count apart from node identity.
    # R and W can retain their prescribed rules elsewhere, regardless of M.
    assert n>=3
    visible=['000','101']
    succ=[1,0]
    if kind=='ordinary':
        visible+=['110','011']
        succ+=[3,2]
    else:
        for i in range(n):
            visible.append('110' if i%2==0 else '011')
            succ.append(i+3)
        visible.append('111' if n%2==1 else '010')
        if kind=='six':
            succ.append(n+1)
        else:
            assert kind=='seven'
            visible.append('010' if n%2==1 else '111')
            succ.extend([n+3,n+2])
    assert len(succ)==len(visible)=={'ordinary':4,'six':n+3,'seven':n+4}[kind]
    assert all(visible[i][1]==visible[j][1] and visible[i][2]!=visible[j][2] for i,j in enumerate(succ))
    return dict(visible=visible,step=succ,start={'000':0,'110':2})
def at(machine,start,t):
    i=machine['start'][start]
    for _ in range(t): i=machine['step'][i]
    return i

def trace(d,s,length):
    return [d['visible'][at(d,s,i)] for i in range(length+1)]
def distinguish(d,i,j):
    seen=[]
    while (i,j) not in seen:
        seen.append((i,j))
        assert d['visible'][i][1]!=d['visible'][j][1]
        if d['visible'][i][::2]!=d['visible'][j][::2]:
            return dict(steps=len(seen)-1,visited=seen)
        i,j=d['step'][i],d['step'][j]
    return dict(steps=None,visited=seen,repeats=[i,j])

def actual(d,start,count,later_bit):
    recorded=d['visible'][at(d,start,count)]
    current=recorded[0]+str(later_bit)+recorded[-1]
    # Separate later intervention. The original is preserved outside the worker.
    with recipient(book(),'review') as (send,get):
        job=task(int(recorded[0]),True,(1,))
        send(job)
        questions=[]
        reply=get()
        while 'question' in reply:
            q=reply['question']
            assert all(k==key for k in q['keys'])
            trial=at(d,q['start'],len(q['keys']))
            bit=int(d['visible'][trial][ports.index(q['port'])])
            questions.append(dict(proposal=q,answer=bit))
            send(bit)
            reply=get()
        req=reply['response']['ask']
        assert req==w
        z=int(recorded[2])
        send(z)
        issued=get()['issued']
    answer=dict(order=job,copy_tests=questions,before_marker=reply,received=z,issued=issued)
    assert all(answer[k]==reference[k] for k in answer)
    return dict(examiner_only=dict(opening=start,uses=count,then=recorded,later=current),
                worker=answer)
def run():
    results={}
    for k in ['ordinary','six','seven']:
        d=machine(k)
        pairs=[('000',1),('000',3)]
        if k!='ordinary': pairs.append(('110',3))
        results[k]=dict(machine=d,orders=[actual(d,s,t,later) for s,t in pairs for later in (0,1)],
                        paths={s:trace(d,s,6) for s in d['start']})
        if k!='ordinary':
            results[k]['later_use']=distinguish(d,at(d,'000',3),at(d,'110',3))
    delay=[]
    for n in range(3,21):
        d=machine('ordinary')
        for k in ('six','seven'):
            b=machine(k,n)
            assert trace(d,'110',n-1)==trace(b,'110',n-1)
            assert trace(d,'110',n)[-1]!=trace(b,'110',n)[-1]
            sep=distinguish(b,at(b,'000',n),at(b,'110',n))
            assert sep['steps']==(1 if k=='six' else None)
            delay.append([n,k,len(b['visible']),sep['steps']])
    return dict(plan=design,visible_only=full_states(),worlds=results,examples=delay)
if __name__=='__main__':
    print(json.dumps(run(),indent=1,sort_keys=True))

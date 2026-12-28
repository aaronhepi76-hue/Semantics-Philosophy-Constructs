"""A marker with no separate reading of R. The receiver is the same earlier clerk."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from copy import deepcopy
import sys,json
here=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Enable assertions.')
assert sha256((here/'Before-the-relation.txt').read_bytes()).hexdigest()=='8d6973acc2101a2013d01b0663e0246553c80a2317d4b62982d3b54a060476fd'
sys.path.insert(0,str(here))
from message import recipient,task,ports,key,word,bits,m,r,w,maps
sys.path.insert(0,str(here/'earlier/shop'))
from clerk import release
def book():
    evidence=[]
    for state in product(bits,repeat=3):
        for port,bit in ((r,state[1]),(w,1-state[2])):
            evidence.append([key,word(state),port,bit])
    return dict(ports=list(ports),keys=[key],openings=['000','110'],entries=evidence)
def nxt(s,t):
    x,y,z=s
    return (maps[t][x],y,1-z)
def reachable(t):
    seen=set()
    for label in book()['openings']:
        state=tuple(map(int,label))
        while state not in seen:
            seen.add(state);state=nxt(state,t)
    return sorted(seen)
def serve(io,t,state,offer=True,claims=(1,)):
    send,get=io
    job=task(state[0],offer,claims)
    send(job)
    before=get()
    probes=[]
    while 'question' in before:
        q=before['question']
        assert q['start'] in book()['openings'] and set(q['forecasts'])=={0,1}
        sample=tuple(map(int,q['start']))
        for press in q['keys']:
            assert press==key
            sample=nxt(sample,t)
        value=sample[ports.index(q['port'])]
        probes.append(dict(proposal=q,answer=value))
        send(value)
        before=get()
    request=before['response']['ask']
    v=None
    if request!=None:
        assert request==w and offer
        v=state[2]
        send(v)
    issued=get()['issued']
    assert issued==release(before['response'],v)
    return dict(order=job,copy_tests=probes,before_marker=before,received=v,
                 issued=issued,examiner_only=list(state))
def single(t,row,offer=True,claims=(1,)):
    with recipient(book(),'review') as io:
        return serve(io,t,row,offer,claims)
def all_cases():
    results={}
    for t in maps:
        out=[]
        for row in reachable(t):
            for name,offers,claims in [('ask_R',True,(1,)),('both',True,(0,1)),('no_mark',False,(1,))]:
                answer=single(t,row,offers,claims)
                if r in answer['issued']:assert answer['issued'][r]==row[1]
                if m in answer['issued']:assert answer['issued'][m]==row[0]
                out.append(dict(kind=name,**answer))
        results[t]=out
    return results
def use_preparation(data):
    subset=[u for u in data['turn'] if u['kind']=='ask_R']
    prep={}
    for row in subset:
        x,y,z=row['examiner_only']
        p=row['before_marker']['response']
        assert p==prep.setdefault(x,p)
        assert not p['now'] and p['ask']==w and release(p,z)=={r:y}
        assert set(row['issued'])=={r}
    crossed=[]
    for x,z in product(bits,repeat=2):
        a=deepcopy(prep[x])
        truth=release(a,z)
        # These are investigator's edits to the older clerk's actual preparation.
        # No further reading of the first message enters the release routine.
        a['assessment']={}
        a['status']='different description'
        assert release(a,z)==truth
        a['cases']=deepcopy(prep[1-x]['cases'])
        exchange=release(a,z)
        assert exchange!=truth
        b=deepcopy(prep[x])
        b['cases'][str(1-z)][r]^=1
        assert release(b,z)==truth
        b['cases'][str(z)][r]^=1
        assert release(b,z)==exchange
        crossed.append(dict(message=x,mark=z,ordinary=truth,exchanged=exchange,
                          other_branch=release(prep[x],1-z)))
    return dict(before=prep,controls=crossed)
def prior():
    results={}
    final=(1,0,1)
    assert final in reachable('turn')
    for habit in ('keep','turn','high','low'):
        with recipient(book(),'review') as io:
            prev=[serve(io,habit,(v,v,0)) for v in (1,0,1,0)]
            # All last orders are on a machine where M flips. No change is announced.
            last=serve(io,'turn',final)
            results[habit]=dict(previous=prev,last=last,final_machine='turn',
                 usual_machine=(habit=='turn'))
    return results
def study():
    data=all_cases()
    return dict(book=book(),ordinary=data,retained_use=use_preparation(data),past=prior())
if __name__=='__main__':
    print(json.dumps(study(),sort_keys=True,indent=2))

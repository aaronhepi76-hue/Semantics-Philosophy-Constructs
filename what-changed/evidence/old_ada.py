"""A downstream use of current levels. No acoustic classes inside the prior worker."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from copy import deepcopy
from itertools import product
from collections import Counter
from apparatus import ROOT,trial,microphones,SCENES,SHAPES,plan,record,digest,ZERO
from listener import Separate
from prior.candidate import Ada

OPEN=[170,170,170,0,0,0,0,0,0,255]


def state(a):
    return dict(rows=[[a.read(0,i,j) for j in range(3)] for i in range(8,8+a.pages)],
                last_row_matches=[i for i in range(a.r) if (0,i,a.r) in a.links],
                xy=(1,0,1) in a.links)


def passage(seq,shape='short',interface='separated',threshold=2,switch=2,
            withhold=None):
    stream=microphones(seq,shape)
    w=Separate(shape=='signed')
    a=Ada(OPEN,'both')
    frames=[]
    for t,raw in enumerate(stream):
        got=w.step(raw)
        assert got is not None
        levels=got if interface=='separated' else raw
        gate=raw if interface=='mixture' else got
        if gate==ZERO:
            continue
        assert interface=='separated' or shape=='short'
        supplied=tuple(int(v>=threshold) if v else None for v in levels)
        cover=2 if t<35 else switch
        a.start(cover,1)
        steps=[]
        while True:
            msg=a.act()
            j=msg['ask']
            if j is None:
                steps.append(msg)
                break
            assert j in (0,1,2) and j!=cover
            # A silent location, interruption or unrelated contact yields
            # no mark. The real reading at a cover is never given.
            reply=supplied[j] if j in (0,1) and not (t==35 and j==withhold) else None
            a.hear(reply)
            steps.append(dict(**msg,reply=reply))
        # The subsequent cuts here are in the act just completed. Restore its
        # task on copies only. No additional acquisition or rebuild takes place.
        saved=state(a)
        controls={}
        if t==35:
            for i in (8,9):
                b=deepcopy(a)
                b.target=cover
                b.mute=frozenset({(0,i,b.r,-1,-1)})
                actual=b.consider()
                assert actual['ask'] is None
                controls['omit_'+str(i)]=dict(forecast=actual['forecast'],grounds=actual['grounds'])
                assert state(b)==saved
                b.mute=frozenset()
                assert b.consider()==steps[-1]
        answer=steps[-1]['forecast']
        frames.append(dict(tick=t,visit=cover,steps=steps,answer=answer,
                           readings=levels,state=saved,controls=controls))
    return frames


def main():
    assert digest((ROOT/'prior/candidate.py').read_bytes())=='d9640936935808a3a46b8b67e322a4ae765634404804110b5275709918c1d5a9'
    examples=[]
    for name,interface,h in product(SCENES,('separated','mixture','same_gate'),(2,3)):
        frames=passage(trial(name),interface=interface,threshold=h)
        assert [v['tick'] for v in frames]==([25,27,29,35,37] if interface=='mixture' else [25,27,35])
        if interface=='separated':
            assert frames==passage(trial(name),'signed',threshold=h)
        examples.append(dict(scene=name,interface=interface,threshold=h,log=frames))
    probes=[]
    for name,h,(c,off) in product(SCENES,(2,3),[(2,0),(2,1),(2,None),(0,None),(1,None)]):
        frames=passage(trial(name),threshold=h,switch=c,withhold=off)
        assert frames==passage(trial(name),'signed',threshold=h,switch=c,withhold=off)
        if h==2 and name in ('A','B'):
            last=frames[-1]
            assert not last['state']['xy']
            if c==2:
                assert (9 in last['state']['last_row_matches'])==(off==(0 if name=='A' else 1))
            else:
                split=(c==1)==(name=='B')
                assert last['answer']==(None if split else 1)
                assert last['controls']['omit_9']['forecast']==1
        probes.append(dict(scene=name,threshold=h,covered=c,interrupted=off,log=frames))

    varied=[]
    counts=Counter()
    for p,q,h,c in product(product((1,2,3),repeat=2),product((1,2,3),repeat=2),(2,3),(0,1)):
        seq=((20,p),(22,q),(30,(2,2)))
        a=passage(seq,threshold=h,switch=c)
        assert [z['tick'] for z in a]==[25,27,35]
        assert [z['ask'] for z in a[-1]['steps'][:-1]]==[1-c,2]
        last=a[-1]
        cuts=[x['forecast'] for x in last['controls'].values()]
        for k,f in enumerate(cuts):
            counts['changes_omitting_visit_'+str(k+1)]+=f!=last['answer']
        varied.append(dict(first=p,second=q,threshold=h,cover=c,forecast=last['answer'],
                           alternatives=cuts,grounds=last['steps'][-1]['grounds']))
    count=0
    for a,b in product(varied,repeat=2):
        if a['first']<b['first'] and all(a[k]==b[k] for k in ('second','threshold','cover')):
            count+=1
            counts['same_recent_different_result']+=a['forecast']!=b['forecast']
    counts['matched_first_changes']=count
    print(counts)
    for z in probes:
        if z['threshold']==2 and z['scene'] in ('A','B'):
            print(z['scene'],z['covered'],z['interrupted'],z['log'][-1]['state'],z['log'][-1]['answer'])
    record('old_ada',dict(plan=plan('02'),opening=OPEN,examples=examples,probes=probes,
                       paired=varied,counts=counts))


if __name__=='__main__':
    main()

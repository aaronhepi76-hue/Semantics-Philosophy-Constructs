"""Study 4. Work done during one activity supplies a later connection."""
from copy import copy
from collections import defaultdict, Counter
from itertools import product
from bench import NORMAL,REVERSE,tape,opposite,run,marks,Circle,OLD
from late import earlier,walk,histories,free,exhibit
from association import Recent,Coupling,Relay,GivenRole
from uses import Late


def prepare(past,following,coding,local='ab',force=None):
    # Codes configure the outside contacts only. Coupling has fixed unlabelled
    # inventories, and receives only paired pulses.
    machine,history=run(tape(*past))
    upper=Recent(local)
    coupling=Coupling()
    known=GivenRole(local[1])
    log=[]
    for t,frame in enumerate(tape(*following),1):
        output=machine.step(frame)
        coded=marks(output,coding)
        paired=upper.take(coded)
        supplied=tuple((x,(force or {}).get((t,i),y)) for i,(x,y) in enumerate(paired))
        coupling.take(supplied)
        known.take(supplied)
        log.append(dict(frame=frame,pulses=coded,ordinary=paired,supplied=supplied,
                        remain=coupling.state(),known=known.release()))
    return dict(past=past,following=following,log=log,retained=coupling.state(),
                released=coupling.release(),known=known.release())


def send(outgoing,link):
    # Fresh process with no knowledge of the previous case, local alphabet
    # ordering, colour names, light identity, old code or prior states.
    new=Late()
    action=Relay(link)
    trace=[]
    for frame in outgoing:
        first,pairs=new.take(frame)
        action.feed(pairs)
        trace.append([first,pairs,action.read()])
    return trace


def new_episode(long_past,code):
    track=(1,2,3,4,5,0,0) if long_past else (0,)*7
    future=walk((1,)*4)
    device,prefix=run(tape(track))
    coded=[]
    reports=[]
    for view in tape(*future):
        out=device.step(view)
        reports.append(out)
        coded.append(marks(out,code))
    return dict(places=(track,opposite(track)),later=future,ordinary=reports,input=tuple(coded))


def pilot():
    # The connections are frozen before the independent fresh displays.
    use=earlier("++")
    a=walk((1,0,1))
    preps={}
    for code,label in [(NORMAL,'R'),(REVERSE,'S')]:
        for names in ('ab','ba'):
            k=label+names
            p=prepare(use,a,code,names)
            assert p['released']==p['known']==(names[1],code['again'])
            preps[k]=p
    # A single first pair with two different inherited signals and no
    # local repeat. A different exposure has local repeats without both
    # sorts of local first visit. Keep every surviving connection.
    preps['no_local_repeat']=prepare(use,walk((1,)),NORMAL)
    preps['no_conflict']=prepare(earlier("-+"),walk((1,0)),NORMAL)
    preps['broken']=prepare(use,a,NORMAL,force={(2,1):'s'})
    assert not preps['broken']['retained']
    for k in ('no_local_repeat','no_conflict'):
        assert len(preps[k]['retained'])>1
    assert preps['no_conflict']['known']==('b','r')
    # No regime indicator, history or external label is given to send.
    tests={'old':new_episode(True,NORMAL),'unvisited':new_episode(False,REVERSE),
           'old_code_changed':new_episode(True,REVERSE),
           'unvisited_code_changed':new_episode(False,NORMAL)}
    common=tests['old']['input']
    assert common==tests['unvisited']['input']
    assert common!=tests['old_code_changed']['input']
    assert tests['unvisited_code_changed']['input']==tests['old_code_changed']['input']
    res={}
    for name,w in preps.items():
        res[name]={}
        for case,case_data in tests.items():
            shown=case_data['input']
            outcome=send(shown,w['released'])
            res[name][case]=dict(result=outcome[-1][-1],trace=outcome,
               without=send(shown,None)[-1][-1],given=send(shown,w['known'])[-1][-1])
    assert res['Rab']['old']['result']=='.b..b.'
    assert res['Sab']['unvisited']['result']=='......'
    # Matched exposure. Swap the only transferred state, and restore it.
    exchange=[]
    for k,m in product(('Rab','Sab','Rba','Sba'),repeat=2):
        if k==m:continue
        u=preps[k]['released']
        v=preps[m]['released']
        path=[send(common,link)[-1][-1] for link in (u,v,u)]
        assert path[0]==path[2] and path[1]==res[m]['old']['result']
        exchange.append([k,m,path])
    return dict(preparation=preps,test=tests,runs=res,exchange=exchange)


def inventory():
    # Every distinct old state and every independent continuation of two
    # or three steps. Swap both alphabets. No test information in assembly.
    _,reps=histories()
    cour=[(a[1:],b[1:]) for n in (2,3) for a,b in free(n)]
    summary=Counter()
    book=[]
    found={}
    groups={}
    for pi,(past,initial) in enumerate(reps):
        for ci,future in enumerate(cour):
            clone=copy(initial)
            reports=[clone.step(frame) for frame in tape(*future)]
            for names in ('ab','ba'):
                for ci_code,code in enumerate((NORMAL,REVERSE)):
                    younger=Recent(names)
                    link=Coupling()
                    rival=GivenRole(names[1])
                    frames=[]
                    for raw in reports:
                        current=younger.take(marks(raw,code))
                        frames.append(current)
                        link.take(current)
                        rival.take(current)
                    # Examiner uses the external coding convention only now.
                    k=(names[1],code['again'])
                    assert k in link.remain
                    assert link.release() in (None,k) and rival.release() in (None,k)
                    cases='both' if link.release() else ('rival_only' if rival.release() else 'neither')
                    summary[cases]+=1
                    small=tuple(''.join(x+y for x,y in z) for z in frames)
                    book.append([pi,ci,names,ci_code,small,
                                 [''.join(x) for x in link.state()],cases])
                    if names!='ab' or link.release() is None:continue
                    x=tuple(''.join(a for a,b in z) for z in frames)
                    y=tuple(''.join(b for a,b in z) for z in frames)
                    ux=tuple(''.join(sorted(z)) for z in x)
                    uy=tuple(''.join(sorted(z)) for z in y)
                    # Same single incoming wire throughout, even matching
                    # counts on the other wire separately on each occasion.
                    for tag,key in [('same_local',(x,uy)),('same_inherited',(y,ux)),
                                    ('counts_each_frame',(ux,uy))]:
                        if tag in found:continue
                        code_group=groups.setdefault((tag,key),{})
                        if 1-ci_code in code_group:
                            found[tag]=[code_group[1-ci_code],len(book)-1]
                        else:
                            code_group[ci_code]=len(book)-1
    examples={}
    for key,(i,j) in found.items():
        examples[key]=[]
        for num in (i,j):
            pi,ci,names,ci_code,*_=book[num]
            pp=prepare(reps[pi][0],cour[ci],(NORMAL,REVERSE)[ci_code],names)
            examples[key].append(dict(line=num+1,run=pp))
    return dict(continuations=cour,groups=summary,examples=examples),book


def counts_rival(sweep, trials):
    """Granted the signal dictionary and a claim of full coverage.
    It knows how many lights persist. No per-light storage.
    """
    counts=Counter()
    first=None
    for pi,ci,out,_ in trials:
        past=sweep['representatives'][pi]
        paths=sweep['continuations'][ci]
        have=[set(r) for r in past]
        cov=[set(r) for r in paths]
        new=[sum(j in q and j not in p for p,q in zip(have,cov)) for j in range(6)]
        want=[sum(j in p for p in have) for j in range(6)]
        rival=[2-v for v in new]
        complete=cov[0]==cov[1]==set(range(6))
        assert all(x>=y for x,y in zip(rival,want))
        if complete:
            assert rival==want
            counts["full"]+=1
        elif rival!=want:
            counts['incomplete_wrong']+=1
            if not first:first=[pi,ci,new,want,rival]
        else:counts['incomplete_agrees']+=1
    # Show exactly the same sequence of pulses at one place. The field
    # at OTHER places differs. The identity-free shortcut ignores it.
    q1=exhibit('++',(1,1,1,1))
    q2=exhibit('+-',(1,-1,0,1))
    def site(case):
        return [dict(z['original']).get(1) for z in case['log']]
    assert site(q1)==site(q2)
    assert q1['printed'][1]!=q2['printed'][1]
    return dict(groups=counts,first=first,coincidence=[q1,q2],at_one=site(q1))

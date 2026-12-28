"""Study 2. Do earlier visits and readings become jointly reusable?"""
from itertools import product, combinations
from collections import defaultdict, Counter
from bench import field, Circle, LEVELS, pair, TWO,run
from uses import Record, contacts, by_signal

IDENTITY=(1,2,3)
EDIT=(1,1,3)
KINDS=('start','new','again')


def signs(track):
    return tuple('start' if i==0 else ('again' if j in track[:i] else 'new')
                 for i,j in enumerate(track))


def routes(n):
    for steps in product((0,1,-1),repeat=n-1):
        track=[0]
        for d in steps:
            track.append((track[-1]+d)%6)
        yield tuple(track)


def switch(scales,entries):
    return by_signal(entries,dict(zip(KINDS,scales,strict=True)))


def case(track,values,wire=None,log=False):
    """The wire argument is a list of alternative pulse pairs delivered
    after the sensor has emitted its unmodified report. Neither original
    receives it. The recorder sees only emitted positions, values and signs.
    """
    a=Circle()
    b=Circle()
    monitor=Record('group')
    loose=Record('loose')
    steps=[]
    pulses=[]
    for t,view in enumerate(field(values,track,(2,)*len(track))):
        ordinary=a.step(view)
        frame=contacts(ordinary)
        if wire is not None:
            frame=tuple((j,x,sign) for (j,x,_),sign in zip(frame,wire[t],strict=True))
        pulses.append(tuple(v for _,_,v in frame))
        moves=monitor.take(frame)
        loose.take(frame)
        assert ordinary==b.step(view) and a.state()==b.state()
        assert not a.stopped
        if log:
            p=track[t]
            steps.append(dict(view=view,report=ordinary,delivered=frame,
                              update=moves[p],stored=monitor.slots[p].raw()))
    p=track[-1]
    entries=monitor.deliver(p)
    saved=a.state()
    v=pair(p,(p+3)%6)
    current=a.step(v)
    assert current==b.step(v) and a.state()==b.state()
    # The grouped operation has no route, chronology or examiner labels.
    switched=[switch(k,entries) for k in (
        (IDENTITY,IDENTITY,IDENTITY),(EDIT,EDIT,EDIT),
        (IDENTITY,EDIT,IDENTITY),(IDENTITY,IDENTITY,EDIT))]
    return dict(grouped=entries,loose=loose.deliver(p),scales=switched,
                frozen=saved,now=current,pulses=pulses,log=steps)


def stronger():
    # Require equal opening and final position, visited places, timing of
    # moves, and last visit report. Preserve ordinary reports of change.
    # Exchange (1,3) with (2,2) across two pairs of changed visit statuses.
    for n in range(6,12):
        groups=defaultdict(dict)
        for path in routes(n):
            s=signs(path)
            moved=tuple(a!=b for a,b in zip(path,path[1:]))
            key=(path[-1],tuple(sorted(set(path))),s[-1],moved)
            rows=groups[key]
            if s in rows:continue
            for t,other in rows.items():
                minus=[i for i,(u,v) in enumerate(zip(s,t)) if u=='new' and v=='again']
                plus=[i for i,(u,v) in enumerate(zip(s,t)) if u=='again' and v=='new']
                if len(minus)>=2 and len(plus)>=2:
                    seq=[2]*n
                    seq[minus[0]]=1
                    seq[minus[1]]=3
                    return path,other,tuple(seq)
            rows[s]=path
    raise ValueError("No exchange with the stated controls through length 11")


def example():
    u=(0,1,2,3,3,3)
    x=(2,1,3,2,2,2)
    y=(2,2,2,2,1,3)
    a,b=case(u,x,log=True),case(u,y,log=True)
    assert a['loose']==b['loose'] and a['frozen']==b['frozen'] and a['now']==b['now']
    assert a['scales'][:2]==b['scales'][:2] and a['scales'][2:]!=b['scales'][2:]
    first,second,values=stronger()
    # For the swap exchange pulses for the same continuing light. The
    # examiner orders the donor by motion, never by an answer or result.
    t1,t2=case(first,values,log=True),case(second,values,log=True)
    assert t1['loose']==t2['loose']
    assert t1['frozen']==t2['frozen'] and t1['now']==t2['now']
    assert t1['log'][-1]['report']==t2['log'][-1]['report']
    assert t1['scales'][:2]==t2['scales'][:2] and t1['scales'][2:]!=t2['scales'][2:]
    # With opposite lights the two visit signals agree. Single-stream
    # interventions below change only the wire from the focal site.
    assert all(z[0]==z[1] for z in t2["pulses"])
    changes=[]
    for base,donor in ((first,second),(second,first)):
        plain=case(base,values)
        alt=case(donor,values)
        route=[0 if p<3 else 1 for p in base]
        idx=[i for i in range(len(base)) if plain['pulses'][i]!=alt['pulses'][i]]
        for which in [idx]+[[i] for i in idx]:
            for use_target in (True,False):
                wire=[list(row) for row in plain['pulses']]
                for i in which:
                    col=route[i] if use_target else 1-route[i]
                    wire[i][col]=alt['pulses'][i][col]
                change=case(base,values,wire)
                restore=case(base,values,plain['pulses'])
                assert change['frozen']==plain['frozen'] and change['now']==plain['now']
                assert restore==plain
                if not use_target: assert change['grouped']==plain['grouped']
                if use_target and which==idx:assert change['grouped']==alt['grouped']
                changes.append(dict(path=base,other=donor,steps=[i+1 for i in which],
                                    target=use_target,ordinary=plain['scales'],
                                    modified=change['scales'],restored=restore['scales']))
    return dict(fixed=[dict(path=u,levels=x,out=a),dict(path=u,levels=y,out=b)],
                strong=[dict(path=first,levels=values,out=t1),
                        dict(path=second,levels=values,out=t2)],edits=changes)


def survey():
    tests=0
    counts=Counter()
    text=[]
    # All controls in this file concern one emitter. Both are passed
    # together through both recorders, as they were received.
    for path in routes(6):
        status=signs(path)
        moved=tuple(i>0 and j!=path[i-1] for i,j in enumerate(path))
        clock=(False,True,True,True,False,False)
        for seq in product(LEVELS,repeat=6):
            actual=case(path,seq)
            want=sum(seq)
            full=sum(1 if x==2 else x for x in seq)
            new=sum(x==2 and s=='new' for x,s in zip(seq,status))
            ret=sum(x==2 and s=='again' for x,s in zip(seq,status))
            assert actual['scales']==[want,full,want-new,want-ret]
            assert actual['grouped']==tuple((x,s,k) for (x,s),k in
                sorted(Counter(zip(seq,status)).items()))
            mm=sum(x==2 and m for x,m in zip(seq,moved))
            cc=sum(x==2 and m for x,m in zip(seq,clock))
            counts['movement_disagrees']+=mm!=new
            counts['clock_disagrees']+=cc!=new
            text.append([''.join(map(str,path)),''.join(map(str,seq)),
                         want-new,want-ret,want-mm,want-cc])
            tests+=1
    return dict(total=tests,counts=counts),text

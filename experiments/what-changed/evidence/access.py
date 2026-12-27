"""What is available to two registrations introduced after a history forms?"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from copy import deepcopy
from itertools import product
from collections import Counter
import gzip,json
from apparatus import ROOT,plan,record,digest,encode
from circle import Circle
from later import Keep,Recording,revisit,inspect
from moving import START,NEAR,FIXED,ROUND,LEVELS,stimulus,view

STILL=(START,)*7
TURN=ROUND+(START,)*3
BACK=(START,(1,4))+(START,)*5
INITIALS=((1,2,3,3,2,1),(1,3,3,3,1,1))


def ordinary(views):
    w=Circle()
    h=Keep()
    a=Recording()
    log=[]
    for pair in views:
        got=w.step(pair)
        h.step(pair)
        assert a.step(pair)==got
        assert h.effects==w.effects
        log.append(got)
    return w,h,a,log


def scan():
    counts=Counter()
    with gzip.open(ROOT/'records/motion.jsonl.gz','rt') as history:
        for line in history:
            x=json.loads(line)
            tape=tuple(tuple(map(tuple,frame)) for frame in x['views'])
            w,h,a,obs=ordinary(tape)
            assert json.loads(encode(obs[-1][1]))==x['observations']
            counts['frames']+=len(obs)
            counts['histories']+=1
            counts['physical_paths']+=len(x['possible'])
    return counts


def exchanges():
    book={}
    for k,path in [('round',ROUND),('near',NEAR),('still',FIXED)]:
        for rev in (False,True):
            l=(tuple(reversed(LEVELS[0])),)+LEVELS[1:]
            one=stimulus(path,l if rev else LEVELS)
            two=stimulus(path,LEVELS if rev else l)
            w,h,r,_=ordinary(one[:-1])
            b,_,s,_=ordinary(two[:-1])
            results=[]
            for live,tape in product((False,True),repeat=2):
                a=deepcopy(w)
                c=deepcopy(r)
                if live:a.effects=b.effects
                if tape:c.archive=s.archive[:1]+c.archive[1:]
                assert c.archive==(s.archive if tape else r.archive)
                saved=deepcopy(a)
                savec=deepcopy(c)
                saved.effects=w.effects
                savec.archive=r.archive.copy()
                restored=saved.step(one[-1])
                assert restored==savec.step(one[-1])
                x=a.step(one[-1])
                y=c.step(one[-1])
                assert x==deepcopy(b if live else w).step(one[-1])
                assert y==deepcopy(s if tape else r).step(one[-1])
                if k!='near':assert (x==y)==(live==tape)
                results.append(dict(effects=live,views=tape,online=x,on_arrival=y,restored=restored))
            book[k+('_other' if rev else '')]=dict(earlier=w.state(),alternative=b.state(),cases=results)
    return book


def reduce(rows,n):
    return tuple(sorted(set(tuple(r[:n] for r in branch) for branch in rows)))


def late(views):
    w,k,a,early=ordinary(views[:-1])
    keep=Keep(True)
    for v in views[:-1]:
        keep.step(v)
    prior=w.state()
    attached=inspect(w.effects,views[-1])
    assert prior==w.state()
    silent=inspect(k.effects,views[-1])
    assert attached==silent
    augmented=inspect(keep.effects,views[-1],True)
    assert reduce(augmented,5)==attached
    assert augmented==revisit(a.archive,views[-1],True)[1]
    later=w.step(views[-1])
    assert later[1]==reduce(attached,4)
    return dict(views=views,previous=early,prior=prior,more=keep.effects,
                ordinary=later,opposite=attached,additional=augmented,after=w.state())


def question():
    out={k:late(stimulus(p,((2,2),)*7)) for k,p in [('stay',STILL),('turn',TURN),('back',BACK)]}
    a=out['turn']
    for key,row in out.items():
        assert row['views'][-4:]==a['views'][-4:]
        assert row['ordinary']==a['ordinary']
        assert {r[-1] for branch in row['opposite'] for r in branch}=={key=='turn'}
    # Keep every aggregate total and position and replace just the place
    # history by the one from the ordinary still run.
    x=out['stay']['prior'][1][0]
    y=out['turn']['prior'][1][0]
    assert all(p[:3]==q[:3] and p[3]!=q[3] for p,q in zip(x,y))
    modified=(tuple(p[:3]+q[3:] for p,q in zip(x,y)),)
    assert inspect(modified,a['views'][-1])==out['turn']['opposite']
    assert inspect((x,),a['views'][-1])==out['stay']['opposite']
    return out


def ordinary_field(traj,series):
    # Actual emitter paths stay here with the examiner.
    readings=[]
    for (j,k),level in zip(traj,series,strict=True):
        field=[0]*6
        field[j]=level
        field[k]=2
        readings.append(view(field))
    return tuple(readings)


def missing():
    # Occupant of site 0 at the start moves clockwise on each of the first
    # three steps, then stays at 3. The other stays opposite throughout.
    route=ROUND[:-1]+(START[::-1],)*4
    logs=[late(ordinary_field(route,seq+(2,))) for seq in INITIALS]
    a,b=logs
    assert a['prior']==b['prior'] and a['more']!=b['more']
    assert a['after']==b['after'] and a['opposite']==b['opposite']
    assert [z[1] for z in a['previous']]==[z[1] for z in b['previous']]
    assert a['previous']!=b['previous']
    assert a['ordinary']==b['ordinary']
    for seq,row in zip(INITIALS,logs):
        assert row['additional'][0][1][0]==3
        assert row['additional'][0][1][-1]==(2 in seq)
    assert a['additional']!=b['additional']
    return dict(route=route,earlier=INITIALS,first=a,second=b)


def possibilities():
    rows=[]
    # Here each prefix fixes exactly one previous route per emitter.
    for name,places in [('stay',STILL),('turn',TURN),('back',BACK)]:
        actual=places if name!='turn' else TURN[:3]+(START[::-1],)*4
        prefix=stimulus(places,((2,2),)*7)[:-1]
        for move in product((-1,0,1),repeat=2):
            last=tuple((p+d)%6 for p,d in zip(actual[-2],move))
            for amps in product((1,2,3),repeat=2):
                tape=prefix+stimulus((last,),(amps,))
                row=late(tape)
                required=[]
                for c,j in enumerate(last):
                    visited=[pos[c] for pos in actual[:-1]]
                    x=amps[sorted(last).index(j)]
                    required.append((j,6,('below','equal','above')[x-1],
                                     'again' if j in visited else 'new',(j+3)%6 in visited,x==2))
                assert row['additional']==(tuple(sorted(required)),)
                rows.append(dict(prefix=name,move=move,last=last,levels=amps,
                                 extra=row['additional']))
    return rows


def unresolved():
    logs={}
    for key,levels in [('equal',((2,2),)*4),('different',LEVELS),
                       ('both_above',((1,2),(1,1),(2,2),(3,3)))]:
        row=late(stimulus(NEAR,levels))
        assert len(row['prior'][1])==2
        if key!='different':
            assert len({r[2] for branch in row['ordinary'][1] for r in branch})==1
        logs[key]=row
    return logs


def main():
    counts=scan()
    print(counts)
    out=dict(plan=plan('09'),replay=counts,changed=exchanges(),opposite=question(),
             missing=missing(),unresolved=unresolved())
    rows=possibilities()
    print('unresolved',out['unresolved']['both_above']['ordinary'])
    print('missing',out['missing']['first']['prior'],out['missing']['first']['additional'],
          out['missing']['second']['additional'])
    record('late_views',rows,True)
    out['late_views_unpacked']=digest(b''.join(encode(v)+b'\n' for v in rows))
    record('access',out)


if __name__=='__main__':
    main()

"""What can count as an increase at a new place? Examiner of both reports."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product
from copy import deepcopy
from collections import Counter
from apparatus import (microphones,SHAPES,plan,record,sparse,encode,digest,ZERO)
from listener import Side,Separate
from interval import Ring,Local,SPAN
from use import deliver

TIMES={'H':(9,15,20,24,31,33),'J':(7,17,20,24,31,33)}
SPOTS=(0,1,0,1,1,0)
POWER=(3,2,1,2,2,2)
FIRST=36   # examinations start before the current click arrives


def world(times,amounts=POWER,sites=SPOTS):
    return tuple((t,(v,0) if j==0 else (0,v)) for t,v,j in zip(times,amounts,sites,strict=True) if v)


def inspect(seq,shape,end=54):
    tape=microphones(seq,shape,end=end)
    reports={}
    for label,receiver in [('interval',Ring),('local',Local),('place',Side)]:
        w=receiver(shape=='signed')
        reports[label]=deliver(w,tape)
    assert reports['interval']==reports['local']
    return dict(physical=seq,input=sparse(tape),**reports)


def change_times(x,y):
    return (x,y,20,24,31,33)


def copies(shape,which):
    times=TIMES[which]
    sound=microphones(world(times),shape)
    w=Ring(shape=='signed')
    earlier=deliver(w,sound[:FIRST])
    assert w.sensor.state()==Separate(shape=='signed').state()
    a,b=w.due[0],w.due[2]
    assert len(a)==len(b)==1
    (va,da),(vb,db)=a[0],b[0]
    obs={}
    for label,(f,g) in dict(unchanged=(a,b),exchange=(b,a),erase_31=((),b),
                             erase_33=(a,()),erase_both=((),()),
                             directions_only=(((va,db),),((vb,da),)),
                             strengths_only=(((vb,da),),((va,db),))).items():
        v=deepcopy(w)
        v.due[0],v.due[2]=f,g
        assert v.past==w.past and v.sensor.state()==w.sensor.state()
        restored=deepcopy(v)
        restored.due[0],restored.due[2]=a,b
        assert restored.state()==w.state()
        judged=deliver(v,sound[FIRST:],FIRST)
        revoked=deliver(restored,sound[FIRST:],FIRST)
        assert revoked==(obs.get('unchanged',{}).get('reports',judged))
        obs[label]=dict(returns=[f,g],reports=judged,restored=revoked)
    assert [r[3] for r in obs['exchange']['reports']]==[r[3] for r in obs['unchanged']['reports'][::-1]]
    assert all(not r[3] for r in obs['erase_both']['reports'])
    assert [r[3][0][0] for r in obs['unchanged']['reports']]==[r[3][0][0] for r in obs['directions_only']['reports']]
    assert all(not r[3][0][1] for r in obs['directions_only']['reports'])
    silent=deepcopy(w)
    assert deliver(silent,[ZERO]*(len(sound)-FIRST),FIRST)==[]
    return dict(earlier=earlier,state=w.state(),edits=obs,
                empty_continuation=[],end_if_silent=silent.state())


def determine(times,values,sites):
    rows=[]
    for i,(t,x,j) in enumerate(zip(times,values,sites)):
        z=[]
        for a,b in product(range(i),repeat=2):
            if not (times[a]<times[b]<t and times[b]-times[a]==t-times[b]<=SPAN):
                continue
            d=x-values[b]
            h=values[b]-values[a]
            z.append(('rise' if d>0 else 'fall' if d<0 else 'level',d*h<0))
        rows.append((t+5,j,x,tuple(sorted(z))))
    return rows


def factorial(shape):
    rows=[]
    counts=Counter()
    for key,times in TIMES.items():
        for amounts in product((1,2,3),repeat=6):
            scenes=world(times,amounts)
            raw=microphones(scenes,shape)
            a=deliver(Ring(shape=='signed'),raw)
            b=deliver(Local(shape=='signed'),raw)
            assert a==b==determine(times,amounts,SPOTS)
            assert all(len(z[3])==1 for z in a[-2:])
            p=deliver(Side(shape=='signed'),raw)
            counts['histories']+=1
            counts['different_from_place_at_31']+=int(p[-2][-1]!=a[-2][3][0][0])
            counts['different_from_place_at_33']+=int(p[-1][-1]!=a[-1][3][0][0])
            rows.append([key,amounts,[f[-1] for f in p[-2:]],[f[-1] for f in a[-2:]]])
    return rows,counts


def independent_sites(times,shape):
    base=inspect(world(times),shape)
    signs=[r[-1] for r in base['interval']]
    count=0
    for offset,sites in product((0,1,4),product((0,1),repeat=6)):
        trial=world(tuple(t+offset for t in times),POWER,sites)
        r=inspect(trial,shape,end=55)
        assert [f[-1] for f in r['interval']]==signs
        assert [f[0] for f in r['interval']]==[t+5+offset for t in times]
        count+=1
    return count


def variants(times,shape):
    base=inspect(world(times),shape)
    diffs=[]
    for i in range(6):
        for x in (1,2,3):
            if x==POWER[i]:
                continue
            a=list(POWER)
            a[i]=x
            alternative=inspect(world(times,a),shape)
            changed=[j for j in (-2,-1) if base['interval'][j][-1]!=alternative['interval'][j][-1]]
            diffs.append(dict(ordinal=i+1,new=x,affects=[times[k] for k in changed],
                              now=[f[-1] for f in alternative['interval'][-2:]]))
    return diffs


def study(shape):
    treated={}
    for k,times in TIMES.items():
        r=inspect(world(times),shape)
        print(k,shape,r['interval'][-2:],r['place'][-2:])
        assert all(not s[3] for s in r['interval'][:4])
        treated[k]=dict(base=r,copies=copies(shape,k),varied=variants(times,shape),
                        site_and_clock=independent_sites(times,shape))
    assert treated['H']['base']['place'][-2:]==treated['J']['base']['place'][-2:]
    t={k:microphones(world(times),shape) for k,times in TIMES.items()}
    assert t['H'][27:]==t['J'][27:]
    outputs={k:treated[k]['copies']['edits'] for k in TIMES}
    assert outputs['H']['exchange']['reports']==outputs['J']['unchanged']['reports']
    assert outputs['J']['exchange']['reports']==outputs['H']['unchanged']['reports']
    singles=[]
    for x,y in product((7,8,9,10),(14,15,16,17)):
        times=change_times(x,y)
        r=inspect(world(times),shape)
        assert r['interval']==determine(times,POWER,SPOTS)
        singles.append(dict(first_two=(x,y),events=r['interval']))
    converge=[]
    for extra in ((1,1),(1,3),(3,1),(3,3),(1,0),(0,1)):
        r=inspect(world(TIMES['H'])+((42,extra),),shape)
        end=[f for f in r['interval'] if f[0]==47]
        assert all(len(f[3])==2 for f in end)
        assert all(len(set(z[0] for z in f[3]))==1 for f in end)
        if extra==(1,1):
            assert all(len(set(f[3]))==2 for f in end)
        converge.append(dict(extra=extra,report=end))
    print('meeting',converge[0])
    table,summary=factorial(shape)
    print(summary)
    return dict(principal=treated,earlier_times=singles,meeting=converge,
                counts=summary),table


def main():
    book={'plan':plan('04')}
    books=[]
    for sh in SHAPES:
        book[sh],table=study(sh)
        books.append(table)
    assert books[0]==books[1]
    record('interval_levels',books[0],True)
    book['levels_unpacked']=digest(b''.join(encode(z)+b'\n' for z in books[0]))
    record('beat',book)


if __name__=='__main__':
    main()

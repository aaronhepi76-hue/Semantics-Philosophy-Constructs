"""An unknown initial count at J and an actual local omission at S."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import product
from collections import Counter
from bench import actors, active, d, emit, exclude, label, names, q
from schedule import J, Builder, all_changes, bits, future, perform, prefix, short
from compare import at, z, replay, fixed, histories
from scalar import compile_part

MARKS = ('I','II','III','IV')


def correct(b,a,y=0):
    for _ in range(a):
        b.lower('A')
    for _ in range(y):
        b.lower('S')


def make(m,R):
    b = Builder(m+2)
    V = exclude(b.sites,'AS')
    base = compile_part(b.sites,{r:2*m*r for r in range(R+1)})
    base.append(b)
    correct(b,base.repeats,base.H)
    for k in range(m):
        b.force('S')
        b.put(J,'A',f'open{k}')
    for part,cue,host in zip(MARKS,(V,'S','S',V),('','',V,V)):
        b.force(cue)
        b.put(host,'A',part+'a')
        if part in ('I','III'):
            b.put('','S',part)
            b.put('C',J,part+'j')
        else:
            b.put(J,'S',part)
    b.count(V)
    b.count(V+'A')
    b.times('S'+J,2)
    b.times(J+'C',2*m-4)
    b.put(key='encoded')
    values = {2*m*r+t:int(t>0) for r in range(R+1) for t in (1-m,0,1,m)}
    answer = compile_part(b.sites,{i:i for i in values},values)
    answer.append(b)
    correct(b,answer.repeats)
    for k in range(m):
        b.force('AS')
        b.times('AC',m-1)
        b.force(V)
        b.put(J,'A',f'close{k}')
    b.count('A'+J,m)
    b.put('S'+J,key='collected')
    goals,extra = {},{}
    for r,u,v in product(range(R+1),range(2),range(2)):
        i = 2*m*r + m*(1-u)+v
        assert i not in goals
        goals[i],extra[i] = r,-u
    end = compile_part(b.sites,goals,extra=extra)
    end.append(b)
    H = base.H+answer.H+end.H
    for r,u,v in product(range(R+1),range(2),range(2)):
        i = 2*m*r + m*(1-u)+v
        assert base.pairs[r][0]+answer.H+u+end.pairs[i][0]==H
        assert base.pairs[r][1]+m*answer.H+v+end.pairs[i][1]==m*H-m
    return fixed(b,H,m*H-m),values



def inspect(start,plan,values,second=False):
    m = len(actors(start))-2
    r,x,P = z(start),int(z(start,'A')>0),int(d(start,'S','A')>0)
    key = {(0,1):'I',(0,0):'IV',(1,1):'II',(1,0):'III'}[x,P]
    intact = perform(start,plan)
    cases,states = [],{}
    for changes in all_changes(intact,MARKS):
        run = perform(start,plan,changes) if changes else intact
        flag = key in changes
        assert active(run.reads['read'].after,J)==(x if flag else 1-x)
        assert run.reads['read'].seen=='S'
        assert z(run.reads['open0'].before)==2*m*r
        assert d(run.reads['open0'].before,'A','S')==d(start,'A','S')
        assert d(run.reads['open0'].before,'S','A')==d(start,'S','A')
        u = bits(run,('II','IV')).count('1')
        v = bits(run,('Ij','IIIj'),J).count('1')
        assert (u,v)==((1-P,1-P) if flag else (x,1-x))
        t = m*x+v-m*u
        encoded = z(run.reads['encoded'].after)
        assert encoded==2*m*r+t and values[encoded]==int(t>0)
        assert z(run.reads['collected'].after)==2*m*r+m*(1-u)+v
        assert z(run.end_core)==r
        assert run.reads['encoded'].after.pulses==0
        assert states.setdefault(flag,run.reads['encoded'].after)==run.reads['encoded'].after
        future(start,run.final,plan.gain)
        if second and (not changes or tuple(changes)==(key,)):
            assert replay(start,plan,(key,'A') if changes else None)==run.final
        cases.append(dict(omit=list(changes),S=bits(run,MARKS),u=u,v=v,
                          encoded=encoded,input=str(d(run.reads['read'].before,J)),
                          pulse=active(run.reads['read'].after,J)))
    assert len(cases)==4
    return dict(x=x,P=P,r=r,location=key,trials=cases)



def selection(m,R):
    pool = {}
    frequency = Counter()
    if m==2 and R==1:
        for k in (1,2,3):
            for steps,s in short(m,k):
                if z(s)>R:
                    continue
                key = (int(z(s,'A')>0),int(d(s,'S','A')>0),z(s))
                frequency[key] += 1
                pool.setdefault(key,(steps,s))
    for x,P,r in product(range(2),range(2),range(R+1)):
        key = (x,P,r)
        if key not in pool:
            steps = [(J,J)]*(2*P)+[('A'*x,'')]+[(J,'')]*r
            s = prefix(m,steps)
            assert int(d(s,'S','A')>0)==P
            pool[key] = (steps,s)
    assert len(pool)==4*(R+1)
    return pool,frequency


def study(m,R):
    plan,values = make(m,R)
    pool,frequency = selection(m,R)
    rows, tests = [], 0
    for key,(steps,s) in sorted(pool.items()):
        second = m==2 and R==1 or key==(1,0,R)
        row = inspect(s,plan,values,second)
        tests += 2*second
        rows.append(dict(initial=steps,short_count=frequency.get(key),**row))
    labels = {t['encoded'] for r in rows for t in r['trials']}
    assert labels == set(values)
    extra = []
    for x in (0,1):
        old = histories(names(m+2),{'A':x,J:R+1})[0]
        run = perform(old,plan)
        extra.append(dict(x=x,r=R+1,wanted=1-x,observed=active(run.reads['read'].after,J),
                   change={t:str(q(run.final,J,t)-q(old,J,t)-plan.gain) for t in 'SAC'}))
    return dict(m=m,R=R,contacts=len(plan.contacts),gain=plan.gain,read=at(plan),
                sites=names(m+2),letters={k:at(plan,k) for k in MARKS},
                bits=''.join(str(values[k]) for k in sorted(values)),
                separate=tests,labels=sorted(labels),conditions=rows,outside=extra)


if __name__=='__main__':
    emit([study(2,1),study(3,1),study(2,2)])

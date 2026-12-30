"""Step the same field through the supplied m+2 protocol. No counts enter the rule."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bench import (F,State,actors,active,blank,d,delta,emit,exclude,force,give,
                   groups,intercept,label,q,total)


def destinations(s):
    return actors(s)[1:-1]


def ready(m,positive=True):
    s=blank(m+2)
    sites=destinations(s)
    assert len(sites)==m and m>=2
    z=force(s,'S'+sites,*([sites]*m),'' if positive else 'SC')
    assert d(z,'S','C')==(1 if positive else 1-m)
    assert all(d(z,i,'S')==m-F(1,m) for i in sites)
    return z


def counts(s):
    sites=destinations(s)
    m=len(sites)
    return tuple(d(s,i,'S')-m+F(1,m) for i in sites)


def start(s,admitted,interception=False):
    sites=destinations(s)
    assert set(admitted)<=set(sites)
    source=give(s,'C')
    pulse=give(source,'','S')
    if interception:
        receipt=intercept(pulse,'C',sites,'S',exclude(sites,admitted))
    else:
        receipt=give(pulse,'C',admitted)
    actual=exclude(label(receipt),'C')
    assert actual==(exclude(sites,exclude(sites,admitted)) if active(pulse,'S') else '')
    for i in sites:
        assert total(receipt,i)-total(pulse,i)==(i in actual)
        assert q(receipt,i,'S')==q(pulse,i,'S')
    after=force(receipt,*['S'+i for i in sites])
    return after,actual


def first_call(s,i,partner='C',stop=False):
    previous=give(s,'S')
    z=intercept(previous,partner,i,'S',i if stop else '')
    return z,active(z,i)


def exercise(s,i,erase=False):
    """Finish one activity without an intervening opportunity."""
    m=len(destinations(s))
    out=s
    history=[]
    for partner in 'C'*(m-1)+'S':
        before=out
        out,bit=first_call(before,i,partner)
        assert q(out,i,partner)-q(before,i,partner)==bit
        history.append(bit)
    if erase:
        # Only after forming the last pulses, restore the pre-write table.
        out=State(out.pulses,before.loads)
    return out,tuple(history)


def close(s):
    sites=destinations(s)
    return force(s,*([sites]*len(sites)),'SC')


def cycle(s,admitted,calls,interception=False,erase=None):
    a,arrived=start(s,admitted,interception)
    reports=[]
    for position,i in enumerate(calls):
        a,pulses=exercise(a,i,position==erase)
        assert len(set(pulses))==1
        reports.append(pulses[0])
    return close(a),arrived,tuple(reports)


def check(s,admitted,calls):
    sites=destinations(s)
    m=len(sites)
    before=counts(s)
    source=d(s,'S','C')
    t,actual,answers=cycle(s,admitted,calls)
    # Derive predictions after ordinary application.
    assert actual==('' if source<=0 else exclude(sites,exclude(sites,admitted)))
    r=dict(zip(sites,before))
    for i in actual:
        r[i]+=1
    for i,bit in zip(calls,answers,strict=True):
        assert bit==(r[i]>0)
        r[i]-=bit
    assert counts(t)==tuple(r.values())
    assert d(t,'S','C')==source+sum(answers)
    for i in sites:
        used=sum(b for a,b in zip(calls,answers) if a==i)
        assert total(t,i)-total(s,i)==m+1+(i in actual)+m*used
        assert q(t,i,'S')-q(s,i,'S')==1+used
    return t,answers


def family(m):
    baseline=ready(m)
    sites=destinations(baseline)
    allowed=groups(sites)
    positive=baseline
    absent=ready(m,False)
    paths={}
    runs=0
    for g in allowed:
        for mode,s in enumerate((baseline,positive,absent)):
            serial=[]
            closed=[]
            for order in (sites,sites[::-1]):
                a,x=check(s,g,order)
                b,reached,y=cycle(s,g,order,True)
                assert a==b and x==y
                assert not any(counts(a))
                assert tuple(i in reached for i in order)==x
                serial.append(''.join(map(str,x)))
                closed.append(a)
                runs+=1
            assert closed[0]==closed[1]
            if mode==0:
                paths[g or '-']=serial[0]
            elif mode==1:
                nxt=closed[0]
            else:
                neg=closed[0]
        positive=nxt
        absent=neg
    assert len(set(paths.values()))==2**m
    initial,_=start(baseline,sites)
    for i in sites:
        normal,p=first_call(initial,i)
        blocked,q0=first_call(initial,i,stop=True)
        assert p==1 and q0==0 and blocked.loads==initial.loads
        assert delta(initial,normal)=={i+'C':1}
    s=baseline
    words=(sites[0]*4,sites[::-1],sites[-1]*3,'')
    for k in range(61):
        s,_=check(s,allowed[(k*k+3*k+1)%len(allowed)],words[k%4])
    return dict(destinations=sites,uses=paths,paired_checks=runs,
                final_z=[d(z,'S','C') for z in (positive,absent)],
                unequal_61_cycles=counts(s))


def single(m):
    initial=ready(m)
    sites=destinations(initial)
    x,y=sites[:2]
    records=[]
    ends=[]
    for first,second in ((x,y),(y,x)):
        s,p=check(initial,first,sites)
        before=give(s,x)
        after=give(before,'C','S')
        assert not any(counts(s))
        records.append([d(before,'S'),active(after,'S'),q(after,'S','C')-q(s,'S','C')])
        t,h=check(s,second,sites)
        ends.append(t)
    assert records==[[-m-F(1,m),0,0],[1-F(1,m),1,1]]
    assert ends[0]==ends[1]
    return dict(cue_on_first_site=records,exchange_equal=True)


if __name__=='__main__':
    emit(dict(
        columns='uses are in destination order. z after successive positive and absent histories',
        family={m:family(m) for m in range(2,7)},
        outside_columns=['input numerator at S','S pulse','SC increase'],
        other_use={m:single(m) for m in range(2,8)}))

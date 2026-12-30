"""Who uses a signal, and when is a changed connection still detectable?"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from fractions import Fraction as F
from itertools import product
from bench import active, actors, d, delta, emit, label
from consequence import panel, read_first
from routes import integrated, marks, one_lost
from schedule import (J, all_changes, bits, count, future, perform, prefix,
                      raised, short, swap)


def patterned(m,x,p,balance):
    steps = panel(m,x,p)+[(J,'')]*balance
    site = prefix(m,steps)
    assert count(site,J)==balance and (d(site,'S','A')>0)==p
    return site


def read_pattern(x,p):
    return ''.join(map(str,((1-x)*p,x*p,(1-x)*(1-p),x*(1-p))))


def copy_test(origin,plan):
    run=perform(origin,plan)
    alt=perform(origin,plan,swap(run,marks))
    x,p=int(count(origin)>0),int(d(origin,'S','A')>0)
    for trial,t in ((run,x),(alt,1-x)):
        s=bits(trial,marks)
        assert s==read_pattern(t,p)
        assert s==bits(trial,[k+'j' for k in marks],J)
        assert raised(origin,trial.final,plan.gain)
        part=marks[s.index('1')]+'j'
        blocked=swap(run,marks) if t!=x else {}
        blocked[part]=('drop','S')
        quiet=perform(origin,plan,blocked)
        assert bits(quiet,[k+'j' for k in marks],J)=='0000'
        assert quiet.final==trial.final
    assert run.final==alt.final
    return bits(run,marks)


def compact(origin,plan,style):
    m=len(actors(origin))-2
    names=marks if style=='compact' else ('II','IV')
    std=perform(origin,plan)
    alt=perform(origin,plan,swap(std,names))
    possibilities={tuple(z):perform(origin,plan,z) for z in all_changes(std,names)}
    x,p=int(count(origin)>0),int(d(origin,'S','A')>0)
    balance=count(origin,J)
    for run,t in [(std,x),(alt,1-x)]:
        a=read_pattern(t,p)
        assert bits(run,names)==(a if style=='compact' else a[1::2])
        before=run.reads['first'].before
        assert label(before)=='S' and d(before,J)==balance+1-F(1,m)-m*t
        assert read_first(run)==int(balance>=m*t)
        assert raised(origin,run.final,plan.gain)==(balance<m or t==0)
    affected=[]
    changed=0
    for keys,test in possibilities.items():
        assert len(keys)<=2
        record=bits(test,names)
        if len(keys)==1 and record!=bits(std,names):
            changed+=1
            if read_first(test)!=read_first(std):
                affected.append(keys[0])
        if balance<m:
            assert test.final==std.final
            physical=[active(std.reads[pos].before,'A') and pos not in keys for pos in ('II','IV')]
            assert read_first(test)==1-(p*physical[0]+(1-p)*(1-physical[1]))
    assert changed==(1 if style=='compact' else int(x==p))
    assert bool(affected)==(x==p and balance<m)
    if balance<m:
        assert std.final==alt.final
        sensitive='II' if p else 'IV'
        intervention=perform(origin,plan,{sensitive:('force',1-x)})
        edit='skip_pair' if x else 'add_pair'
        pair_only=perform(origin,plan,{sensitive:(edit,'S'+J)})
        assert pair_only.reads[sensitive].after.pulses==std.reads[sensitive].after.pulses
        assert pair_only.reads['first'].before==intervention.reads['first'].before
        assert read_first(pair_only)==read_first(intervention)==x
        assert std.final==intervention.final==pair_only.final
    return dict(x=x,P=p,r=balance,record=bits(std,names),response=read_first(std),
                replacement=[bits(alt,names),read_first(alt)],
                omissions=[['+'.join(k),bits(v,names),read_first(v)] for k,v in possibilities.items()],
                decisive=affected,matched_strengths=std.final==alt.final)


def bounded(origin,q):
    m=len(actors(origin))-2
    plan=integrated(m,'range',q)
    run=perform(origin,plan)
    first=[str(i)+'.'+k for i in range(q) for k in marks]
    last=[str(i)+'.'+k for i in range(q,2*q) for k in marks]
    alt=perform(origin,plan,swap(run,first+last))
    incomplete=perform(origin,plan,swap(run,first))
    x=int(count(origin)>0)
    r=count(origin,J)
    for history,t in ((run,x),(alt,1-x),(incomplete,1-x)):
        a=history.reads['first'].before
        assert d(a,J)==r+1-F(1,m)-m*q*t
        assert read_first(history)==int(r>=m*q*t)
    assert run.final==alt.final and raised(origin,run.final,plan.gain)
    assert run.final!=incomplete.final and len(delta(run.final,incomplete.final))==1
    assert (read_first(run)!=read_first(alt))==(r<m*q)
    return dict(m=m,q=q,x=x,r_J=r,P=int(d(origin,'S','A')>0),
                J=[read_first(v) for v in (run,alt,incomplete)],
                residual_first_half_only={k:str(v) for k,v in delta(run.final,incomplete.final).items()})


def lost(origin,plan):
    codes=('sign','positive.3','negative.3')
    evaluation=perform(origin,plan)
    x=int(count(origin)>0)
    p=int(d(origin,'S','A')>0)
    target=('positive.' if p else 'negative.')+('3' if x else '2')
    affected=perform(origin,plan,{target:('drop','A')})
    assert evaluation.reads[target].before==affected.reads[target].before
    for run,t in [(evaluation,x),(affected,1-x)]:
        assert bits(run,codes)==f'{p}{t*p}{(1-t)*(1-p)}'
    assert evaluation.final==affected.final
    assert raised(origin,affected.final,plan.gain)
    intermediate='negative.2a' if target=='negative.2' else target
    pairs=delta(evaluation.reads[intermediate].after,affected.reads[intermediate].after)
    assert bool(pairs)==(x==0)
    return dict(m=len(actors(origin))-2, x=x,P=p,y=str(d(origin,'S','A')),
                omission=target, temporary_gain_changed=bool(pairs),
                response=[bits(h,codes) for h in (evaluation,affected)])


def main():
    plans={m:{s:integrated(m,s) for s in ('copy','compact','short')}
           for m in (2,3,4)}
    reductions=[]
    for k in (1,2,3):
        seen=Counter(s for w,s in short(2,k))
        counts=Counter()
        for origin,times in seen.items():
            sent=copy_test(origin,plans[2]['copy'])
            first,last=[compact(origin,plans[2][style],style) for style in ('compact','short')]
            assert first['record']==sent
            assert first['record'][1::2]==last['record']
            assert first['response']==last['response'] and first['decisive']==last['decisive']
            lost(origin,one_lost(2))
            counts['actual A omission affects J' if first['decisive'] else
                   ('beyond range' if first['r']>=2 else 'replacement only')]+=times
        reductions.append(dict(k=k,histories=sum(seen.values()),states=len(seen),results=dict(counts)))
    shorter=[]
    extended=[]
    separate=[]
    for m in (2,3,4):
        for x,p in product((0,1),repeat=2):
            for balance in range(m+1):
                origin=patterned(m,x,p,balance)
                assert copy_test(origin,plans[m]['copy'])==read_pattern(x,p)
                full,small=[compact(origin,plans[m][style],style) for style in ('compact','short')]
                if balance in (0,m-1,m):
                    shorter.append(dict(m=m,full=full,small=small))
            for q in (1,2,3):
                for r in sorted({0,m,m*q-1,m*q}):
                    origin=patterned(m,x,p,r)
                    extended.append(bounded(origin,q))
            for more in (0,1,5):
                # Introduce both nearest y values, as well as remote signs.
                steps=[(J,J)]*(1+p+more*p)+[('A','A')]*(more*(1-p))
                steps+=[('A','')]*(x*(more+1))
                origin=prefix(m,steps)
                result=lost(origin,one_lost(m))
                assert (result['x'],result['P'])==(x,p)
                separate.append(result)
            for plan in [*plans[m].values(),one_lost(m),integrated(m,'range',2)]:
                origin=patterned(m,x,p,0)
                future(origin,perform(origin,plan).final,plan.gain)
    return dict(two_recipients=reductions,compact=shorter,
                range=extended,three_positions=separate)


if __name__=='__main__':
    emit(main())

"""A fixed sequence with J itself playing an earlier role."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

from bench import actors, active, d, delta, emit, entries, exclude, label, q
from consequence import panel, read_first, summary, visible
from routes import marks
from schedule import (Builder, J, all_changes, bits, count, future, perform,
                      prefix, raised, short)


@lru_cache(None)
def build(m):
    assert m>=2
    b=Builder(m+2)
    v=exclude(b.sites,'AS')
    for i in range(m):
        b.force('S')
        b.put(J,'A',f'opening{i}')
    for name,high,partners in zip(marks,[v,'S','S',v],['','',v,v],strict=True):
        b.force(high)
        b.put(partners,'A',name+'a')
        if name in ('I','III'):
            b.put('','S',name)
            b.put('C',J,name+'j')
        else:
            b.put(J,'S',name)
    b.count(v)
    b.count(v+'A')
    b.times('S'+J,2)
    b.times(J+'C',2*m-4)
    b.force('S')
    b.put('S',J,'first')
    b.force(J+'C','S')
    b.put('C',J,'restoreK')
    b.force('S')
    b.put('S',J,'restoreS')
    for i in range(m):
        b.force('AS')
        b.times('AC',m-1)
        b.force(v)
        b.put(J,'A',f'return{i}')
    b.force('S'+J,'S')
    b.put('S',J,'last')
    b.count('A'+J,m)
    b.count('S'+J,2)
    b.count('C'+J)
    plan=b.finish()
    if m==2:
        assert (len(plan.contacts),plan.split,plan.gain)==(66,38,8)
        # Use the exact order stipulated in the four-site argument.
        tail=['A'+J+'C']+['AS']*6+['S'+J]*3+['SC']*8+['A'+J]*5+['AC']*5
        existing=plan.contacts[plan.split:]
        assert Counter(tuple(sorted(c.high)) for c in existing)==Counter(tuple(sorted(g)) for g in tail)
        from schedule import ListOfContacts,Contact
        plan=ListOfContacts(plan.contacts[:38]+tuple(Contact(k) for k in tail),8,38)
    return plan


def JC_copy(h):
    return bits(h, ('Ij','IIIj'),J)


def check(start,plan,full=True):
    m=len(actors(start))-2
    assert count(start,J)==0
    intact=perform(start,plan)
    alternatives={tuple(ch):perform(start,plan,ch)
          for ch in all_changes(intact,marks) if ch}
    c=int(count(start)>0)
    sign=int(d(start,'S','A')>0)
    key={(0,1):'I',(0,0):'IV',(1,1):'II',(1,0):'III'}[c,sign]
    change=alternatives[(key,)]
    blocked=next(r for k,r in alternatives.items() if len(k)==2)
    assert len(alternatives)==3
    assert read_first(intact)==1-c
    assert read_first(change)==read_first(blocked)==c
    assert bits(blocked,marks)=='00'+str(1-sign)*2
    assert [k for k,v in alternatives.items() if len(k)==1 and
            read_first(v)!=read_first(intact)]==[(key,)]
    before=intact.reads['first'].before
    other=change.reads['first'].before
    assert before.pulses==other.pulses and label(before)=='S'
    assert d(before,J)==1-c-F(1,m)
    assert d(other,J)=={'I':0,'II':m,'III':1,'IV':1-m}[key]-F(1,m)
    assert other==blocked.reads['first'].before
    assert len(delta(before,other))==1
    link='C' if key in ('I','III') else 'S'
    assert q(other,J,link)-q(before,J,link)==(1 if not sign else -1)
    for r in [intact,*alternatives.values()]:
        assert JC_copy(r)==bits(r,('I','III'))
        assert r.reads['restoreS'].after.loads==intact.reads['restoreS'].after.loads
        assert r.reads['return0'].before==intact.reads['return0'].before
        assert r.end_core==intact.end_core and r.final==intact.final
        assert bits(r,[f'opening{i}' for i in range(m)],'A')==str(c)*m
        assert bits(r,[f'return{i}' for i in range(m)],'A')==str(1-c)*m
    assert raised(start,intact.final,plan.gain)
    if m==2:
        gains=tuple(t-u for t,u in zip(entries(intact.end_core),entries(start)))
        assert gains==(2,5,0,F(5,2),F(5,2),F(15,2))
    if full:
        future(start,intact.final,plan.gain)
        site=key+'j' if link=='C' else key
        op='skip_pair' if sign else 'add_pair'
        edited=perform(start,plan,{site:(op,J+link)})
        assert edited.reads[site].after.pulses==intact.reads[site].after.pulses
        assert edited.reads['first'].before==other
        assert edited.final==intact.final
        if link=='C':
            changes={key+'j':('drop','S')}
            if not sign:
                changes[key]=('drop','A')
            blocked_J=perform(start,plan,changes)
            assert blocked_J.reads['first'].before==(other if sign else before)
        if key=='II':
            assert JC_copy(intact)==JC_copy(change)=='00'
    return dict(m=m,x=c,P=sign,position=key,original=summary(intact),
                altered=summary(change),fixed=summary(blocked),
                copy=[JC_copy(run) for run in (intact,change)],
                first_pair=visible(next(iter(delta(before,other)))),
                logged_repair=[visible(label(r.reads['restoreS'].after)) for r in (intact,change)],
                contacts=len(plan.contacts),M=plan.gain)


def controls(m):
    template=build(m)
    s=prefix(m,[('A','')])
    # Preserve the AJ pulses. Omit only one accumulation.
    states=[]
    for setting in ({},{'opening0':('skip_pair','A'+J)}):
        left=perform(s,template,setting)
        right=perform(s,template,{**setting,'III':('drop','A')})
        states.append([summary(left),summary(right)])
        assert JC_copy(left)=='00' and JC_copy(right)=='01'
    assert [case['J'][0] for row in states for case in row]==list('0100')
    assert [F(case['input']) for row in states for case in row]==[i-F(1,m) for i in (0,1,-1,0)]
    outside=prefix(m,[('A'+J,'')])
    wrong=perform(outside,template)
    assert read_first(wrong)==1 and count(outside,J)==1
    return dict(m=m,direct_ordinary_then_one_lost=states,extra_use=summary(wrong))


def main():
    examples=[]
    for m in (2,3,4,5):
        plan=build(m)
        for x,p in product((0,1),repeat=2):
            a=prefix(m,panel(m,x,p))
            res=check(a,plan)
            assert (x,p)==(res['x'],res['P'])
            examples.append(res)
            # The earlier direct route must not require r_A=1.
            if x:
                check(prefix(m,panel(m,x,p)+[('A','')]*5),plan)
    result=[]
    for k in range(1,4):
        seen=Counter()
        total=0
        for steps,state in short(2,k):
            total+=1
            if count(state,J)==0:
                seen[state]+=1
        by_cut=Counter()
        for state,freq in seen.items():
            row=check(state,build(2))
            by_cut[row['position']]+=freq
        result.append(dict(cycles=k,histories=total,eligible=sum(seen.values()),
                           distinct_states=len(seen),cuts=dict(by_cut)))
    return dict(panel=examples,short=result,controls=list(map(controls,range(2,6))),
                contact_legend='Every other site low. B labelled J.',
                contacts=[[visible(c.high),visible(c.middle),c.key] for c in build(2).contacts])


if __name__=='__main__':
    emit(main())

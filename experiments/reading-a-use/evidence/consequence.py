"""Does removing a received signal reverse J and spare every subsequent use?"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from fractions import Fraction as F
from itertools import product

from bench import active, actors, d, delta, emit, give, label, q
from field import State
from routes import actual, later, marks
from schedule import (J, K, ListOfContacts, all_changes, bits, count, cycle, future,
                      perform, prefix, raised, restore, short)


def panel(m,x,p):
    return [(J*p, J), (J*p, J), ('A'*x, '')]


def visible(sites):
    return sites.translate(str.maketrans({J:'J', K:'K'}))


def summary(run):
    prior = run.reads['first'].before
    return dict(S=bits(run, marks), J=bits(run, later, J),
                cue=visible(label(prior)), input=str(d(prior,J)))


def detail(run):
    rows=[]
    for key in ('I','Ik','II','III','IIIk','IV',*later):
        before,after,received = run.reads[key]
        receiver = J if key in later else (K if key.endswith('k') else 'S')
        rows.append(dict(position=key, previous=visible(label(before)),
                         received=visible(received), pulses=visible(label(after)),
                         signed_input=str(d(before,receiver,received)),
                         direct_change={visible(k):str(v) for k,v in delta(before,after).items()}))
    return rows


def read_first(run):
    return active(run.reads['first'].after,J)


def check(origin,plan,controls=True,verbose=False):
    m=len(actors(origin))-2
    assert count(origin,J)==0
    # All A-only omissions are tried from the same state and the same contact list.
    standard=perform(origin,plan)
    runs={tuple(ch):perform(origin,plan,ch)
          for ch in all_changes(standard,marks) if ch}
    x=int(count(origin)>0)
    y=d(origin,'S','A')
    p=int(y>0)
    target={(0,1):'I',(1,1):'II',(1,0):'III',(0,0):'IV'}[x,p]
    test=runs[(target,)]
    direct=standard.reads[target]
    assert active(direct.before,'A')
    assert direct.before==test.reads[target].before
    assert active(direct.after,'S')!=active(test.reads[target].after,'S')
    assert read_first(standard)==1-x and read_first(test)==x
    a=standard.reads['first'].before
    b=test.reads['first'].before
    assert label(a)==label(b)=='S'
    assert d(a,J)==1-x-F(1,m)
    assert d(b,J)=={'I':0,'II':m,'III':1,'IV':1-m}[target]-F(1,m)
    affected=K if target in ('I','III') else 'S'
    connection=J+affected
    assert len(delta(a,b))==1
    assert q(b,J,affected)-q(a,J,affected)==(1 if p==0 else -1)
    # At the last repair the strengths meet. A pulse can still differ.
    repair=standard.reads['restoreS'].after
    other=test.reads['restoreS'].after
    assert repair.loads==other.loads
    assert (repair.pulses!=other.pulses)==(x!=p)
    assert standard.reads['late0.Ia'].before==test.reads['late0.Ia'].before
    assert standard.final==test.final
    assert raised(origin,standard.final,plan.gain)
    assert standard.end_core==test.end_core
    assert len(runs)==3
    effects={'+'.join(omits):read_first(run) for omits,run in runs.items()}
    if controls:
        future(origin,standard.final,plan.gain)
        # Change only the chosen write, keeping live pulses at that contact.
        key=target+'k' if affected==K else target
        ordinary_write=standard.reads[key]
        changed_write=test.reads[key]
        assert bool(delta(ordinary_write.before,ordinary_write.after))==bool(p)
        assert bool(delta(changed_write.before,changed_write.after))!=bool(p)
        changes={key:('skip_pair' if p else 'add_pair',connection)}
        fake=perform(origin,plan,changes)
        assert fake.reads[key].after.pulses==ordinary_write.after.pulses
        assert fake.reads['first'].before==b and fake.final==test.final
        # Keep the altered pulse set but restore the ordinary write.
        rejoined=changed_write.after
        offset=next(i+1 for i,c in enumerate(plan.contacts) if c.key==key)
        suffix=ListOfContacts(plan.contacts[offset:],plan.gain,plan.split-offset)
        restored=perform(State(rejoined.pulses,ordinary_write.after.loads),suffix)
        assert restored.reads['first'].before==a
        if affected==K:
            changes={target+'k':('drop','S')}
            if p==0:
                changes[target]=('drop','A')
            blocked=perform(origin,plan,changes)
            assert blocked.reads['first'].before==(b if p else a)
    result=dict(m=m,x=x,P=p,y=str(y),cut=target,pair='KJ' if affected==K else 'SJ',
                gain=plan.gain,contacts=len(plan.contacts),core=plan.split,
                original=summary(standard),altered=summary(test),
                last_repair_pulses=[visible(label(s)) for s in (repair,other)],
                other_omissions=effects)
    if verbose:
        result['shown_as']='S, A, J, K, additional recipients, C'
        result['before_J_pair_values']={visible(edge):[str(q(u,*edge)) for u in (a,b)]
                                        for edge in delta(a,b)}
        result['intact_contacts']=detail(standard)
        result['altered_contacts']=detail(test)
    return result


def negative():
    plan=actual(3)
    a=prefix(3,[('A','')])
    std=perform(a,plan)
    early=perform(a,plan,{'early0.IVk':('drop','S')})
    assert d(std.reads['first'].before,J)==F(-1,3)
    assert d(early.reads['first'].before,J)==F(-4,3)
    assert read_first(early)==read_first(std)==0
    missed=perform(a,plan,{'restoreS':('force',0)})

    def next_reply(s,recipient):
        # Unlike a complete insertion, a partial repair can violate the
        # premise of the cycle shortcut. Keep every outside contact fixed.
        v=restore(s)
        cue=give(v,'C')
        sender=give(cue,'','S')
        v=give(sender,'C')
        for peer in actors(v)[1:-1]:
            v=give(v,'S'+peer)
        replies=[]
        for host in 'C'*(len(actors(v))-3)+'S':
            v=give(give(v,'S'),host,recipient)
            replies.append(active(v,recipient))
        assert len(set(replies))==1
        return dict(sender_input=str(d(cue,'S')),sender=active(sender,'S'),reply=replies)
    dropped=[next_reply(s,J) for s in (a,std.final,missed.final)]
    assert [w['reply'][0] for w in dropped]==[0,0,1]
    assert [w['sender'] for w in dropped]==[1,1,0]
    zero=prefix(3,[('','')])
    omitted=perform(zero,plan)
    diff=d(omitted.end_core,K,'S')-d(zero,K,'S')
    assert diff==36
    plain=[next_reply(s,K) for s in (zero,omitted.final,omitted.end_core)]
    assert [w['reply'][0] for w in plain]==[0,0,1]
    assert [w['sender'] for w in plain]==[1,1,0]
    extra=prefix(3,[('A'+J,'')])
    failed=perform(extra,plan)
    assert count(extra,J)==count(extra,'A')==1 and read_first(failed)==1
    return dict(early_inputs=[str(d(r.reads['first'].before,J)) for r in (std,early)],
                early_J=[read_first(r) for r in (std,early)],
                no_last_repair_next_J=dropped, no_completion_change_K=str(diff),
                no_completion_next_K=plain,
                order='no insertion, full, incomplete',
                extra_prior_use=summary(failed))


def main():
    records=[]
    for m in (3,4,5):
        plan=actual(m)
        for x,p in product((0,1),repeat=2):
            origin=prefix(m,panel(m,x,p))
            row=check(origin,plan,verbose=m==3)
            assert [row['x'],row['P']]==[x,p]
            records.append(row)
    # Histories with counts above one, including at the relay site.
    large=[]
    for m in (3,4,5):
        for x,p in product((0,1),repeat=2):
            trial=prefix(m,panel(m,x,p)+[('A'*x+K,'')]*4)
            assert count(trial,K)==4 and count(trial)==5*x
            large.append(check(trial,actual(m)))
    # Exhaust up to two cycles. Merge only after obtaining each physical prefix.
    n=3
    totals=[]
    for k in (1,2):
        eligible=Counter()
        seen=0
        for words,origin in short(n,k):
            seen+=1
            if count(origin,J)==0:
                eligible[origin]+=1
        by_cut=Counter()
        for origin,ncopies in eligible.items():
            result=check(origin,actual(n),controls=True)
            by_cut[result['cut']]+=ncopies
        totals.append(dict(cycles=k,histories=seen,eligible=sum(eligible.values()),
                           distinct_states=len(eligible),cuts=dict(by_cut)))
    return dict(panel=records, large_counts=large, short=totals, controls=negative(),
                note='Uppercase J and K here name the physical B and D of the stored field.')


if __name__=='__main__':
    emit(main())

"""A joint intermediate response at contact 2m+3 with a separate completion."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from fractions import Fraction as F
from bench import (actors, active, d, delta, emit, exclude, give, label, mask,
                   names, q, total)
from field import State
from schedule import (J, Builder, perform, prefix,
                      restore, short, ListOfContacts)
from compare import at, checked, histories, replay, z


def make(m, omit_cue=False):
    b = Builder(m+2)
    assert not omit_cue or m==2

    def subtract(stage):
        for k in range(m-2):
            b.force('S')
            b.put('C',J,stage+str(k))
        if not (omit_cue and stage=='second'):
            b.force('S')
        b.put('S',J,stage)

    b.force('S')
    b.put(J,'A','write')
    subtract('first')
    b.force(J+'C', exclude(b.sites,'S'+J))
    b.put('',J,'read')
    b.force('SA')
    b.times('AC',m-1)
    b.force(exclude(b.sites,'SA'))
    b.put(J,'A','complete')
    b.force('S'+J)
    b.times(J+'C',m-2)
    subtract('second')
    b.count('A'+J)
    b.count('S'+J)
    b.count('C'+J,m-2)
    plan = b.finish()
    assert at(plan)==2*m+3 and plan.gain==2*m-2
    assert plan.split==6*m+2-int(omit_cue)
    assert len(plan.contacts)==m**3+m*m+5*m-4-int(omit_cue)
    return plan


def verify(s,plan,second=False):
    r,a = z(s),z(s,'A')
    x = int(a>0)
    m = len(actors(s))-2
    assert r in (0,1)
    run = checked(s,plan,x^r,second=second)
    core = run.end_core
    assert z(core)==r-1
    assert z(core,'A')==a+1
    p = int(x+r>0)
    for key,site,bit in [('write','A',x),('complete','A',1-x),
                         ('first',J,p),('second',J,1-p)]:
        assert active(run.reads[key].after,site)==bit
    for k in range(m-2):
        assert active(run.reads['first'+str(k)].after,J)==p
        assert active(run.reads['second'+str(k)].after,J)==1-p
    w = run.reads['write']
    assert z(w.after)==r+x and z(w.after,'A')==a+x
    read = run.reads['read']
    assert z(read.before)==r+x+1-2*p
    assert d(read.before,J)==F(1,m)-z(read.before)
    assert read.after.loads==read.before.loads
    # The next position is fixed. Invert the isolated reply on a second copy.
    alternate = State(read.after.pulses ^ mask(m+2,J),read.after.loads)
    hi,mid,_ = plan.contacts[at(plan)]
    assert not mid and give(alternate,hi) == give(read.after,hi)
    assert q(core,J,'A')-q(s,J,'A')==1
    assert q(core,'S',J)-q(s,'S',J)==2
    assert q(core,J,'C')-q(s,J,'C')==2*m-3+F(1,m-1)
    assert q(core,'A','C')-q(s,'A','C')==m-1+F(1,m-1)
    return run


def offer(s):
    """One cycle without fresh receipts. The first intermediate J opportunity."""
    a = restore(s)
    a = give(give(give(a,'C'),'','S'),'C')
    for host in actors(s)[1:-1]:
        a = give(a,'S'+host)
    return active(give(give(a,'S'),'C',J),J)


def exchange(s,plan):
    # The examiner replaces the increase but retains the actual group of pulses.
    first = perform(s,ListOfContacts(plan.contacts[:2],0,2)).reads['write']
    pair = give(first.before,J+'C')
    fresh = State(first.after.pulses,pair.loads)
    return perform(fresh,ListOfContacts(plan.contacts[2:],0,plan.split-2))


def interventions(m):
    plan = make(m)
    sites = names(m+2)
    origin = prefix(m,[(sites[1:-1],J)])
    assert z(origin,'A')==1 and z(origin)==0
    correct = verify(origin,plan,True)
    # The only recipient of interest is forced low at 3. All sites are forced.
    w = correct.reads['write'].after
    high,mid,_ = plan.contacts[2]
    assert high=='S' and not mid and active(w,'A')
    cut = State(w.pulses & ~mask(m+2,'A'),w.loads)
    assert give(w,high)==give(cut,high)
    lost = perform(origin,plan,{'write':('skip_pair','A'+J)})
    assert lost.reads['write'].after.pulses==w.pulses
    assert not active(lost.reads['read'].after,J)
    assert z(lost.final,'A')==0 and z(lost.final)==1
    assert offer(origin)==offer(correct.final)==0 and offer(lost.final)==1
    shifted = exchange(origin,plan)
    assert active(shifted.reads['read'].after,J)
    cue = perform(origin,plan,{'read':('drop','A')})
    assert replay(origin,plan,('read','A'))==cue.final
    assert cue.final==correct.final
    v = correct.reads['read'].before
    after = d(v,J,cue.reads['read'].seen)
    if m==3:
        assert (total(v,J),q(v,J,'S'),q(v,J,'A'))==(13,F(10,3),F(19,6))
        assert d(v,J)==F(1,3) and after==0 and not active(cue.reads['read'].after,J)
    return dict(m=m,same_pulses_on_loss=True,first_delivery='forced unchanged at 3',
                inputs=[str(d(a.reads['read'].before,J,a.reads['read'].seen))
                        for a in (correct,lost,shifted,cue)],
                replies=[active(a.reads['read'].after,J) for a in (correct,lost,shifted,cue)],
                read=at(plan),Q_JS=str(q(v,J,'S')),Q_JA=str(q(v,J,'A')),total=str(total(v,J)),
                differences_if_lost={k:str(u) for k,u in delta(correct.final,lost.final).items()},
                later_J=[offer(a) for a in (origin,correct.final,lost.final)])



def coverage():
    p = make(2,True)
    counts = Counter()
    omitted = 0
    two = make(2)
    for k in (1,2,3):
        for steps,s in short(2,k):
            if z(s)>1:
                omitted += 1
                continue
            compact = verify(s,p)
            standard = verify(s,two)
            assert compact.final == standard.final
            counts[str(int(z(s,'A')>0))+str(z(s))] += 1
    assert sum(counts.values())+omitted==4368
    return dict(by_xr=counts,eligible=sum(counts.values()),over_one=omitted)


def supplement(m):
    plan = make(m)
    rows = []
    for a in (0,1,2,5):
        for r in (0,1):
            for idx,s in enumerate(histories(names(m+2),{'A':a,J:r})):
                run = verify(s,plan,True)
                if not idx:
                    rows.append([a,r,z(run.reads['write'].after),str(d(run.reads['read'].before,J)),
                                 active(run.reads['read'].after,J)])
    extra = []
    for x in (0,1):
        state = histories(names(m+2),{'A':x,J:2})[0]
        run = perform(state,plan)
        assert z(run.final)==0
        assert offer(state)==1 and offer(run.final)==0
        extra.append(dict(x=x,r=2,read=active(run.reads['read'].after,J),
                          after=z(run.final),later_J=[offer(state),offer(run.final)]))
    return dict(m=m,contacts=len(plan.contacts),gain=plan.gain,read=at(plan),
                checked=2*len(rows),examples=rows,outside=extra)


def show():
    plan = make(2,True)
    rows = []
    translate = lambda x:x.replace(J,'J')
    for a in (0,1):
        for r in (0,1):
            start = prefix(2,[('A'*a+J*r,'')])
            stop = verify(start,plan,True)
            records = []
            s = start
            for i,(high,mid,_) in enumerate(plan.contacts,1):
                t = give(s,high,mid)
                records.append(dict(step=i,high=translate(high),mid=translate(mid),
                   seen=translate(label(s).replace(mid,'')) if mid else '',
                   numerator=str(d(s,mid)) if mid else '',active=translate(label(t)),
                   changes={translate(k):str(v) for k,v in delta(s,t).items()},
                   a=z(t,'A'),j=z(t),pairs=[str(q(t,*k)) for k in ('SA','SB','SC','AB','AC','BC')]))
                s=t
            assert s==stop.final
            rows.append(dict(a=a,r=r,steps=records))
    return rows


if __name__=='__main__':
    emit(dict(coverage=coverage(),stories=show(),
              control_order=['intact','remove AJ','replace AJ with JC','miss fresh A at read'],
              larger=[supplement(m) for m in (2,3,4,6)],
              controls=[interventions(m) for m in (2,3,4,6)]))

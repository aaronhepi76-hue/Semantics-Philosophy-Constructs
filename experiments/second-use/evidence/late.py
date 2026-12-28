"""Study 3. A process starts after the old journey and receives later pulses."""
from itertools import product
from collections import Counter
from copy import copy
from bench import OLD,Circle,tape,run,marks,NORMAL,REVERSE,opposite
from uses import Late,Plates

FORWARD=(1,)*6
BACK=(-1,)*6
WAIT=(1,0,0,1,1,1,1,1)
TURN=(1,-1,1,1,1,-1,1,1,1,1)
ROUNDS=(1,)*12
PREFIX=('++','+-','-+','--')


def walk(directions):
    route=[]
    here=0
    for d in directions:
        here=(here+d)%6
        route.append(here)
    return tuple(route),opposite(route)


def earlier(name):
    return OLD['A'+name[0]],OLD['B'+name[1]]


def effect(past, after, letters=NORMAL):
    # Examiner only. Neither the path nor the past enters the new worker.
    both_after=set(after[0]) & set(after[1])
    old_a,old_b=map(set,past)
    return ''.join(('.' if j not in both_after else
                    letters['again'] if j in old_a and j in old_b else
                    letters['new'] if j not in old_a and j not in old_b else '.')
                   for j in range(6))


def exhibit(name,directions=FORWARD,*,delay=0,source=NORMAL,ungated=False,
            edits=None,cut=False,disabled=False):
    early=earlier(name)
    data=tape(*early)
    later=walk(directions)
    displays=tape(*later)
    _,base=run(data+displays)
    lower,prepared=run(data)
    old=lower.state()
    late=Late(admit_repeats=ungated)
    leaf=Plates()
    log=[]
    for start,frame in enumerate(displays,1):
        report=lower.step(frame)
        outgoing=marks(report,source)
        delivered=tuple((j,(edits or {}).get((start,j),v)) for j,v in outgoing)
        if start>delay and not disabled:
            taken,repeated=late.take(delivered)
            if not cut:leaf.feed(repeated)
        else:
            taken,repeated=(),()
        assert (report,lower.state())==base[5+start]
        log.append(dict(step=start,views=frame,report=report,original=outgoing,
                        delivered=delivered if start>delay and not disabled else (),
                        admitted=taken,repeated=repeated,printed=leaf.print_row(),
                        original_state=lower.state(),added_state=late.state()))
    return dict(old=old,last=prepared[-1][0],places=early,continuation=later,
                log=log,printed=leaf.print_row())


def named():
    cases={}
    for name in PREFIX:
        results={}
        for scenario,steps,kw in (
            ('normal',FORWARD,{}),('back',BACK,{}),('wait',WAIT,{}),('turn',TURN,{}),
            ('two_rounds',ROUNDS,{}),('late',ROUNDS,dict(delay=1)),
            ('one_mark',FORWARD,dict(source={'again':'x','new':'x'})),
            ('reverse',FORWARD,dict(source=REVERSE)),
            ('no_gate',WAIT,dict(ungated=True)),('no_recorder',FORWARD,dict(disabled=True)),
            ('no_delivery',FORWARD,dict(cut=True))):
            item=exhibit(name,steps,**kw)
            if scenario in ('normal','back','wait','turn','two_rounds','reverse'):
                assert item['printed']==effect(earlier(name),walk(steps),kw.get('source',NORMAL))
            results[scenario]=item
        cases[name]=results
    assert len({cases[n]['normal']['last'] for n in PREFIX})==1
    assert len({cases[n]['one_mark']['printed'] for n in PREFIX})==1
    assert len({cases[n]['no_delivery']['printed'] for n in PREFIX})==1
    assert len({cases[n]['no_recorder']['printed'] for n in PREFIX})==1
    transfers=[]
    for name in PREFIX:
        main=cases[name]['normal']
        for person,tick in enumerate((1,4)):
            donor=''.join(('+' if c=='-' else '-') if i==person else c
                          for i,c in enumerate(name))
            alt=cases[donor]['normal']
            diffs=[(i,j) for i,(s,t) in enumerate(zip(main['log'],alt['log']),1)
                    for (j,m),(k,n) in zip(s['original'],t['original']) if m!=n]
            assert diffs==[(tick,1)]
            sign=dict(alt['log'][tick-1]['original'])[1]
            prior=dict(main['log'][tick-1]['original'])[1]
            changed=exhibit(name,edits={(tick,1):sign})
            restore=exhibit(name,edits={(tick,1):prior})
            assert changed['printed']==alt['printed']
            assert restore==main
            assert all(a['original_state']==b['original_state'] for a,b in
                       zip(main['log'],changed['log']))
            assert main['old']!=alt['old']
            assert main['log'][tick-1]['original_state']==alt['log'][tick-1]['original_state']
            assert [a['report'] for a in main['log'][tick:]]==[a['report'] for a in alt['log'][tick:]]
            transfers.append(dict(source=name,donor=donor,step=tick,place=1,
                                  before=main['printed'],after=changed['printed'],
                                  restored=restore['printed'],wire=sign))
    for b in ('-','+'):
        m=cases['+'+b]['late']
        n=cases['-'+b]['late']
        assert m['log'][0]['original_state']==n['log'][0]['original_state']
        assert m['log'][1:]==n['log'][1:]
    return dict(examples=cases,edits=transfers)


def free(n):
    """Two independent moves per step, distance two or three throughout."""
    frontier=[((0,),(3,))]
    for _ in range(n):
        more=[]
        for aa,bb in frontier:
            for u,v in product((-1,0,1),repeat=2):
                i=(aa[-1]+u)%6
                j=(bb[-1]+v)%6
                if (i-j)%6 in (2,3,4):
                    more.append((aa+(i,),bb+(j,)))
        frontier=more
    return frontier


def histories():
    # Every five-step past ending at 0 and 3 under these restrictions,
    # with a stationary final step. Choose one representative per full state.
    lookup={}
    rows=[]
    representatives=[]
    for a,b in free(4):
        past=(a[::-1]+(0,),b[::-1]+(3,))
        rec,log=run(tape(*past))
        key=rec.state()
        if key not in lookup:
            lookup[key]=len(representatives)
            representatives.append((past,rec))
        for k,path in enumerate(past):
            assert key[1][0][k][3]==sum(1<<i for i in set(path))
        rows.append([past,lookup[key]])
    return rows,representatives


def sweep():
    pasts,reps=histories()
    continuations=[(a[1:],b[1:]) for a,b in free(4)]
    independent=len(continuations)
    continuations.extend(walk(d) for d in product((-1,0,1),repeat=6))
    continuations.extend(walk(d) for d in (WAIT,TURN,ROUNDS))
    trials=[]
    counts=Counter()
    first_example=None
    for ci,after in enumerate(continuations):
        future=tape(*after)
        for pi,(past,held) in enumerate(reps):
            lower=copy(held) # All retained fields are immutable.
            other=copy(held)
            active=Late()
            unrestricted=Late(admit_repeats=True)
            paper=Plates()
            loose=Plates()
            # Additional check of the later count-only rival on actual
            # emitted marks. This separate recipient knows the code.
            tally=[0]*6
            for at,d in enumerate(future,1):
                report=lower.step(d)
                pulse=marks(report)
                for j,mark in pulse:
                    tally[j]+=int(mark=='s')
                _,sent=active.take(pulse)
                paper.feed(sent)
                _,extra=unrestricted.take(pulse)
                loose.feed(extra)
                assert report==other.step(d) and lower.state()==other.state()
                # Check the evolving printout, including incomplete sweeps.
                prefix=(after[0][:at],after[1][:at])
                assert paper.print_row()==effect(past,prefix)
                counts['updates']+=1
            wanted=effect(past,after)
            assert paper.print_row()==wanted
            assert tally==[sum(j in q and j not in p for p,q in zip(past,after))
                           for j in range(6)]
            diff=loose.print_row()!=wanted
            if diff and first_example is None:first_example=[pi,ci]
            counts['different_without_gate']+=diff
            counts['complete']+=len(set(after[0]) & set(after[1]))==6
            counts['trials']+=1
            trials.append([pi,ci,paper.print_row(),loose.print_row()])
    out=dict(histories=pasts,representatives=[p[0] for p in reps],
             continuations=continuations,independent=independent,
             counts=counts,first_difference=first_example)
    return out,trials

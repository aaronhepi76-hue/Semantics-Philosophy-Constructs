"""An observation can supply the means of following a particular history.
Change different operations at different times in the same receiver.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from copy import deepcopy
from itertools import product,permutations
from contextlib import contextmanager
from collections import Counter
from apparatus import plan,record,digest,encode
from observation import reporting,MARKS
from moving import stimulus,START
import circle
from later import inspect

TWO=(2,2)
PATTERNS={'back':(1,4),'round':(2,5)}
LAST=stimulus((START,),(TWO,))[0]


def views(mode,first):
    pos=(START,(1,4),PATTERNS[mode],START,START)
    # Check the possible physical assignments by enumerating the two
    # permutations for each time, independently of the receiver.
    courses=[]
    for other in product(*(permutations(p) for p in pos[1:])):
        route=(START,*other)
        if all(abs(a-b) in (0,1,5) for before,after in zip(route,route[1:])
               for a,b in zip(before,after)):
            courses.append(route)
    assert len(courses)==1
    assert courses[0][-1]==(START if mode=='back' else START[::-1])
    return stimulus(pos,(first,)+(TWO,)*4),courses[0]


@contextmanager
def set_positions(result):
    routine=circle.separate
    circle.separate=lambda views:result
    try:
        yield
    finally:
        circle.separate=routine


def trace(ages):
    w=circle.Circle()
    tape=[]
    for v in ages:
        old=w.state()
        c=w.step(v)
        assert c is not None
        tape.append(dict(input=v,before=old,outputs=c,after=w.state()))
    return tape


def normal(which,first):
    raw,course=views(which,first)
    log=trace(raw)
    late=inspect(log[-1]['before'][1],raw[-1])
    assert {pos[-1] for pos in late[0]}=={which=='round'}
    return dict(views=raw,physical=course,log=log,late=late)


def from_state(saved):
    stopped,records=saved
    assert not stopped
    w=circle.Circle()
    w.effects=records
    assert w.state()==saved
    return w


def intervene(original,substitute,mediation,counts):
    actual=original['views']
    old=deepcopy(actual)
    after=substitute['log']
    delivered=circle.separate(substitute['views'][2])
    pre=from_state(original['log'][2]['before'])
    trial=deepcopy(pre)
    with set_positions(delivered):
        observed=trial.step(actual[2])
    assert actual==old and pre.state()==original['log'][2]['before']
    assert observed==after[2]['outputs'] and trial.state()==after[2]['after']
    assert trial.step(actual[3])==after[3]['outputs']
    assert trial.state()==after[3]['after']
    natural=deepcopy(trial)
    free=natural.step(actual[4])
    assert free==after[4]['outputs'] and natural.state()==after[4]['after']
    # For the same earlier observations install either reachable history.
    old_response=observed
    forced=deepcopy(trial)
    forced.effects=mediation['log'][3]['after'][1]
    assert forced.state()==mediation['log'][4]['before']
    earlier=trial.state()
    new=inspect(forced.effects,actual[4])
    assert new==mediation['late']
    bound=forced.step(actual[4])
    assert bound==mediation['log'][4]['outputs']
    assert observed==old_response and actual==old and earlier==trial.state()
    back=deepcopy(trial)
    assert back.step(actual[4])==free
    assert back.state()==natural.state()
    reverted=deepcopy(pre)
    assert [reverted.step(q) for q in actual[2:]]==[q['outputs'] for q in original['log'][2:]]
    counts['held_or_exchanged']+=1
    counts['last_changed_when_history_set']+=free!=bound
    counts['opposite_changed_when_history_set']+=new!=substitute['late']
    return dict(positions=observed[0],fourth=after[3]['outputs'],ordinary_fifth=free,
                held_fifth=bound,opposite=new,restored=free)


def amounts(progression,other):
    w=from_state(progression['log'][4]['before'])
    (a,b),=w.effects
    w.effects=((a[:2]+(b[2],a[3]),b[:2]+(a[2],b[3])),)
    # This exact state arises by exchanging the initial levels only.
    assert w.state()==other['log'][4]['before']
    extra=inspect(w.effects,LAST)
    assert extra==other['late']
    obs=w.step(LAST)
    assert obs==other['log'][4]['outputs']
    return dict(observation=obs,opposite=extra)


def replace_comparisons(ordinary,counts):
    result=[]
    for j in (2,3,4):
        raw=ordinary['views']
        log=ordinary['log']
        before=log[j]['before']
        for pair in product(MARKS,repeat=2):
            def constant(prior,now):
                return prior[0],*pair[int(now[0]==log[j]['outputs'][0][1][0])]
            w=from_state(before)
            inputs=deepcopy(raw)
            with reporting(circle,constant):
                y=w.step(raw[j])
            assert raw==inputs and y[0]==log[j]['outputs'][0]
            assert tuple(point[2:] for point in y[1][0])==pair
            assert w.state()==log[j]['after']
            rest=[w.step(v) for v in raw[j+1:]]
            assert rest==[row['outputs'] for row in log[j+1:]]
            assert w.state()==log[-1]['after']
            counts['report_interventions']+=1
            counts['altered_reports']+=y!=log[j]['outputs']
            result.append((j+1,pair,y!=log[j]['outputs']))
    return result


def main():
    allrows=[]
    counts=Counter()
    cases=[]
    table={(key,first):normal(key,first) for key in PATTERNS for first in product((1,2,3),repeat=2)}
    for first in product((1,2,3),repeat=2):
        examples={k:table[k,first] for k in PATTERNS}
        a,b=examples.values()
        assert a['views'][:2]==b['views'][:2] and a['views'][3:]==b['views'][3:]
        assert a['views'][2]!=b['views'][2]
        assert (a['log'][4]['outputs']==b['log'][4]['outputs'])==(first[0]==first[1])
        assert a['late']!=b['late']
        r=[]
        for actual,seen,kept in product(PATTERNS,repeat=3):
            res=intervene(examples[actual],examples[seen],examples[kept],counts)
            r.append(dict(actual=actual,separated=seen,held=kept,results=res))
        for key,n in examples.items():
            changed=amounts(n,table[key,first[::-1]])
            allrows.append(dict(first=first,case=key,edited=replace_comparisons(n,counts),
                                totals_reversed=changed))
        cases.append(dict(initial=first,examples=examples,changes=r))
    print(counts)
    record('middle_edits',allrows,True)
    record('middle',dict(plan=plan('12'),cases=cases,counts=counts,
                         edits_unpacked=digest(b''.join(encode(v)+b'\n' for v in allrows))))


if __name__=='__main__':
    main()

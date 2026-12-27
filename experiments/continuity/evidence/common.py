"""Examine the two orders within the streams and the order of local completions.
Only one actual signal at a time is ever delivered to paired.change."""
import json,sys
from collections import Counter
from itertools import permutations,product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest
from qualities import L_TO_L,L_TO_H,ORIGIN,CURRENT,REFRESH,status,ALL,route
import paired
plan=digest('Before-a-common-change.txt')
assert plan=='ae442004eb2ba3046f98b9b95299ab842f3475d99d3a278cf0503fd48b16c071'
SIGNALS=tuple((q,i,x) for q in range(2) for i,x in L_TO_L)
MARKS=tuple(product(ORIGIN,repeat=2))
NAMES=('combine','replace')


def initial(raised):
    return tuple((q,i,2+int(raised[q]==i)) for i in ORIGIN for q in (0,1))


def play(state,course,mode,log=None):
    for signal in course:
        state=paired.change(state,signal,replace=mode=='replace')
        if log is not None:
            log.append(dict(delivery=signal,output=status(state[0]),held=state[1],
                            register=state[0][0]))
    return state


def views(order):
    a,b=tuple(tuple((i,x) for q,i,x in order if q==w) for w in range(2))
    # Last occurrence at a given place. We use this fact in examination
    # only. The recipient is unaware of the interleaving pattern.
    done=tuple((i,x) for k,(q,i,x) in enumerate(order) if
               all(y!=i for p,y,z in order[k+1:]))
    return a,b,done


def kind(order,replace):
    # The examiner traces destinations of original contributions alone.
    held=[]
    target={0:None,3:None}
    for i,x in order:
        if not x:
            held=([i] if replace else held+[i])
        else:
            for place in held:
                target[place]=i
            held=[]
    return target[0],target[3]


def label(where):
    if where==(1,2):return 'low to lower'
    if where==(2,1):return 'low to higher'
    if where==(None,None):return 'neither'
    if None in where:return 'one only'
    return 'merged'


def explain_one(order,raised,mode):
    log=[]
    state=play(paired.blank(4),initial(raised)+order+REFRESH,mode,log)
    return dict(earlier=raised,policy=mode,changes=order,
                completed=views(order)[2],trace=log,result=status(state[0]))


def main():
    expected={(co,m):kind(co,m=='replace') for co in ALL for m in NAMES}
    assert all(expected[k,'combine']==route(k) for k in ALL)
    outputs={}
    for co,m in product(ALL,NAMES):
        pair=expected[co,m]
        def where_each(start):
            p=pair[ORIGIN.index(start)]
            return () if p==None else (p,)
        for raised in MARKS:
            here=tuple(where_each(i) for i in raised)
            both=tuple(sorted(set(here[0]) & set(here[1])))
            outputs[co,m,raised]=dict(below=here,both=both)
    starts={r:play(paired.blank(4),initial(r),'combine') for r in MARKS}
    totals={m:Counter() for m in NAMES}
    inter=Counter()
    examples={}
    courses=checked=0
    ready=((None,None),)*4
    for order in permutations(SIGNALS):
        a,b,co=views(order)
        iscase=(a==L_TO_L and b==L_TO_H)
        if iscase:
            desc=label(expected[co,'combine'])
            inter[desc]+=1
            if desc not in examples:
                examples[desc]=[explain_one(order,r,m) for r in ((0,3),(0,0)) for m in NAMES]
        for mode in NAMES:
            desc=label(expected[co,mode])
            totals[mode][desc]+=1
            for r,state in starts.items():
                field,pending=play(state,order,mode)
                assert pending==ready and status(field)==outputs[co,mode,r]
                after=play((field,pending),REFRESH,mode)
                assert after[1]==ready and status(after[0])==status(field)
                if r[0]!=r[1]:
                    assert bool(status(field)['both'])==(desc=='merged')
                checked+=1
        courses+=1
    assert courses==40320 and sum(inter.values())==70
    assert not totals['replace']['merged']
    assert set(inter)>={'low to lower','low to higher'}
    # Two completely different external assignments, withheld from the
    # receiver. Both could produce these levels even if all qualities change.
    fixed=tuple(s for i,x in L_TO_L for s in [(0,i,x),(1,i,x)])
    demo=explain_one(fixed,(0,0),'combine')
    twins=[dict(external=actual,carried=kind(views(fixed)[2],False),response=demo['result'])
           for actual in [(1,2),(2,1)]]
    print(json.dumps(dict(plan=plan,orders=courses,fields_examined=checked,
          endpoints=totals,fixed_streams=inter,examples=examples,
          outside=dict(common_run=demo,twins=twins)),indent=1,sort_keys=True))

if __name__=='__main__':
    main()

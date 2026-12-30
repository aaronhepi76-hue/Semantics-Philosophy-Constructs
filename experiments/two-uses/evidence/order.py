"""Every ordering of a small multiset of R and K. Stop after the first failed read."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from functools import cache
from math import factorial,prod
from collections import Counter
from bench import F, d, emit
from four import prepare, EFFECT, unit

WORDS=('RA','RB','KA','KB')
LIMIT=(2,2,4,4)


def count(left):
    return factorial(sum(left))//prod(factorial(c) for c in left)


def inspect(case):
    # Cache only identical physical states and remaining multiplicities.
    # With fixed multiset, counts of previous procedures are implicit.
    initial=prepare(case)[0]
    answer=EFFECT[case]
    start=[d(initial,i,'S') for i in 'AB']
    examples={}
    @cache
    def trial(s,left):
        if sum(left)==0:
            return Counter(ok=1)
        prior=tuple(x-y for x,y in zip(LIMIT,left,strict=True))
        seen=Counter()
        for j,(name,k) in enumerate(zip(WORDS,left,strict=True)):
            if not k:
                continue
            other=tuple(x-int(ix==j) for ix,x in enumerate(left))
            t,read=unit(s,name)
            if j<2:
                want=int(name[1] in answer)
                val,bit=read
                h=prior[1-j]-F(prior[2+j],2)
                assert val==start[j]+want*prior[j]+h
                assert bit==int(val>0)
                if want!=bit:
                    key=str(sum(prior)+1)
                    examples.setdefault(key,[prior,name,h,val,want,bit])
                    seen[key]+=count(other)
                    continue
            seen.update(trial(t,other))
        assert sum(seen.values())==count(left)
        return seen
    record=trial(initial,LIMIT)
    size=trial.cache_info().currsize
    trial.cache_clear()
    return {'complete':record['ok'],'first_failure_by_step':{k:v for k,v in record.items() if k!='ok'},
            'examples':examples,'states_with_remainder':size}


def compare(cases):
    expected={k:Counter() for k in cases}
    joint=Counter()
    @cache
    def walk(left):
        used=tuple(a-b for a,b in zip(LIMIT,left))
        if not any(left):
            return 1
        count_ok=0
        for j,q in enumerate(left):
            if not q:
                continue
            if j<2:
                h=used[1-j]-F(used[2+j],2)
                if not -used[j]<=h<=0:
                    continue
            count_ok+=walk(tuple(v-int(i==j) for i,v in enumerate(left)))
        return count_ok
    # Enumerate every procedure order once, checking the two half-unit bounds.
    def visit(left,first,negative,positive,zero):
        if not any(left):
            for case,event in first.items():
                expected[case][event]+=1
            key='all' if negative and positive and zero else 'without-deletion' if negative and positive else 'failed'
            joint[key]+=1
            assert all(event=='ok' for event in first.values())==(key=='all')
            assert all(first[key]=='ok' for key in ('both','no-A','no-B','without'))==(negative and positive)
            return
        used=tuple(a-b for a,b in zip(LIMIT,left))
        for j,q in enumerate(left):
            if not q:
                continue
            rest=tuple(v-int(i==j) for i,v in enumerate(left))
            if j>=2:
                visit(rest,first,negative,positive,zero)
                continue
            h2=2*used[1-j]-used[2+j]
            lo=-2*used[j]
            copy=first.copy()
            for case,ok in first.items():
                if ok!='ok':
                    continue
                if 'AB'[j] in EFFECT[case]:
                    fail=h2<lo
                else:
                    fail=h2>(0 if case.startswith('drop') else 1)
                if fail:
                    copy[case]=str(sum(used)+1)
            visit(rest,copy,negative and h2<=1,positive and h2>=lo,zero and h2<=0)
    visit(LIMIT,{k:'ok' for k in cases},True,True,True)
    assert joint['all']==walk(LIMIT) and sum(joint.values())==count(LIMIT)
    for case,tab in cases.items():
        assert expected[case]==Counter(tab['first_failure_by_step'],ok=tab['complete'])
    return joint


if __name__=='__main__':
    outcomes={key:inspect(key) for key in EFFECT}
    emit(dict(multiset=dict(zip(WORDS,LIMIT)),order_count=count(LIMIT),
              examples=['counts so far in RA RB KA KB order','contested read','h','numerator','expected','observed'],
              units='one step here is a complete R or K, not one contact',
              windows=compare(outcomes),by_history=outcomes))

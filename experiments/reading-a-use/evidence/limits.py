"""Unchanged connections, and a bound after different increases but a common pulse."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction as F
from itertools import product, permutations
from math import ceil

from bench import (actors, active, d, delta, emit, entries, exclude, give,
                   groups, intercept, label, names, q)
from schedule import J, prefix, count


def matched(m,k,s,r):
    history=[('A','A')]*s+[('A','')]*r+[('','')]*(k-s-r)
    a,b=history[-1]
    history[-1]=a,b+J
    state=prefix(m,history)
    assert label(state)=='S' and count(state)==r
    sites=actors(state)
    assert q(state,'S','C')==k-1
    for i in sites[1:-1]:
        assert q(state,i,'S')==k+F(1,m)+s*(i=='A')
        assert q(state,i,'C')==(r+m*s)*(i=='A')
        for j in sites[1:-1]:
            if i!=j:
                assert q(state,i,j)==F(1,m)+F(m*k,m-1)
    return state


def signs(state):
    return {(i,j):int(d(state,i,j)>0) for i,j in permutations(actors(state),2)}


def exact():
    result=[]
    for m in range(2,5):
        for l in [1,2]:
            k=m*m*l
            base=matched(m,k,l,0)
            sig=signs(base)
            receiver_values=[]
            for r in range(k-l+1):
                state=matched(m,k,l,r)
                sigs=signs(state)
                assert all(sigs[i,'A']==0 for i in actors(state) if i!='A')
                assert {ij for ij in sigs if sig[ij]!=sigs[ij]}==({('A','S')} if r else set())
                answer=give(state,'','A')
                assert active(answer,'A')==int(r>0)
                response=give(answer,'',exclude(actors(state),'A'))
                assert label(response)=='' and response.loads==state.loads
                receiver_values.append(max(d(state,i,'A') for i in actors(state) if i!='A'))
            result.append(dict(m=m,cycles=k,successes=l,maximum_count=k-l,
                               largest_input_on_A=str(max(receiver_values))))
    horizon=[]
    for m in range(2,5):
        for k in range(2,13):
            rows=[signs(matched(m,k,0,r)) for r in range(1,k+1)]
            h=ceil(F(k-1,m))
            for part in [rows[:h-1],rows[h-1:]]:
                assert all(row==part[0] for row in part)
            if h>=2:
                assert signs(matched(m,k,1,h-1))==signs(matched(m,k,1,h))
            horizon.append([m,k,h])
    return dict(matched=result,overlap_horizons=horizon)


def large():
    # Positive multiplicities for the five types in large-margins.md.
    types=[('',''),('A',''),('A','A'),(J,''),(J,J)]
    duration=6
    def margins(s):
        return {i+' from '+subset:d(s,i,subset)
                for i in actors(s) for subset in groups(exclude(actors(s),i))
                if 0<len(subset)<3}
    # An explicit witness for the polynomial argument. The sequence need
    # only work for one strict bound. Do not measure a rate or choose by score.
    for b,repeat in product(range(2,6),(1,4,16,32)):
        tests=[row for i,row in enumerate(types) for _ in range(repeat*b**i)]
        state=prefix(2,tests)
        full=margins(state)
        least=min(map(abs,full.values()))
        if least>2*duration:
            break
    else:
        raise AssertionError('no witness at these values')
    # Change one actual A receipt locally at S. If y is negative the
    # all-neighbour tie is released, otherwise A alone was activating S.
    y=d(state,'S','A')
    cue='A' if y>0 else 'A'+J+'C'
    before=give(state,cue)
    whole=give(before,J,'S')
    altered=intercept(before,J,'S','A','S')
    assert whole.pulses!=altered.pulses
    assert len(delta(whole,altered))==1
    first,second=[give(v,'S') for v in (whole,altered)]
    assert first.pulses==second.pulses and first.loads!=second.loads
    # Three steps have been taken. Check every one-step continuation and
    # a specified three-step family to the limit.
    sites=actors(state)
    conditions=[]
    for values in product((-1,0,1),repeat=4):
        hi,mid=[''.join(i for i,x in zip(sites,values) if x==choice) for choice in (1,0)]
        conditions.append((hi,mid))
    family=[('','S'),('','A'),('',J),('','C'),('',sites),('A','S'),('S',J),('C','A')]
    def same(word):
        s,t=first,second
        for hi,mid in word:
            s,t=[give(u,hi,mid) for u in (s,t)]
            assert s.pulses==t.pulses
            assert s.loads!=t.loads
    for contact in conditions:
        same([contact])
    for word in product(family,repeat=3):
        same(word)
    # Supplement decided after the initial six contacts. See longer.md.
    mins=[]
    for origin in (first,second):
        values=margins(origin)
        mins.append(min(abs(value) for address,value in values.items() if address[0] in 'S'+J))
    assert min(mins)==F(251,2)
    left,right=first,second
    for _ in range(63):
        left,right=give(left,'S'+J),give(right,'S'+J)
        assert left.pulses==right.pulses
    inputs=[d(v,J) for v in (left,right)]
    final=[label(give(v,'',J)) for v in (left,right)]
    assert inputs==[F(-1,2),F(3,2)] and final==['',J]
    extension=dict(affected_minima=mins,pair_repetitions=63,contact=64,
                   later_inputs=inputs,later_pulses=final)
    return dict(later=extension,types=types,multiplicity=[repeat*b**i for i in range(len(types))],
                cycles=len(tests), signed_values=full, minimum_absolute=least,
                L=duration, cue=cue, firing=[label(whole),label(altered)],
                changes=delta(first,second),one_step=len(conditions),
                short_family=family,three_steps=len(family)**3)


if __name__=='__main__':
    emit(dict(preservation=exact(),large=large()))

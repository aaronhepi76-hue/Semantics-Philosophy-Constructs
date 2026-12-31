"""Separate erasing distant entries from genuinely losing information, then vary their use."""
import sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from field import State
from twelve import build
from triple import targets
from histories import bits, films

TOTAL = Counter()


def row_sum(state):
    return tuple(map(sum,state.loads))


def reduce_state(t, state, both_lit):
    """All changes except h-mark, chosen neighbours, and specified row totals are discarded."""
    retained = []
    for i,x in enumerate(t.V):
        y = t.V[(i+1)%t.n]
        retained.append(('h',x,t.gain(state,'h',x)))
        if not both_lit or not (t.gain(state,'h',x) or t.gain(state,'h',y)):
            retained.append((x,y,t.gain(state,x,y)))
    small = t.change(t.initial, retained)
    top = row_sum(state)
    low = row_sum(small)
    deltas = [(x,'L',F(top[t.ix[x]]-low[t.ix[x]],t.scale)) for x in t.V + tuple('hMN')]
    assert min(v for _,_,v in deltas)>=0
    return t.change(small, deltas)


def decode(t, state):
    last = [t.gain(state,'h',x)==0 for x in t.V]
    w2, w1 = F(2,3), 2*t.w
    picture = []
    for i,x in enumerate(t.V):
        j = (i+1)%t.n
        value = t.gain(state,x,t.V[j]) - (w2 if last[i] and last[j]
                                          else w1 if not (last[i] or last[j]) else 0)
        assert value in (0,w2,w1)
        picture.append(value)
    start = picture.index(w1)
    first = [None]*t.n
    first[start] = 0
    for k in range(t.n-1):
        i = (start+k)%t.n
        first[(i+1)%t.n] = first[i] ^ int(picture[i] == 0)
    return tuple(bits(i for i,x in enumerate(xs) if x) for xs in (first,last))


def outputs(t, state):
    return [t.visible(t.sequence(state,t.suffix(s))[-1]) for s in (None,*range(t.n))]


def catalogue(t):
    unique, all_outputs = {}, set()
    how_many = 0
    for a,b,arrivals in films(t.n,3):
        how_many += 1
        cut = t.sequence(t.initial,t.prefix(a,b))[-1]
        first = reduce_state(t,cut,False)
        final = reduce_state(t,cut,True)
        assert decode(t,first) == (a,b)
        predicted = tuple(targets(t.n,arrivals,s) for s in range(t.n))
        all_outputs.add(predicted)
        assert unique.setdefault(final,predicted) == predicted
        for source in (None,*range(t.n)):
            suffix = t.suffix(source)
            outcomes = [t.sequence(state,suffix) for state in (cut,first,final)]
            assert all(t.visible(path[-1]) == targets(t.n,arrivals,source) for path in outcomes)
            TOTAL['compared_probes'] += 1
            if t.visible(outcomes[0][3]) != t.visible(outcomes[2][3]):
                TOTAL['changed_intermediate'] += 1
    return dict(n=t.n, rounded=t.rounded, histories=how_many, first_recoveries=how_many,
                second_states=len(unique), distinct_response_patterns=len(all_outputs))


def merging(t):
    cuts = [t.sequence(t.initial,t.prefix(a,11))[-1] for a in (7,19)]
    assert cuts[0] != cuts[1]
    assert reduce_state(t,cuts[0],False) != reduce_state(t,cuts[1],False)
    assert reduce_state(t,cuts[0],True) == reduce_state(t,cuts[1],True)
    return outputs(t, reduce_state(t,cuts[0],True))


def checks(t):
    results = {}
    for a,mode,mask in ((67,'both',3),(73,'M',1),(76,'M',2),(70,'N',0)):
        state = t.sequence(t.initial,t.prefix(a,7))[-1]
        ordinary = outputs(t,state)
        assert ordinary == [0,2*(mask&1),(mask & 1) | ((mask & 2) << 1),mask&2,0,0,0,0]
        results[a] = dict(mode=mode, original=ordinary)
        if mode == 'both':
            continue
        # Visit 25 is third in the common later sequence.
        free = [t.visible(t.sequence(state,t.suffix(s),skip=(3,mode))[-1]) for s in (None,*range(t.n))]
        assert free == [0,2,5,2,0,0,0,0]
        results[a]['without_helper'] = free
        if mode == 'N':
            continue
        i = 0 if mask == 1 else 2
        adjustment = [('V1',t.V[i],2*t.w),('V1','p',-2*t.w),(t.V[i],'q',-2*t.w),('p','q',2*t.w)]
        closed = t.change(state,adjustment)
        assert row_sum(closed) == row_sum(state)
        assert outputs(t,closed) == [0]*8
        assert t.change(closed,[(x,y,-z) for x,y,z in adjustment]) == state
        results[a]['without_link_effect'] = outputs(t,closed)
        for s,j in ((i,1),(1,i)):
            pulse = t.V[s]
            target = t.V[j]
            normal = t.sequence(state,t.suffix(s))
            quiet = t.sequence(state,t.suffix(s),omit=(4,pulse,target))
            assert quiet[:3] == normal[:3]
            assert t.lit(normal[3],target) and not t.lit(quiet[3],target)
            assert t.lit(normal[-1],target) and not t.lit(quiet[-1],target)
            assert t.visible(quiet[-1]) == 0
            TOTAL['interrupted_uses'] += 1
    return results


if __name__ == '__main__':
    rows = [catalogue(build(n,r)) for n in range(7,12) for r in (False,True)]
    named = [dict(rounded=r,merged=merging(build(7,r)),films=checks(build(7,r))) for r in (False,True)]
    print(json.dumps(dict(catalogue=rows, examples=named, totals=TOTAL),sort_keys=True,indent=2))

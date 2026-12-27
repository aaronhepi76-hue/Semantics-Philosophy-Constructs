"""Do reports of any light in a region preserve a temporal distinction?
An investigator's enumeration independent of the components in study.py.
Python 3.10 or later. No model of judgement is present.
"""
from itertools import combinations, product
from collections import Counter
import json

if not __debug__:
    raise SystemExit('Assertions must remain on.')

def field_sets(n):
    return [f for k in range(1,n+1) for f in combinations(range(n),k)]

def distinct(values, readings):
    seen={}
    for z,y in zip(values,readings,strict=True):
        if y in seen and z!=seen[y]:
            return False
        seen[y]=z
    return True

def one_two(values, readings):
    return {y for z,y in zip(values,readings) if z==1}.isdisjoint(
           {y for z,y in zip(values,readings) if z==2})

def make_table(n):
    positions=range(n)
    settings=field_sets(n)
    words=list(product((0,1),repeat=n))
    # Every possible single yes/no report has one position in this code.
    # Masking the full vector merely selects which of those reports are available.
    reports=[sum(1<<j for j,r in enumerate(settings) if any(w[i] for i in r))
             for w in words]
    runs=[sum(x==1 and (i==0 or not w[i-1]) for i,x in enumerate(w)) for w in words]
    separate=[sum(w) for w in words]
    return positions,settings,words,reports,runs,separate

def compare(n,masks):
    pos,fields,words,full,runs,number=make_table(n)
    def select(choices):
        return sum(1<<fields.index(tuple(s)) for s in choices)
    private=[select([(i,)]) for i in pos]
    all_private=sum(private)
    permitted=[private[0]|select([(0,1)]),*private[1:-1],private[-1]|select([(n-2,n-1)])]
    contributions=[full[words.index(tuple(int(j==i) for j in pos))] for i in pos]
    tests=Counter()
    for mask in masks:
        seen=[y&mask for y in full]
        single=one_two(runs,seen)
        all_runs=distinct(runs,seen)
        rule=all(bool(mask&field) for field in permitted)
        assert single==all_runs==rule, (n,mask,'runs')
        pair=one_two(number,seen)
        all_counts=distinct(number,seen)
        not_contained=all((mask&i&~j)!=0 for a,i in enumerate(contributions)
                          for b,j in enumerate(contributions) if a!=b)
        assert pair==not_contained,(n,mask,'separate pair')
        assert all_counts==(mask&all_private==all_private),(n,mask,'all counts')
        tests.update(dict(families=1,one_run_vs_two=int(single),
                          all_run_counts=int(all_runs),
                          one_independent_event_vs_two=int(pair),
                          every_independent_count=int(all_counts)))
    return dict(tests)

def larger(n):
    pos,fields,*_=make_table(n)
    # Each essential witness is deleted in turn. Also add every report except
    # the candidates for one particular required witness.
    current={(i,) for i in pos}
    width=len(fields)
    def mask(items):
        return sum(1<<fields.index(tuple(f)) for f in items)
    selected={0,(1<<width)-1}
    for first,last in product((False,True),repeat=2):
        edges={(0,1) if first else (0,), (n-2,n-1) if last else (n-1,)}
        sufficient=edges | {(i,) for i in range(1,n-1)}
        selected.add(mask(sufficient))
        for item in sufficient:
            selected.add(mask(sufficient-{item}))
    for i in range(n):
        absent={(i,)}
        if i==0: absent.add((0,1))
        if i==n-1: absent.add((n-2,n-1))
        selected.add(mask(set(fields)-absent))
    selected.add(mask(current))
    selected.add(mask(set(fields)-current))
    return compare(n, sorted(selected))

if __name__=='__main__':
    exhaustive={n:compare(n,range(1<<len(field_sets(n)))) for n in (3,4)}
    constructed={n:larger(n) for n in range(5,9)}
    print(json.dumps(dict(exhaustive=exhaustive,selected_families=constructed,
                          note='Counts of families, not measures of an agent.'),
                     sort_keys=True,indent=2))

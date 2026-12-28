"""Which transitions preserve which earlier uses? Read record 24's
calibration for the receiver and the later consequences for examination."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
import gzip,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import HERE,deposit


def read24():
    def rows(s):
        with gzip.open(HERE/'records'/s) as file:
            yield from map(json.loads,file)
    formed=rows('24-formed.jsonl.gz')
    checked=rows('24-after.jsonl.gz')
    examples={}
    reversed_rows={}
    for x,y in zip(formed,checked):
        values=tuple(map(tuple,x['calibration']))
        if values!=((0,0),(0,1),(1,0),(1,1)) or y['status']!='unchanged':
            continue
        target=examples if x['known']==sorted(x['known']) else reversed_rows
        target[tuple(x['report'])]=y['outlets']['fixed']
    assert len(examples)==len(reversed_rows)==4
    assert list(reversed(examples.values()))==[reversed_rows[k] for k in sorted(examples)]
    ids=sorted(examples)
    uses=list(zip(*(examples[t] for t in ids)))
    assert uses==list(product((0,1),repeat=4))
    return ids,uses


def paths(rule):
    return [(i,j) for i,mask in enumerate(rule) for j in range(4) if mask&(1<<j)]


def infer(rule,register):
    # One and the same procedure over every branch. The supplied
    # register lists the candidate's two responses at one time.
    observed=[set() for _ in range(4)]
    for i,j in paths(rule):
        observed[2*register[i][0]+register[j][1]].add(i)
    return [sorted(group) for group in observed]


def limits(rule):
    # Independent criterion in the plan, binary groups.
    bits=[{k%2 for k in range(4) if r&(1<<k)} for r in rule]
    pair=[bits[j].isdisjoint(bits[j+1]) for j in (0,2)]
    if all(pair):
        delta=[next(iter(bits[x])) for x in (0,2)]
        for i,j in paths(rule):
            assert ((i%2)^delta[i//2])==j%2
    return sum(pair)


def all_rules(states,uses):
    kept=[]
    counts=Counter()
    witnesses={}
    for rule in product(range(1,16),repeat=4):
        groups=infer(rule,states)
        guarantee=[h for h,w in enumerate(uses)
                   if all(len({w[i] for i in indices})<=1 for indices in groups)]
        possible=limits(rule)
        exact=all(len(options)<=1 for options in groups)
        assert len(guarantee)==2**(2+possible)
        assert exact==(len(guarantee)==16)==(possible==2)
        counts[(possible,len(guarantee))]+=1
        row=dict(relation=rule,possible_old=groups,guaranteed=guarantee)
        kept.append(row)
        if rule in ((1,2,4,8),(15,15,15,15),(5,10,5,10),(10,5,10,5),
                     (10,5,5,10),(1,2,15,15)):
            witnesses[str(rule)]=row
    assert counts=={(2,16):324,(1,8):7452,(0,4):42849}
    deposit('25-relations.jsonl.gz',kept)
    deposit('25-totals.json',dict(register=states,uses=uses,
        counts=sorted(counts.items()),examples=witnesses))
    print('complete groups, guaranteed uses',counts)


def supply(states):
    observations={}
    for i,j in product(range(4),repeat=2):
        a,b=states[i]
        c,d=states[j]
        observations[(i,j)]={
            'two_times':(a,d), 'together':(a,b), 'whole_present':(a,c,d),
            'retained_sample':(a,b,d), 'changed':(a,d,int(b!=d)),
            'late_copy':(a,d,c,d), 'did_subject_change':(a,d,int(i!=j))}
    roles=[]
    for name in next(iter(observations.values())):
        inverse=defaultdict(list)
        for pair,channels in observations.items():
            inverse[channels[name]].append(pair)
        row=[]
        for reading,admitted in sorted(inverse.items()):
            old=sorted(set(i for i,j in admitted))
            row.append(dict(observed=reading,compatible=admitted,old=old))
            if name=='changed':
                assert old==[2*reading[0]+(reading[1]^reading[2])]
        all_unique=all(len(r['old'])==1 for r in row)
        assert all_unique==(name in ('together','retained_sample','changed'))
        print(name,all_unique,'ambiguous',sum(len(q['old'])!=1 for q in row))
        roles.append(dict(mode=name,exact=all_unique,views=row))
    deposit('25-added.json',roles)


if __name__=='__main__':
    registry,profiles=read24()
    all_rules(registry,profiles)
    supply(registry)

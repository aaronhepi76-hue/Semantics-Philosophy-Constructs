"""External test of what the live lengths of any number of contacts settle.
The actual recorder is read from the earlier study, without modification.
"""
from pathlib import Path
from hashlib import sha256
from itertools import product
from collections import defaultdict,Counter
import sys,json
here=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run with assertions on.')
assert sha256((here/'Before-several-contacts.txt').read_bytes()).hexdigest()==(
    '34862a3cfe7a5ea5894856c9d6aea87e09b0a2ccb48d29bbb06a0fa63f0330df')
assert sha256((here/'original/sense.py').read_bytes()).hexdigest()==(
    'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287')
sys.path.insert(0,str(here/'original'))
from sense import PulseFile

def live(trace,width):
    p=PulseFile(width)
    for frame in trace:
        p.step(*(9*x for x in frame))
    n=sum(gap for gap,_ in p.rows)+p.since
    assert n==len(trace)
    for j,v in enumerate(p.states):
        if not v:
            assert (n>p.ages[j])==any(t[j] for t in trace)
    return tuple(p.states),tuple(p.ages),p.since

def possible(sig,i):
    levels,ages,since=sig
    assert levels[i]==0
    m=max(ages)
    if not any(levels) and min(ages)==m:
        assert since in (m,m-1)
        return frozenset([since<m])
    if ages[i]<m:
        return frozenset([True])
    return frozenset([False,True])

def witness(levels,ages,n):
    assert max(ages)<=n
    # Produce each prescribed final stretch by setting the previous part
    # to the opposite value. At full length the entire history is constant.
    return tuple(tuple(v if t>=n-a else 1-v for v,a in zip(levels,ages))
                     for t in range(n))

def exhaustive(width,end):
    histories=0
    seen=defaultdict(set)
    frames=list(product((0,1),repeat=width))
    for n in range(end+1):
        for trace in product(frames,repeat=n):
            histories+=1
            sig=live(trace,width)
            if max(sig[1])>=end:
                # A history of length M+1 is needed to test all alternatives.
                continue
            for i,x in enumerate(sig[0]):
                if not x:
                    seen[sig,i].add(any(time[i] for time in trace))
    outcomes=Counter()
    for (sig,i),got in seen.items():
        assert got==possible(sig,i),(sig,i,got)
        label='either' if len(got)==2 else ('previously_high' if True in got else 'always_low')
        outcomes[label]+=1
        if len(got)==2:
            levels,ages,since=sig
            m=max(ages)
            for n in (m,m+1):
                wit=witness(levels,ages,n)
                assert live(wit,width)==sig
                assert any(t[i] for t in wit)==(n>m)
    return dict(input_histories=histories,maximum_length=end,
                largest_current_length_in_groupings=end-1,low_contact_cases=dict(outcomes))

def constructed():
    tested=0
    for w in (2,3,5,9):
        for m in (6,11,19):
            for ages in ((m,)*w,(m,)+(m-1,)*(w-1), (m,)+(1,)*(w-1),
                         tuple(max(1,m-j) for j in range(w))):
                for levels in ((0,)*w,(0,)+(1,)*(w-1),(1,)+(0,)*(w-1)):
                    found=defaultdict(set)
                    for n in (m,m+1,m+4):
                        trace=witness(levels,ages,n)
                        sig=live(trace,w)
                        for i,x in enumerate(levels):
                            if x==0:
                                found[sig,i].add(any(t[i] for t in trace))
                        tested+=1
                    for (sig,i),ans in found.items():
                        assert ans==possible(sig,i)
    return tested

if __name__=='__main__':
    exact={w:exhaustive(w,n) for w,n in [(1,10),(2,7),(3,5),(4,4),(5,3)]}
    print(json.dumps(dict(exhaustive=exact,constructed_checks=constructed()),
                     sort_keys=True,indent=2))

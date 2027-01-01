"""Finite checks of a one-way reviewer handover. No Ada or reviewers are run."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
import sys
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parents[1]/'verifier'))
import kernel
def subsets(n,k):
    return [frozenset(s) for s in combinations(range(n),k)]
def inputs(n):
    return sum((subsets(n,k) for k in range(n+1)),[])
def text(S):return ''.join('XYZWVUTSRQ'[x] for x in sorted(S)) or 'none'
def answers(a,b,ask):
    z=a&b
    if ask=='exists':return ['yes' if z else 'no']
    if ask=='one':return list(text(z)) if z else ['none']
    if ask=='first':return [text(z)[0] if z else 'none']
    return [text(z)]
def groups(items):
    if not items:yield [];return
    a,*tail=items
    for p in groups(tail):
        yield [[a]]+p
        for i,g in enumerate(p):yield p[:i]+[[a]+g]+p[i+1:]
def brute(n,k):
    things=inputs(n)
    q=subsets(n,k)
    results={v:Counter() for v in ['exists','one','first','all']}
    for p in groups(things):
        for v,counts in results.items():
            if all(set.intersection(*(set(answers(a,b,v)) for a in g)) for g in p for b in q):
                counts[len(p)]+=1
    return results
def messages(n,k,ask):
    r=n-k+1
    def encode(s):
        if ask=='exists':return 'many' if len(s)>=r else text(s)
        if ask in ('one','first'):return text(sorted(s)[:r])
        return text(s)
    return encode
def counts(n,k):
    r=n-k+1
    m=sum(comb(n,j) for j in range(r))
    return {'exists':m+1,'one':m+comb(n,r),'first':m+comb(n,r),'all':2**n}
def check(n,k,source):
    send=messages(n,k,source)
    rows=[]
    for a in inputs(n):
        for b in subsets(n,k):
            rows.append(dict(id=text(a)+'-'+text(b),source='Allowed alternative',view=dict(message=send(a),later=text(b)),
                         context=dict(first=text(a)),answers={v:answers(a,b,v) for v in counts(n,k)}))
    record=dict(recipient='Coordinator',cut='After both lists',scope='Finite handover',rows=rows)
    kernel.validate(record)
    assert len(set(send(a) for a in inputs(n)))==counts(n,k)[source]
    return {v:kernel.possible(rows,['message','later'],v)[0] for v in counts(n,k)}
def verify():
    total=0
    for n in range(1,4):
        for k in range(1,n+1):
            c=brute(n,k)
            assert {v:min(d) for v,d in c.items()}==counts(n,k)
            print(n,k,c)
    for n in range(1,7):
        for k in range(1,n+1):
            for source in ('exists','one','all'):
                table=check(n,k,source)
                assert table[source]=='holds_on_rows'
                for use in table:
                    assert (table[use]=='holds_on_rows')==(counts(n,k)[source]>=counts(n,k)[use]),(n,k,source,table)
                total+=len(table)
    print(total,'tests of 3 summary procedures against 4 uses, 1 to 6 cases, all nonzero later sizes.')
if __name__=='__main__':verify()

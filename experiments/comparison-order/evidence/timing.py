"""Paper-independent checks of when counts of uses answer a relational question."""
from pathlib import Path
from itertools import permutations,combinations,product
from collections import defaultdict,Counter
from hashlib import sha256
import math,json,sys
if not __debug__:raise RuntimeError('Keep assertions enabled')
here=Path(__file__).resolve().parent
plan=sha256((here/'Before-changing-the-order-rule.txt').read_bytes()).hexdigest()
assert plan=='f8b8805864420f58047dd9786bc104d12c1f163495279be97a925ca98fac9ea0'
P,M=0,1
def judge(pairs,word):
    reports=[]
    for l,r in pairs:
        reports.append(int(word[l]==word[r]))
        if not reports[-1]:break
    return tuple(reports)
def prefix(pairs):
    seen=[]
    for e in pairs:
        seen.append(e)
        if P in e:return tuple(seen)
    raise ValueError('the exceptional place was never reached')
def exercise(seq,n):
    use=Counter(j for k in seq for j in k)
    earlier=tuple(tuple(int(i in step) for step in seq) for i in range(n))
    return dict(pairs=seq,counts=tuple(use[i] for i in range(n)),
                length=len(seq),active=earlier,opposite=M in seq[-1],
                report=(1,)*(len(seq)-1)+(0,))
def catalogue(n,paths):
    totals=Counter()
    never=[]
    by_count=defaultdict(set)
    by_both=defaultdict(set)
    by_only=defaultdict(set)
    by_any=defaultdict(set)
    for seq in paths:
        item=exercise(seq,n)
        final=item['opposite']
        assert item['active'][P][-1] and not any(item['active'][P][:-1])
        assert bool(item['active'][M][-1])==final
        totals[len(seq),final]+=1
        k=item['counts'][M]
        if (k==len(seq))!=final and len(never)<2:never.append(item)
        by_count[item['counts']].add(final)
        by_any[tuple(bool(z) for z in item['counts'])].add(final)
        by_both[k,len(seq)].add(final)
        by_only[k].add(final)
    unambiguous=lambda d:all(len(t)==1 for t in d.values())
    return dict(number=n,courses=sum(totals.values()),by_length=sorted((*k,num) for k,num in totals.items()),
           single_count=unambiguous(by_only),count_and_length=unambiguous(by_both),
           counts_of_all=unambiguous(by_count),ever_on_all=unambiguous(by_any),
           examples_against_rule=never)
def every_prefix(n):
    # All distinct used prefixes. Unused suffixes need not be listed.
    others=tuple(combinations(range(1,n),2))
    for size in range(len(others)+1):
        for start in permutations(others,size):
            for j in range(1,n):yield start+((P,j),)
def every_first(n):
    for order in permutations(range(n)):
        yield prefix(combinations(order,2))
def check_swap(n):
    words=list(product((0,1),repeat=n))
    count=0
    for order in permutations(range(n)):
        if order[0]>order[1]:continue
        left=list(combinations(order,2))
        right=list(combinations((order[1],order[0],*order[2:]),2))
        for bits in words:
            a,b=judge(left,bits),judge(right,bits)
            assert a==b
            assert a[-1]==int(len(set(bits))==1)
            count+=1
    assert count==math.factorial(n)//2 * 2**n
    return [n,count]
def delayed(p_moves):
    records=defaultdict(list)
    for order in permutations(range(3)):
        evidence=exercise(prefix(combinations(order,2)),3)
        for p,m in product(range(2 if p_moves else 1),range(2)):
            def receive(i,lag):
                active=evidence['active'][i]
                return (0,)*lag+active+(0,)*(4-lag-len(active))
            records[receive(P,p),receive(M,m)].append((order,p,m,evidence['opposite']))
    return [(k,v) for k,v in records.items() if len({row[-1] for row in v})>1]
def main():
    fixed=[catalogue(n,every_first(n)) for n in range(2,8)]
    for n,item in enumerate(fixed,2):
        assert item['count_and_length'] and not item['examples_against_rule']
        assert item['courses']==math.factorial(n)
    free=[catalogue(n,every_prefix(n)) for n in range(2,6)]
    witnesses=[exercise(e,4) for e in [((2,3),(1,0)),((2,1),(3,0))]]
    assert witnesses[0]['counts']==witnesses[1]['counts']
    assert witnesses[0]['opposite']!=witnesses[1]['opposite']
    swaps=[check_swap(n) for n in range(2,8)]
    print(json.dumps(dict(plan=plan,fixed=fixed,free=free,pair=witnesses,exchange=swaps,
          delayed_M=delayed(False),either_delayed=delayed(True)),sort_keys=True,indent=1))
if __name__=='__main__':main()

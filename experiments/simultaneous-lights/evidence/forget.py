"""Check time loss after adding visits. Only the examiner inspects selected readings."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from histories import verdicts, relation, bits


def total(n, a, b):
    return tuple(((a>>i)&1)+((b>>i)&1) for i in range(n))


def criterion(h):
    single = [i for i,q in enumerate(h) if q==1]
    return (0 not in h and max(h[:2])==2 and len(single)>0 and
            all((j-i)%2 for i,j in zip(single,single[1:]+single[:1])))


def depth(rows, s):
    # Exhaust all discriminating readings and both possible replies.
    @lru_cache(None)
    def solve(subset):
        if len({x[1] for x in subset})==1:
            return 0
        best = len(s)+1
        for i in s:
            left=tuple(z for z in subset if z[0]>>i & 1)
            right=tuple(z for z in subset if not (z[0]>>i & 1))
            if left and right:
                best=min(best,1+max(solve(left),solve(right)))
        return best
    return solve(tuple(sorted(rows)))


def cover_phase(terms):
    possibilities = [p for p in (0,1) if all(terms[i]==terms[(i+1)%len(terms)]
                                               for i in range(p,len(terms),2))]
    assert len(possibilities)==1
    return possibilities[0]


def query(terms):
    # Request alternate terms, infer the last alternate if necessary, then read between.
    d=len(terms)//2
    indices=[0]
    for i in range(2,2*d,2):
        if i < 2*d-2:
            indices.append(i)
            right=terms[i]
        else:
            right=1-terms[0]
            assert right==terms[i]
        if terms[0]!=right:
            indices.append(i-1)
            phase=int(terms[i-1]!=terms[0])
            assert len(indices)<=d
            return phase,len(indices)
    raise AssertionError('mixed labels required')


def verify(h, rows, k, counts):
    n=len(h)
    singles=[j for j,v in enumerate(h) if v==1]
    known=int(singles[0] in (0,1))
    d=n-k
    assert d>=2 and len(singles)==2*d
    # The two possible covers each use one fixed spatial parity of edge start.
    # S contains 01 precisely when the run of doubles pairs 0 to 1.
    j=0
    while h[j % n] == 2:
        j-=1
    joined=(h[0]==h[1]==2 and (-j)%2==1)
    worst=0
    for b, verdict in rows:
        terms=[(b>>i & 1) ^ (i%2) for i in singles]
        phase,used=query(terms)
        worst=max(worst,used)
        assert phase==cover_phase(terms)
        cover=(singles[phase]%2==0)
        assert (verdict==2)==(joined ^ cover)
        counts['checked_films']+=1
    assert worst==d
    assert depth(rows,singles)+known==d
    counts['decision_checks']+=1
    counts['known_single']+=known

    earliest=None
    for r in range(n//2):
        window = bits({j%n for j in range(-r,2+r)})
        visible = defaultdict(set)
        for b,v in rows:
            visible[b&window].add(v)
        hidden = sum(not(window>>j & 1) for j in singles)
        good = all(len(vals)==1 for vals in visible.values())
        assert good == (hidden<=2)
        if good and earliest is None:
            earliest=r
    return earliest


def inspect(n, k, counts):
    groups=defaultdict(list)
    for (a,b),(num,c) in verdicts(n,k).items():
        if num!=1 or not c:
            continue
        h=total(n,a,b)
        assert all(h[i]-(b>>i & 1)==(a>>i & 1) for i in range(n))
        groups[h].append((b,relation(c)))
        counts['films']+=1
    over=0
    uncertain=0
    for h,rows in groups.items():
        mixed=len({v for _,v in rows})>1
        assert mixed==criterion(h),(n,k,h,rows)
        if mixed:
            uncertain+=1
            over=max(over,verify(h,rows,k,counts))
    assert uncertain>0 if k>n//2 else uncertain==0
    if uncertain:
        assert over==n//2-2
    if (n,k)==(8,5):
        test=total(8,bits((7,0,2,3,5)),bits((0,1,3,4,6)))
        assert 0 not in test and {v for _,v in groups[test]}=={2}
    return dict(n=n,k=k,total_patterns=len(groups),uncertain=uncertain,
                worst_radius=over,individual_including_known=n-k if uncertain else 0)


if __name__ == '__main__':
    counts=Counter()
    rows=[inspect(n,k,counts) for n in (8,10,12) for k in range(2,n-1)]
    print(json.dumps(dict(rows=rows,counts=counts),indent=2,sort_keys=True))

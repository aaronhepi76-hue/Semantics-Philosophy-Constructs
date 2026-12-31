"""Follow-up count of physical histories. Compare actual signs against a path calculation."""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from histories import films

ORDER = ((1,1),(1,-1),(-1,1),(-1,-1))


def components(n, i, j):
    # Remove the earlier and later vertices used by the two named arrivals.
    allowed = set(range(n)) - {(-i)%n, (1-j)%n}
    graph = {x:set() for x in allowed | set(range(n+2,2*n))}
    for x in allowed:
        for y in (n+(x-1)%n,n+(x+1)%n):
            if y in graph:
                graph[x].add(y)
                graph[y].add(x)
    seen, lengths = set(), []
    for v in graph:
        if v not in seen and len(graph[v])<2:
            size, live = 0, {v}
            while live:
                head=live.pop()
                seen.add(head)
                size+=1
                live.update(graph[head]-seen)
            lengths.append(size)
    assert seen == set(graph)
    return sorted(lengths)


def coefficient(a,b,k):
    return sum(comb(a-r,r)*comb(b-k+r,k-r)
               for r in range(max(0,k-b//2),min(k,a//2)+1))


def counts(n,k,paths):
    h = coefficient(n-2,n-2,k-2)
    result = [h]*4
    if n%2 and k==n-1:
        result[1]-=1
    if n%2 and k==n:
        result=[1,0,0,1]
    assert result == [coefficient(a,b,k-2) for a,b in paths]
    return result


def test():
    examples = {}
    cases = Counter()
    for n in range(7,33):
        lengths = [components(n,*s) for s in ORDER]
        for k in range(2,n+1):
            predicted=counts(n,k,lengths)
            cases['formulas'] += 1
            if n>11:
                continue
            actual = Counter()
            final = defaultdict(Counter)
            for a,b,signs in films(n,k):
                if b & 3 == 3:
                    signed = signs[0],signs[1]
                    actual[signed] += 1
                    final[b][signed] += 1
            cases['histories'] += sum(actual.values())
            assert [actual[s] for s in ORDER] == predicted, (n,k,predicted,actual)
            if k==3:
                for last, by_sign in final.items():
                    assert by_sign[1,1]+by_sign[-1,-1] == by_sign[1,-1]+by_sign[-1,1]
                    cases['fixed_triples'] += 1
                if n==7:
                    examples['012']=[final[7][s] for s in ORDER]
            if n==7 and k==4:
                examples['6012']=[final[71][s] for s in ORDER]
            if n==7 and k==6:
                examples['six_lights']=predicted
    assert examples=={'012':[2,2,1,1], '6012':[2,4,1,2], 'six_lights':[9,8,9,9]}
    return dict(order=['++','+-','-+','--'], n7=examples, counts=cases)


if __name__ == '__main__':
    print(json.dumps(test(),indent=2,sort_keys=True))

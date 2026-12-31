"""Compare the complete movement histories, set calculation and ordinary pulses."""
from pathlib import Path
from collections import Counter
import sys
import json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from network import Ring, bits, colour, link
from census import films


def possible(n, truth):
    return {(i,j) for j in range(n) for i in range(n) if truth[j] >> i & 1}


def assess(t, A, X, rounds):
    """An investigator's calculation. The physical field does not consult it."""
    B = {e for e in t.E if not (A >> e[0] & X >> e[1] & 1)}
    F = set()
    result = [(B, F)]
    for _ in range(rounds):
        F1 = {e for e in t.E if e not in B and not B.isdisjoint(t.near[e])}
        B1 = B.union(*(t.near[e] for e in F1))
        assert F <= F1 and B <= B1 and F1.isdisjoint(B1)
        B, F = B1, F1
        result.append((B,F))
    return result


def limits(t, table):
    R = t.rounds
    count = Counter()
    examples = {}
    late = 0
    for (A,X),truth in table.items():
        steps = assess(t,A,X,R+2)
        true = possible(t.n,truth)
        must = {e for e in true if truth[e[1]].bit_count()==1}
        assert set(t.E) - steps[R][0] == true
        assert steps[R+1] == steps[R+2] == (steps[R][0],must)
        b = next(r for r,(B,F) in enumerate(steps) if B == steps[-1][0])
        f = next(r for r,(B,F) in enumerate(steps) if F == must)
        assert b <= f <= b+1
        late += f > R
        count[b,f] += 1
        examples.setdefault((b,f),[A,X])
    m = t.n if t.n % 2 else t.n//2
    assert max(b for b,f in count)==R and max(f for b,f in count)==m//2
    assert bool(late)==(t.n%4==0)
    return dict(n=t.n, films=len(table), rounds=R, after_read_time=late,
                first_complete=[[b,f,count[b,f],*examples[b,f]] for b,f in sorted(count)])

def source_test(t,A,X,red,steps,truth):
    s = {f"S{i}" + colour(i,red) for i in range(t.n) if A >> i & 1}
    x = {f"X{j}" for j in range(t.n) if X >> j & 1}
    names = lambda prefix, S: {link(prefix,e) for e in S}
    expected = [s | {"g"}, {"t"}, s | x | {"a"}, names("B",steps[0][0]) | {"g"}]
    for B,F in steps[1:]:
        expected += [names("F",F) | {"h"}, names("B",B) | {"g"}]
    allow = possible(t.n,truth)
    expected += [{"t"}, s | names("B",steps[-1][0]),
                 {link("D",e)+colour(e[0],red) for e in allow},
                 {f"Y{j}"+colour(i,red) for i,j in allow}]
    for events,target in zip(t.run(A,X,red),expected,strict=True):
        label, state = events
        current = t.enabled(state)
        assert current==target, (A,X,red,label,sorted(current^target))
    return len(expected)


def colours(A):
    k = A
    while True:
        yield k
        if not k:
            return
        k = (k - 1) & A


def actual(t,table):
    cases = visits = 0
    for (A,X),truth in table.items():
        steps = assess(t,A,X,t.rounds)
        for red in colours(A) if t.n==7 else [A & (X ^ 0b01101001)]:
            visits += source_test(t,A,X,red,steps,truth)
            cases += 1
    return dict(n=t.n, films=len(table), all_colours=t.n==7, cases=cases, visits=visits)

def dual():
    t = Ring(16)
    pairs = []
    for old,odd in [([1,3,5,6,8,10,12,15],False), ([1,3,5,8,10,12,14,15],True)]:
        A = bits(*old)
        X = 65535 ^ A
        start = int(odd)
        truth = [0]*16
        for i in range(start,16,2):
            j = (i+1)%16
            a,b = (i,j) if A >> i & 1 else (j,i)
            assert A >> a & X >> b & 1
            truth[b] = 1 << a
        assert (truth[2],truth[9]) == ((2,1024) if odd else (8,256))
        steps = assess(t,A,X,t.rounds)
        assert possible(16,truth) == set(t.E) - steps[-1][0]
        visits = sum(source_test(t,A,X,r,steps,truth) for r in colours(A))
        pairs.append(dict(A=A,X=X,visits=visits,colour_cases=1<<len(old),
                          sources=[truth[j].bit_length()-1 for j in (2,9)]))
    return pairs


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    complete, physical = [], []
    for n in range(7,12):
        t = Ring(n)
        tab = films(n)
        complete.append(limits(t,tab))
        if n < 9:
            physical.append(actual(t,tab))
    print(json.dumps(dict(rounds=complete,physical=physical,complements=dual(),
                          columns=["last new B","last new F","films","example A","example X"]),
                     indent=2,sort_keys=True))

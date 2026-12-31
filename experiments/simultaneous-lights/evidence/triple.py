"""Check pulse histories for exact and attainable preparations, without a selected target gap."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import drive
from histories import films, bits
from twelve import build
from twelve_reference import reference, offsets


def centres(n, mask):
    return sum(1<<i for i in range(n)
               if all(mask & (1<<((i+j)%n)) for j in (-1,0,1)))


def targets(n, arrival, source):
    if source not in arrival:
        return 0
    return sum(1<<x for x in arrival if (x-source)%n in (1,n-1)
               and arrival[x] == arrival[source])


def verify_layout(t):
    tab = offsets(t.n, t.rounded)
    for x,y in combinations(sorted(t.sites),2):
        assert tab[x,y] == t.base - t.strength(t.initial,x,y)
    for s,k in ((1,1),(-1,0)):
        shift = [(k+s*i)%t.n if i<t.n else i for i in range(t.d+1)]
        q = t.initial.loads
        assert all(q[i][j] == q[shift[i]][shift[j]]
                   for i,j in combinations(range(t.d+1),2))


def compare(ideal, grid, first, second, p, q, start, count, minima):
    d = ideal.d
    lower = min(ideal.t/2,ideal.w-ideal.t)
    tol = F(d,2*ideal.grid)
    assert tol < lower and ideal.scale == grid.scale
    denominator = d*ideal.scale
    for i, (x,y) in enumerate(zip((p,)+tuple(first), (q,)+tuple(second)),start):
        assert x.pulses == y.pulses
        if i == start + len(first):
            break
        for node in ideal.contacts[i-1][1]:
            j = ideal.ix[node]
            di, dg = drive(x,j), drive(y,j)
            assert abs(di-dg) <= tol*denominator, (i,node,di,dg)
            assert (di > 0) == (dg > 0)
            count['drives'] += 1
            if not di:
                assert not dg and (i == 22 or not (x.pulses & ~(1<<j)))
                count['ties'] += 1
            else:
                assert abs(di) >= lower*denominator, (i,node,di,lower)
                minima[i] = min(minima.get(i,abs(di)),abs(di))
        count['paired_states'] += 1


def before(t, a, b, prefix, count):
    mask = (1<<t.n)-1
    x, y = centres(t.n,a), centres(t.n,b)
    overlap = (a & b).bit_count() >= 2
    for k, expected in ((4,a^mask),(6,b^mask),(8,a),(9,x),(12,a^mask),
                        (14,b),(15,y),(18,b^mask)):
        assert t.visible(prefix[k-1]) == expected
    assert t.lit(prefix[9],'p') == bool(x)
    assert t.lit(prefix[15],'q') == bool(y)
    assert t.lit(prefix[18],'a') == overlap
    assert t.active(prefix[20]) == {name for name, bit in zip('pqa',(x,y,overlap)) if not bit}
    mode = 'M' if not (y and overlap) else ('N' if not x else 'both')
    assert t.active(prefix[21]) == ({'c'} if mode=='both' else {'c',mode})
    count[mode] += 1
    assert all(sum(prefix[21].loads[i])-sum(t.initial.loads[i]) == 4*t.scale
               for i in range(t.n))
    return mode


def replay_other(t, states, a, b, source, count):
    trial = reference(t.n,t.rounded,a,b,source)
    assert len(trial) == 28
    for i, (active, amounts) in enumerate(trial):
        prior = t.initial if not i else states[i-1]
        assert t.active(states[i]) == active
        assert amounts == {node: t.amount(prior,node) for node in t.contacts[i][1]}
    count['independent_streams'] += 1


def sample(n):
    for first, last in [([n-1,0,3],[0,1,2]), ([n-1,2,3],[0,1,2]),
                        ([n-1,0,1],[0,1,2]), ([n-1,1,2],[0,2,1]),
                        ([1,7,n-2],[0,8,n-1])]:
        assert all((i-j)%n in (1,n-1) for i,j in zip(first,last))
        yield bits(first),bits(last),{j:1 if (j-i)%n==1 else -1 for i,j in zip(first,last)}


def survey(n):
    a0,b0 = build(n),build(n,True)
    verify_layout(a0)
    verify_layout(b0)
    counts = Counter()
    minima = {}
    for a, b, arrivals in (films(n,3) if n <= 11 else sample(n)):
        f,g = a0.sequence(a0.initial,a0.prefix(a,b)),b0.sequence(b0.initial,b0.prefix(a,b))
        compare(a0,b0,f,g,a0.initial,b0.initial,1,counts,minima)
        mode = before(a0,a,b,f,counts)
        counts['films'] += 1
        for s in ((None,*range(n)) if n <= 11 else (None,0,1,2,3,7,n-1)):
            y,z = a0.sequence(f[-1],a0.suffix(s)),b0.sequence(g[-1],b0.suffix(s))
            compare(a0,b0,y,z,f[-1],g[-1],23,counts,minima)
            valid = s in arrivals
            assert a0.lit(y[1],'h') == valid
            assert a0.visible(y[2]) == (1<<s if valid else 0)
            assert (a0.active(y[2])-set(a0.V)) == (set(mode) if mode != 'both' else set())
            assert a0.visible(y[-1]) == targets(n,arrivals,s)
            if n==7:
                replay_other(a0,f+y,a,b,s,counts)
                replay_other(b0,g+z,a,b,s,counts)
            counts['choices'] += 1
    return dict(n=n, exhaustive=n<=11, counts=counts,
                smallest={i:str(F(v,a0.scale*a0.d)) for i,v in minima.items()})


if __name__ == '__main__':
    print(json.dumps([survey(n) for n in (7,8,9,10,11,37,113)],indent=2,sort_keys=True))

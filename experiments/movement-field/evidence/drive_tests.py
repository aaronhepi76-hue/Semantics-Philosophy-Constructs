"""Check the predictions on complete histories of the field with eight helpers."""
from pathlib import Path
import sys
import json
from collections import Counter
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from alternate import helpers, prepared, run
from ring import F as Q, on, load, signal, drive, scale, films
from around import relabel


def base(n):
    A,B,C,R,F,Y,W,Z = helpers(n)
    s = prepared(n)
    D = n+7
    unit = scale(n+8)
    assert tuple(sum(s.loads[i]) for i in (A,B,Y)) == (2*n*unit,(n+2)*unit,2*D*unit)
    assert not on(s) and not load(s,A,B)
    for i in range(n):
        for j in range(n):
            if i != j:
                assert load(s,i,j) == (Q(1,2) if (i-j)%n in (1,n-1) else 1)
        assert sum(s.loads[i]) == D*unit
        assert tuple(load(s,i,j) for j in helpers(n)) == (Q(4,3),1,Q(2,3),0,Q(11,3),1,1,Q(1,3))
    for offset in range(n):
        for sign in (-1,1):
            perm = tuple((offset+sign*i)%n for i in range(n))+helpers(n)
            assert relabel(s,perm) == s


@lru_cache(None)
def integer_weight(value, unit):
    scaled = value*unit
    assert scaled.denominator == 1
    return int(scaled)


def matched(n,film,cue,history,stages):
    unit = scale(n+8)
    for (name,s),(p,q) in zip(history.items(),stages,strict=True):
        assert tuple(sorted(p)) == on(s), (n,film,cue,name)
        assert tuple(tuple(integer_weight(v,unit) for v in row) for row in q) == s.loads, (
            n,film,cue,name)


def fixed(n,film,cue,h):
    A,B,C,R,F,Y,W,Z = helpers(n)
    D = n+7
    q = scale(n+8)
    unit = D*q
    before = h['base']
    sites = set(range(n))
    marks = set(film[::2] if cue=='B' else film[1::2])
    seeds = set(film)-marks
    assert on(h['start']) == ((B,) if cue=='B' else (A,))
    for t,i in enumerate(film,1):
        assert on(h[f'f{t}']) == (i,A if i in marks else B)
    assert not on(h['clear']) and on(h['launch']) == (A,C)

    # Check the entire visual drive on every propagation step in integer units.
    edges = {i:{(i-1)%n,(i+1)%n} for i in sites}
    prev = h['launch']
    visited = set()
    for r in range(1,n):
        s = h[f'wave{r}']
        vs = set(on(prev)) & sites
        expected = seeds if r==1 else set().union(*(edges[i] for i in vs))-marks-visited
        assert set(on(s)) == expected | {A,B}
        assert len(expected) <= 2
        for i in sites:
            row = prev.loads[i]
            delta = sum(row)-unit
            ha = row[A]-before.loads[i][A]
            if r == 1:
                predicted = 2*delta-D*ha
            else:
                sources = vs-{i}
                extra = sum(row[j]-before.loads[i][j] for j in sources)
                hb = row[B]-before.loads[i][B]
                near = len(edges[i]&sources)
                predicted = (-unit//3 + near*(unit//2) +
                             (len(sources)+2)*delta - D*(ha+hb+extra))
            assert drive(prev,i) == predicted
        visited.update(expected)
        prev = s
    missing = sites-marks-visited
    N = not any(edges[i]&marks for i in marks)
    G = bool(missing)
    assert on(h['AR']) == (A,R)
    assert set(on(h['P'])) == (sites-marks) | {B,C,F,Y,W,Z}
    assert set(on(h['apart'])) == (marks if N else set())
    assert on(h['N']) == ((Y,Z) if N else (Z,))
    assert on(h['ABZ']) == (A,B,Z)
    assert set(on(h['gap'])) == missing
    assert on(h['G']) == ((Y,W) if G else (W,))
    assert not on(h['pause']) and on(h['W']) == (W,)

    for i in sites:
        row = prev.loads[i]
        delta = sum(row)-unit
        ha = row[A]-before.loads[i][A]
        hb = row[B]-before.loads[i][B]
        near = len(edges[i]-marks)
        assert drive(h['AR'],i) == 2*unit//3 + 2*delta - D*ha
        if i in marks:
            assert drive(h['P'],i) == -5*unit//3 + near*(unit//2) + unit - 3*q
            assert drive(h['ABZ'],i) <= unit//3 + 6*q - unit < 0
        else:
            cap = -5*unit//3 + unit + (delta+q)*(D-4) - unit - D*hb
            assert drive(h['P'],i) <= cap < 0
            assert drive(h['ABZ'],i) == (unit//3+3*(delta+q)-D*(ha+hb)-2*unit//(D-4))
    p = Q(1,D-4)
    assert load(h['pause'],Y,Z)-load(before,Y,Z) == p + int(N)
    assert load(h['pause'],Y,W)-load(before,Y,W) == p + int(G)
    assert signal(h['W'],Y) == Q(1+N+G,D)-p-G
    a,b,c,d = film
    same = (b-a)%n == (d-c)%n
    assert same == (N and not G)
    assert on(h['last']) == ((F,Y) if same else (F,))
    assert load(h['last'],Y,F)-load(h['W'],Y,F) == same
    return str(int(N))+str(int(G))


def inspect(n,stages=None):
    base(n)
    *_,Y,W,Z = helpers(n)
    count = 0
    equal_pulse_changed_sum = 0
    seqs = states = 0
    tallies = [Counter(),Counter()]
    tables = [Counter(),Counter()]
    yrows = [set(),set()]
    for film in films(n):
        pair = []
        for k,cue in enumerate(('B','A')):
            h = run(n,film,cue)
            if stages is not None:
                matched(n,film,cue,h,stages(n,film,cue))
                states += len(h)
            tallies[k][fixed(n,film,cue,h)] += 1
            tables[k][h['clear']] += 1
            yrows[k].add(h['last'].loads[Y])
            pair.append(h['last'])
            seqs += 1
        u,v = pair
        assert on(u) == on(v)
        assert u.loads[Y] != v.loads[Y]
        equal_pulse_changed_sum += sum(u.loads[Y]) != sum(v.loads[Y])
        count += 1
    assert count == 4*n*(n-3)
    assert equal_pulse_changed_sum == 4*n
    assert tables[0] == tables[1] and set(tables[0].values()) == {2}
    assert yrows[0] == yrows[1] and len(yrows[0]) == n*(n-2)
    assert tallies[0] == tallies[1]
    return dict(n=n,films=count,both_cues=seqs,states_compared=states,
                cleared_per_cue=len(tables[0]),final_Y_rows_per_cue=len(yrows[0]),
                classes_per_cue=dict(sorted(tallies[0].items())),
                changed_Y_sum=equal_pulse_changed_sum,changed_Y_row=count)


if __name__ == '__main__':
    from separate import stages
    print(json.dumps([inspect(n,stages) for n in range(5,13)],indent=2))

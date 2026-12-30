"""Check all ordinary states against an independent construction."""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ring import F, films, sites, signal, load, ordinary, prepare, on, scale, State
from physical import stages


def relabel(s, perm):
    return State(sum(((s.pulses >> i) & 1) << k for k, i in enumerate(perm)),
                 tuple(tuple(s.loads[i][j] for j in perm) for i in perm))


def baseline(n):
    D = n+4
    m = D//2-1
    w = F(m,D-1)
    s = prepare(n)
    f = prepare(n,True)
    assert s.pulses == f.pulses == 0
    assert list(map(sum, s.loads)) == list(map(sum, f.loads))
    for i in range(n):
        assert sum(s.loads[i]) == (D+m) * scale(n+5)
        assert tuple(load(s,i,j) for j in sites(n)) == (
            F(3,2)+w, F(3,2), F(1,2)+w, F(7,2)+w, w)
        for j in range(n):
            if i != j:
                assert load(s,i,j) == w + ((j-i) % n not in (1,n-1))
                assert load(f,i,j) == w + F(n-3,n-1)
    for offset in range(n):
        for sign in (-1,1):
            perm = tuple((offset+sign*i)%n for i in range(n))+sites(n)
            assert relabel(s,perm) == s and relabel(f,perm) == f
    return w


def visits(t):
    return tuple(i for k,s in t.items() if k.startswith('visit')
                 for i in on(s) if i < len(s.loads)-5)


def outcome(n,t,same):
    H, B, C, L, Y = sites(n)
    assert on(t['relay']) == ((C,) if same else ())
    assert on(t['store']) == ((L,Y) if same else (L,))
    assert not on(t['pause']) and on(t['recall']) == (L,)
    assert on(t['use']) == ((H,) if same else (H,Y))
    assert load(t['use'],L,Y)-load(t['relay'],L,Y) == int(same)
    assert load(t['use'],H,Y)-load(t['relay'],H,Y) == int(not same)


def single(n, film, t, w, mode):
    a,b,c,d = film
    H,B,C,L,Y = sites(n)
    D = n+4
    step = 1 if (b-a)%n == 1 else -1
    end = ((d-a)*step) % n
    same = (b-a)%n == (d-c)%n
    route = tuple((a+step*r)%n for r in range(1,end))
    assert (c in route) == same
    if mode == 'flat':
        same = n <= 6
        route = (b,c) if same else (b,)
        assert signal(t['visit1'],c) == F(1,2)-F(n-3,n-1)+2*(1-w)/D
    elif mode == 'omit':
        same = True
        route = tuple((a+step*r)%n for r in range(1,n))
    assert on(t['picture1']) == (a,H) and on(t['picture2']) == (b,B)
    assert on(t['picture3']) == (c,C)
    assert on(t['picture4']) == ((d,) if mode == 'omit' else (d,H))
    assert not on(t['cleared']) and on(t['launch']) == (H,C)
    for r in range(1,n):
        assert on(t[f'visit{r}']) == ((route[r-1],H) if r<=len(route) else (H,))
    assert not on(t['rest']) and on(t['cue']) == (B,)
    assert on(t['read']) == ((c,) if same else ())
    outcome(n,t,same)
    if mode == 'standard':
        assert signal(t['launch'],b) == 2*(1-w)/D
        assert signal(t['relay'],Y) == ((1-w)/D if same else 0)
        assert signal(t['recall'],Y) == (1-w)/D - int(same)*F(D-1,D)
        assert signal(t['cue'],c) == F(1+int(same)+D//2-1,D) - F(1,2)
        if same:
            assert signal(t['read'],C) == (n+2-F(D,2)-w)/D
    return same


def compare(n):
    H,B,C,L,Y = sites(n)
    w = baseline(n)
    cut,cleared,noticed,labelled = set(),set(),set(),set()
    result = dict(n=n,w=str(w),compared=0)
    from functools import lru_cache

    @lru_cache(None)
    def units(row):
        values = tuple(x*scale(n+5) for x in row)
        assert all(x.denominator == 1 for x in values)
        return tuple(map(int,values))

    for mode in ('standard','flat','omit'):
        count = gains = 0
        for film in films(n):
            flat,omit = mode == 'flat', mode == 'omit'
            t = ordinary(n,film,flat,omit)
            rebuilt = stages(n,film,flat,omit)
            for (name,s),(p,q) in zip(t.items(),rebuilt,strict=True):
                assert tuple(sorted(p)) == on(s), (n,mode,film,name)
                assert tuple(map(units,q)) == s.loads, (n,mode,film,name)
                result['compared'] += 1
            same = single(n,film,t,w,mode)
            gains += same
            if mode == 'standard':
                u = t['picture2']
                cut.add(u)
                cleared.add(t['cleared'])
                noticed.add(tuple((i in on(u),sum(u.loads[i]),signal(u,i))
                                  for i in sites(n)))
                labelled.add((u.loads[H],u.pulses))
            elif mode == 'flat':
                result['flat_drive'] = str(signal(t['visit1'],film[2]))
            count += 1
        assert count == 4*n*(n-3)
        result[mode] = dict(films=count,YL=gains,YH=count-gains)
    assert len(cut) == len(labelled) == 2*n and len(noticed) == 1
    assert len(cleared) == 4*n*(n-3)
    result.update(cleared_tables=len(cleared),first_step_states=len(cut),
                  helper_summaries=len(noticed),H_row_and_pulses=len(labelled))
    return result


if __name__ == '__main__':
    print(json.dumps([compare(n) for n in range(5,13)],indent=2))

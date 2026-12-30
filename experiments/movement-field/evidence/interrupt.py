"""Intervene only on copies. The ordinary receiver is ring.contact / field.step."""
from pathlib import Path
from collections import Counter
from itertools import permutations
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ring import (on, load, F, follow, change, sites, films, ordinary, expose,
                  pictures, signal, State)
from around import outcome, visits


def move(s, src, dest, link):
    return change(s,(src,link,-1),(dest,link,1))


def subset(t,start):
    names = list(t)
    return {k:t[k] for k in names[names.index(start):]}


def resume(n,t,at,miss=None,edit=None):
    prev = list(t)[list(t).index(at)-1]
    return dict(follow(n,t[prev],start=at,miss=miss,edit=edit))


def paths(n,film,t,total):
    H,B,C,L,Y = sites(n)
    a,b,c,d = film
    path = visits(t)
    if c in path:
        assert path[-1] == c
        for r,(j,p) in enumerate(zip(path,path[1:]),2):
            at = f'visit{r}'
            stopped = resume(n,t,at,miss=(at,j,p))
            assert not visits(stopped) and not on(stopped['read'])
            outcome(n,stopped,False)
            assert resume(n,t,at,miss=(at,j,a)) == subset(t,at)
            total['cuts_on_path'] += 1
            total['controls_at_a'] += 1
            total['unlit_senders'] += j not in film
        return
    # Opposition. This is the first attempt to reach the fourth flash.
    r = len(path)
    at = f'visit{r+1}'
    old = t[f'visit{r}']
    j = path[-1]
    D = n+4
    w = F(D//2-1,D-1)
    assert on(old) == (j,H)
    assert signal(old,d) == -F(1,2)+2*(1-w)/D < 0
    assert signal(State(1 << j,old.loads),d) == 1+(1-w)/D > 0
    released = resume(n,t,at,miss=(at,H,d))
    spared = resume(n,t,at,miss=(at,j,d))
    assert spared == subset(t,at)
    redirected = resume(n,t,at,edit=(at,(d,H,-1),(d,L,1)))
    for h in (released,redirected):
        assert visits(h)[:2] == (d,c)
        assert on(h['read']) == tuple(sorted((c,d)))
        outcome(n,h,True)
    assert all(on(released[k])==on(redirected[k]) for k in released)
    total['inhibition_lifted'] += 1
    total['controls_at_d'] += 1
    total['stored_H_unit_redirected'] += 1


def check(n):
    total = Counter()
    H,B,C,L,Y = sites(n)
    histories = {f:ordinary(n,f) for f in films(n)}
    for film,t in histories.items():
        a,b,c,d = film
        same = (b-a)%n == (d-c)%n
        reversed_first = histories[b,a,c,d]
        switched = move(move(t['cleared'],a,b,H),b,a,B)
        assert switched == reversed_first['cleared']
        assert list(map(sum,switched.loads)) == list(map(sum,t['cleared'].loads))
        assert dict(follow(n,switched)) == subset(reversed_first,'launch')
        total['reversals'] += 1
        for ordering in permutations(pictures(n,film)):
            assert dict(expose(n,ordering))['cleared'] == t['cleared']
            total['whole_pair_orders'] += 1
        short = dict(expose(n,pictures(n,film)[:3]))['cleared']
        assert short == dict(expose(n,pictures(n,film,True)))['cleared']
        total['erased_fourth'] += 1

        other_c = (2*d-c)%n
        if (a,b,other_c,d) in histories:
            alt = histories[a,b,other_c,d]
            assert visits(t) == visits(alt)
            z = move(t['rest'],c,other_c,C)
            assert z == alt['rest']
            assert dict(follow(n,z,start='cue')) == subset(alt,'cue')
            assert on(t['use']) != on(alt['use'])
            total['same_path_transfers'] += 1

        paths(n,film,t,total)
        blocked = resume(n,t,'store',miss=('store',C,Y))
        assert on(blocked['store']) == (L,)
        assert on(blocked['use']) == (H,Y)
        assert (blocked != subset(t,'store')) == same
        total['relay_arrivals_removed' if same else 'no_relay_control'] += 1

        delta = load(reversed_first['pause'],Y,L)-load(t['pause'],Y,L)
        assert delta == (-1 if same else 1)
        z = change(t['pause'],(Y,L,delta))
        v = dict(follow(n,z,start='recall'))
        assert on(v['use']) == on(reversed_first['use'])
        assert signal(v['recall'],Y) == signal(reversed_first['recall'],Y)
        assert load(v['use'],Y,H)-load(z,Y,H) == int(same)
        total['late_transfers'] += 1

        # Faults introduced after the ordinary film, outside the receiver.
        loose = dict(follow(n,t['cleared'],ties=True))
        total['tie_fault_read_changes'] += on(loose['read']) != on(t['read'])
        total['tie_fault_final_changes'] += on(loose['use']) != on(t['use'])
        total['films'] += 1
    assert total['same_path_transfers'] == 4*n*(n-4)
    return dict(n=n, **total)


if __name__ == '__main__':
    print(json.dumps([check(n) for n in range(5,13)],indent=2))

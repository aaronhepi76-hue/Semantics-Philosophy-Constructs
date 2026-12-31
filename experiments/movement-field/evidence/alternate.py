"""A second schedule for the same field, from blank with no exposed turn labels."""
from functools import lru_cache
from itertools import combinations
from ring import on, contact
from field import blank, drive, State


def helpers(n):
    return tuple(range(n,n+8))


def groups(n):
    A,B,C,R,F,Y,W,Z = helpers(n)
    D = n+7
    for i,j in combinations(range(n),2):
        yield (i,j,F) if j-i in (1,n-1) else (i,j)
    for i in range(n):
        for j in (A,B,Y,W,F,F):
            yield i,j
        yield i,A,C,F
        yield i,C,Z,F
    for _ in range(2):
        yield Y,W
        yield B,R
    for _ in range(2*D-n-2):
        yield Y,F


@lru_cache(None)
def prepared(n,shift=False):
    s = blank(n+8)
    for group in groups(n):
        s = contact(s,group)
    if shift:
        s = contact(s,range(n+8))
    return contact(s)


def after(n):
    """Film-independent contacts."""
    A,B,C,R,F,Y,W,Z = helpers(n)
    yield 'clear', (), ()
    yield 'launch', (A,C), ()
    for t in range(1,n):
        yield f'wave{t}', (A,B), range(n)
    yield 'AR', (A,R), ()
    yield 'P', (B,C,F,Y,W,Z), range(n)
    yield 'apart', (), range(n)
    yield 'N', (Z,), (Y,)
    yield 'ABZ', (A,B,Z), ()
    yield 'gap', (), range(n)
    yield 'G', (W,), (Y,)
    yield 'pause', (), ()
    yield 'W', (W,), ()
    yield 'last', (F,), (Y,)


def frames(n,film,cue,force):
    A,B = helpers(n)[:2]
    pair = {'A':(A,), 'B':(B,), None:()}
    yield 'start',pair[cue],()
    for k,x in enumerate(film):
        high = () if x is None else (x,)
        if force is None:
            yield f'f{k+1}',high,(A,B)
        else:
            yield f'f{k+1}',high+pair[force[k]],()


def altered(s,high,mid,mod):
    """For external controls only. The ordinary coactivity update is unaltered."""
    action,*args = mod
    if action == 'miss':
        return contact(s,high,mid,missed=tuple(args))
    if action in ('high','low','tie'):
        i, = args
        assert i in mid and (action != 'tie' or drive(s,i) == 0)
        return contact(s,tuple(high)+(() if action=='low' else (i,)),
                       tuple(j for j in mid if j != i))
    assert action == 'ignore_zero'
    fired = list(high)
    for i in mid:
        counted = sum(1 << j for j in on(s) if s.loads[i][j])
        if drive(State(counted,s.loads),i) > 0:
            fired.append(i)
    return contact(s,fired)


def advance(s,schedule,mods=None):
    for name,high,mid in schedule:
        op = mods.get(name,mods.get('*')) if mods else None
        s = altered(s,high,mid,op) if op else contact(s,high,mid)
        yield name,s


def run(n,film,cue='B',force=None,shift=False,mods=None):
    state = prepared(n,shift)
    h = dict(base=state, **dict(advance(state,frames(n,film,cue,force),mods)))
    h.update(advance(h[f'f{len(film)}'],after(n),mods))
    return h

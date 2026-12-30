"""The field receives only intensities. Helpers follow the ring in H B C L Y order."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from field import blank, State, scale, step, drive


def sites(n):
    return tuple(range(n, n+5))


def on(state):
    return tuple(i for i in range(len(state.loads)) if state.pulses >> i & 1)


def load(state, i, j):
    return F(state.loads[i][j], scale(len(state.loads)))


def signal(state, i):
    size = len(state.loads)
    return F(drive(state, i), (size - 1) * scale(size))


def change(state, *edits):
    """Examiner's symmetric exchanges. Deltas are in original link units."""
    row = [list(r) for r in state.loads]
    for i, j, diff in edits:
        v = F(diff) * scale(len(row))
        assert i != j and v.denominator == 1
        row[i][j] += v.numerator
        row[j][i] += v.numerator
        assert row[i][j] >= 0
    return State(state.pulses, tuple(tuple(r) for r in row))


def contact(state, high=(), mid=(), missed=None, ties=False):
    """Withhold a sender from both terms at one receiver. Other arrivals stand.

    All load updates use ordinary field.step. 'ties' changes the rule for a
    deliberate negative control.
    """
    x = [-1] * len(state.loads)
    for i in high:
        assert x[i] == -1
        x[i] = 1
    for i in mid:
        assert x[i] == -1
        x[i] = 0
    if missed is not None:
        src, dst = missed
        assert x[dst] == 0 and src != dst
        local = State(state.pulses & ~(1 << src), state.loads)
        x[dst] = 1 if drive(local, dst) > 0 else -1
    if ties:
        assert missed is None
        for i in mid:
            if drive(state, i) == 0:
                x[i] = 1
    return step(state, x)


def exposures(n, flat):
    H, B, C, L, Y = sites(n)
    D = n + 4
    if flat:
        for _ in range(n-3):
            yield tuple(range(n))
    else:
        for i, j in combinations(range(n), 2):
            if j-i not in (1, n-1):
                yield i, j
    for i in range(n):
        yield i, H, C
        yield i, B, L
        yield i, H
        yield i, B
        for _ in range(3):
            yield i, L
    for _ in range(D):
        yield H, C
    yield Y, H
    for _ in range(D//2 - 1):
        yield tuple(i for i in range(n+5) if i != B)
    yield ()


@lru_cache(None)
def prepare(n, flat=False):
    state = blank(n+5)
    for group in exposures(n, flat):
        state = contact(state, group)
    return state


def pictures(n, film, omit=False):
    H, B, C, L, Y = sites(n)
    a, b, c, d = film
    return ((a,H), (b,B), (c,C), (d,) if omit else (d,H))


def onward(n):
    """All remaining contacts are fixed for a given size."""
    H, B, C, L, Y = sites(n)
    yield 'launch', (H,C), ()
    for r in range(1,n):
        yield f'visit{r}', (H,), range(n)
    yield 'rest', (), ()
    yield 'cue', (B,), ()
    yield 'read', (), range(n)
    yield 'relay', (), (C,)
    yield 'store', (L,), (Y,)
    yield 'pause', (), ()
    yield 'recall', (L,), ()
    yield 'use', (H,), (Y,)


def follow(n, state, start='launch', edit=None, miss=None, ties=False):
    """Continue from just before start. Interventions affect one step each."""
    active = False
    for label, high, mid in onward(n):
        if start == label:
            active = True
        if not active:
            continue
        if edit and label == edit[0]:
            state = change(state, *edit[1:])
        gap = miss[1:] if miss and miss[0] == label else None
        state = contact(state, high, mid, missed=gap, ties=ties)
        yield label, state
    assert active


def expose(n, pairs, flat=False):
    state = prepare(n, flat)
    yield 'prepared', state
    for t, p in enumerate(pairs,1):
        state = contact(state, p)
        yield f'picture{t}', state
    yield 'cleared', contact(state)


def ordinary(n, film, flat=False, omit=False):
    history = dict(expose(n,pictures(n,film,omit),flat))
    history.update(follow(n,history['cleared']))
    return history


def films(n):
    """Examiner only. No sign or derived movement enters the field."""
    for i in range(n):
        for sign in (1,-1):
            j = (i + sign) % n
            for k in range(n):
                for step2 in (1,-1):
                    film = (i, j, k, (k + step2) % n)
                    if len(set(film)) == 4:
                        yield film

"""Unit circuits and periodic singleton/dark films. Run with python3 -ISB.

All links are in sixths. Static contacts contain at most four sites and film
contacts at most three. Drives in the comparison are scaled by 6D.
"""

import json
from fractions import Fraction
from itertools import combinations, cycle, islice, permutations

A, B, C, R, F, Y, W, Z = range(8)


def prepare(n):
    """Force the static sets on a full blank table and check both entire rows."""
    d = n + 7
    q = [[0] * (d + 1) for _ in range(d + 1)]

    def force(*group):
        for i, j in permutations(group, 2):
            q[i][j] += 6 // (len(group) - 1)

    visual = range(8, d + 1)
    for i, j in combinations(visual, 2):
        if j - i in (1, n - 1):
            force(i, j, F)
        else:
            force(i, j)
    for i in visual:
        for h in (A, B, Y, W, F, F):
            force(i, h)
        force(i, A, C, F)
        force(i, C, Z, F)
    for _ in range(2):
        force(Y, W)
        force(B, R)
    for _ in range(2 * d - n - 2):
        force(Y, F)

    assert q[A] == [0, 0, 2*n, 0, 2*n, 0, 0, 0] + [8] * n
    assert q[B] == [0, 0, 0, 12, 0, 0, 0, 0] + [6] * n
    assert sum(q[Y]) == 12 * d
    for i in visual:
        assert q[i][:8] == [8, 6, 4, 0, 22, 6, 6, 2] and sum(q[i]) == 6 * d
    return q[:2]


def play(start, cue, film):
    """Only A and B are intermediate. All other outputs are fixed by the film.

    The two full rows and old pulses determine both drives and hence every
    new pulse. Restricting the ordinary update to those rows commutes with
    dropping every other row, even on a failure. Clear and cue change no link.
    """
    rows = [row.copy() for row in start]
    d = len(rows[A]) - 1
    previous = (cue,)
    for x in film:
        drives = []
        for h, row in enumerate(rows):
            total = sum(row)
            drives.append(sum(total - d * row[j] for j in previous if j != h))
        helpers = tuple(h for h in (A, B) if drives[h] > 0)
        previous = helpers if x is None else helpers + (8 + x,)
        for i, j in permutations(previous, 2):
            if i in (A, B):
                rows[i][j] += 6 // (len(previous) - 1)
        yield helpers, drives


def criterion(n, cue, word):
    """Return the conditional phases and the mathematically first lost picture.

    With surviving alternation every lit pair adds 1 to its helper's row
    and its link to x. A dark singleton adds nothing. At a fixed phase of
    the even period, each drive is affine in completed periods. Intersect
    self <= 0 and partner > 0 over nonnegative integer period numbers.
    Taking the earliest violated condition is valid by induction up to it.
    """
    d = n + 7
    period = word * (2 if len(word) % 2 else 1)
    a, b = [0, 0], [[0] * n for _ in (A, B)]
    loads = [2*n, n+2]
    initial = []
    for t, x in enumerate(period, 1):
        h = (t + cue) % 2
        g = 1 - h
        if x is None:
            s, o = 0, 6 * (loads[g] + a[g])
        else:
            a[h] += 1
            b[h][x] += 1
            s = [4*n-56, -30][h] + 6 * (a[h] - d * b[h][x])
            o = [16*n-56, 6*n-18][g] + 6 * (2*a[g] - d * b[g][x])
        initial.append((h, x, s, o))

    phases, losses = [], []
    for t, (h, x, s, o) in enumerate(initial, 2):  # response to the preceding picture
        g = 1 - h
        if x is None:
            ds, do = 0, 6 * a[g]
        else:
            ds = 6 * (a[h] - d * b[h][x])
            do = 6 * (2*a[g] - d * b[g][x])
        phases.append((h, s, o, ds, do))
        if s > 0 or o <= 0:
            losses.append(t)
        else:
            if ds > 0:
                losses.append(t + len(period) * (1 + (-s) // ds))
            if do < 0:
                losses.append(t + len(period) * (1 + (o-1) // (-do)))
    return phases, min(losses, default=None)


def replay(start, cue, word, phases, loss, periods=16):
    """Fixed input, independent of predicted signs. Compare through first loss."""
    limit = periods * len(phases) + 1  # includes final exit
    n = len(start[A]) - 8
    for t, (helpers, drives) in enumerate(play(start, cue, islice(cycle(word), limit)), 1):
        wanted = (t + cue) % 2
        expected = [0, 0]
        if t == 1:
            expected[wanted] = 6 * (2*n if wanted == A else n+2)
        else:
            k, j = divmod(t-2, len(phases))
            h, s, o, ds, do = phases[j]
            expected[h], expected[1-h] = s + k*ds, o + k*do
        assert drives == expected, (n, cue, t, drives, expected)
        if helpers != (wanted,):
            assert t == loss, (n, cue, t, loss)
            return t, [t, ''.join('AB'[h] for h in helpers) or 'none',
                       *(str(Fraction(v, 6)) for v in drives)]
    assert loss is None, (n, cue, loss, limit)
    return limit, None


def circuit_bounds(n, phases):
    """Check the proposed extrema even on conditional phases past a loss."""
    for h in (A, B):
        own = [s for i, s, _, _, _ in phases if i == h]
        other = [o for i, _, o, _, _ in phases if i != h]
        if n % 2:
            assert max(own) == (4*n-98, -72)[h]
            assert min(other) == (16*n-92, 6*(n-9))[h]
        else:
            assert max(own) == (n-98, -3*n-72)[h]
            assert min(other) > 0
    slopes = {p[3:] for p in phases}
    assert slopes == {(-42, 6*(n-7)) if n % 2 else (-3*n-42, 6*n)}


def main():
    if not __debug__:
        raise SystemExit('Run without -O')
    losses = {'A': {}, 'B': {}}
    contacts = {'circuits': 0, 'short': 0, 'shared': 0, 'self': 0}
    shared, rare = [], []
    for n in range(5, 103):
        start = prepare(n)
        word = tuple(range(n))
        for cue in (A, B):
            phases, loss = criterion(n, cue, word)
            circuit_bounds(n, phases)
            assert (loss is None) == (11 <= n <= 23 if n % 2 else 6 <= n <= 98)
            count, failure = replay(start, cue, word, phases, loss)
            contacts['circuits'] += count
            if failure:
                losses['AB'[cue]][n] = failure

        short = {'.': None, '01': None, '0.': None, '0.1.2.': None,
                 '0': 3 if n <= 8 else 4, '0112': 4, '01.': 5 if n <= 8 else 6}
        for name, first in short.items():
            word = tuple(None if x == '.' else int(x) for x in name)
            phases, loss = criterion(n, B, word)
            assert loss == first, (n, name, loss, first)
            contacts['short'] += replay(start, B, word, phases, loss)[0]

        # 0 occurs with both helpers. Inserting a pair of darks adds no visits.
        for size, r, darks, first in [(9, 4, 0, 12), (25, 14, 0, 332),
                                      (102, 53, 0, 10694), (102, 53, 2, 10892),
                                      (102, 54, 0, None)]:
            if n != size:
                continue
            word = (0, 0) + (2, 1) * r + (None,) * darks
            phases, loss = criterion(n, B, word)
            assert loss == first, (n, r, darks, loss, first)
            count, failure = replay(start, B, word, phases, loss, 100)
            contacts['shared'] += count
            shared.append(dict(n=n, pairs=r, darks=darks, checked=count, loss=failure))

        # At site 2, A's self expression increases by (r + 1) - D per period.
        if n == 5:
            for r, first in [(11, None), (12, 182)]:
                word = (0, 1) * r + (2, 1)
                phases, loss = criterion(n, B, word)
                assert loss == first
                count, failure = replay(start, B, word, phases, loss)
                contacts['self'] += count
                rare.append(dict(pairs=r, checked=count, loss=failure))

    print(json.dumps({
        'range': '5 through 102, static coactivities checked at every size',
        'loss_record': ['picture', 'helpers', 'D times A drive', 'D times B drive'],
        'finite_replay': '16 parity-preserving periods plus exit, 100 for shared, stop at first loss',
        'pictures_checked': contacts,
        'circuit_criterion': 'both cues, indefinite at even 6..98 and odd 11..23 only',
        'circuit_losses_by_cue_and_size': losses,
        'short_B_by_criterion': {
            'indefinite': ['.', '01', '0.', '0.1.2.'],
            'first_loss_n5_to_8_then_n9_up': {'0': [3, 4], '0112': [4, 4], '01.': [5, 6]}},
        'shared_B_00_then_21_pairs_then_darks': shared,
        'self_B_n5_01_pairs_then_21': rare
    }, indent=2))


if __name__ == '__main__':
    main()

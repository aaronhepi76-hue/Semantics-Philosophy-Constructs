"""Outside world and examiner. Only intensity tuples enter the field."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

from field import blank, scale, step, drive

DELTA = {6: F(16, 3), 8: F(7, 10)}


def sites(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]


def name(m):
    return ''.join(str(i + 1) for i in sites(m)) or '-'


def mask(digits):
    return sum(1 << (int(x) - 1) for x in digits)


def full(n):
    return (1 << n) - 1


def partitions(n):
    for part in combinations(range(1, n), n // 2 - 1):
        a = 1 + sum(1 << i for i in part)
        yield a, full(n) ^ a


def frame(n, high=0, mid=0):
    assert not (high & mid) and 0 <= high | mid <= full(n)
    return tuple(1 if high >> i & 1 else 0 if mid >> i & 1 else -1 for i in range(n))


def give(s, high=0, mid=0, law='share'):
    return step(s, frame(len(s.loads), high, mid), law)


def common(s, law='share'):
    return step(s, (0,) * len(s.loads), law)


def D(s, i):
    n = len(s.loads)
    return F(drive(s, i), scale(n) * (n - 1))


def experience(n, groups, d):
    """A completely specified multiset, in increasing order of strong mask."""
    a, b = groups
    for x in range(1 << n):
        if n == 6:
            wa = 2 + d * (1 if (a & x).bit_count() % 2 else -1)
            wb = 2 + d * (1 if (b & x).bit_count() % 2 else -1)
            reps = wa * wb
        else:
            assert n == 8
            same = (a & x) == a or (b & x) == b
            if x.bit_count() == 5:
                reps = 10 + d * (-6 if same else 1)
            elif x.bit_count() == 6:
                reps = 10 + d * (8 if same else -6)
            else:
                continue
        for _ in range(reps):
            yield x


def exposure(n, frames, law='share', monitor=None):
    s = blank(n)
    for x in frames:
        before = s
        s = give(s, high=x, law=law)
        assert s.pulses == x
        if monitor is not None:
            k = x.bit_count()
            amount = 0 if k < 2 else F(1, k - 1)
            for i, j in combinations(range(n), 2):
                actual = s.loads[i][j] - before.loads[i][j]
                assert actual == (scale(n) * amount if x >> i & x >> j & 1 else 0)
                assert s.loads[i][j] == s.loads[j][i]
                monitor[i, j, k] += actual
    return s


def prepare(n, groups, d, detailed):
    frames = list(experience(n, groups, d))
    length, support, single, both = (256, 64, 128, 64) if n == 6 else (840, 84, 560, 350)
    assert len(frames) == length and len(set(frames)) == support
    assert all(sum(x >> i & 1 for x in frames) == single for i in range(n))
    sizes = sorted(set(x.bit_count() for x in frames))
    if n == 8:
        assert Counter(x.bit_count() for x in frames) == {5: 560, 6: 280}
    monitor = Counter() if detailed else None
    base = exposure(n, frames, monitor=monitor)
    assert base.loads == exposure(n, reversed(frames)).loads
    models = {'share': base}
    for law in ('count', 'alone', 'shifted'):
        models[law] = exposure(n, frames, law)
    levels = {law: {} for law in models}
    by_size = {}
    for i, j in combinations(range(n), 2):
        kind = 'within' if any(g >> i & g >> j & 1 for g in groups) else 'cross'
        table = Counter((x >> i & 1, x >> j & 1) for x in frames)
        assert table == {(0, 0): length - 2*single + both, (1, 0): single - both,
                         (0, 1): single - both, (1, 1): both}
        counts = Counter(x.bit_count() for x in frames if x >> i & x >> j & 1)
        row = [counts[k] for k in sizes]
        assert by_size.setdefault(kind, row) == row
        if detailed:
            assert all(monitor[i, j, k] == (counts[k]*scale(n)//(k-1) if k >= 2 else 0)
                       for k in sizes)
        for law, s in models.items():
            z = F(s.loads[i][j], scale(n))
            assert levels[law].setdefault(kind, z) == z
    gaps = {law: v['cross'] - v['within'] for law, v in levels.items()}
    assert gaps == dict(share=d*DELTA[n], count=0, alone=d*(8 if n == 6 else 0),
                        shifted=d*DELTA[n])
    if n == 8:
        assert all(levels['share'][k] - levels['shifted'][k] == 70 for k in by_size)
    summary = dict(frames=length, patterns=support, singles=single, pairs=both,
                   active_totals=sizes, joint_by_total=by_size,
                   sharing_gap_terms=[str(F(a-b, k-1)) for k, a, b in
                                      zip(sizes, by_size['cross'], by_size['within']) if k >= 2],
                   loads={law: {k: str(z) for k, z in v.items()} for law, v in levels.items()})
    return models, summary

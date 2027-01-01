"""Check finite statements about past readings by tables of arbitrary functions.

This is an examiner. No process from an Ada experiment is imported or run.
Use only the standard library. Python 3.10+.
"""
from functools import lru_cache
from itertools import combinations, product
from math import comb
from collections import Counter

OPEN = '?'
ABSENT = '-'
totals = Counter()


@lru_cache(None)
def words(n, length):
    return tuple(product(range(n), repeat=length))


def powers(n, k):
    # Each possible original value is followed under one fixed function.
    for f in words(n, n):
        end = tuple(range(n))
        for _ in range(k):
            end = tuple(f[x] for x in end)
        yield end


@lru_cache(None)
def compatible(n, k):
    # List preimages directly. A candidate function must work for EVERY
    # delivered value present, including the values at other positions.
    by_output = {}
    for s in range(1, n + 1):
        for subset in combinations(range(n), s):
            by_output[frozenset(subset)] = {y: set() for y in subset}
    for end in powers(n, k):
        totals['functions_with_step_count'] += 1
        for outputs, table in by_output.items():
            if outputs.issubset(end):
                for x, y in enumerate(end):
                    if y in outputs:
                        table[y].add(x)
    # A stronger check than uniqueness. For a missing symbol m, each m
    # can serve as an alternative start of any individual delivered item.
    for subset, table in by_output.items():
        for y, candidates in table.items():
            totals['single_replies'] += 1
            assert y in candidates
            if len(subset) < n:
                assert set(range(n)) - subset <= candidates
            forced = len(subset) == n and settles(n, k)
            assert (len(candidates) == 1) == forced, (n, k, subset, y, candidates)
            table[y] = next(iter(candidates)) if len(candidates) == 1 else OPEN
    return by_output


def settles(n, k):
    return all(k % d == 0 for d in range(1, n + 1))


def same_classes(items, predictions, outcomes, label):
    # Test both directions. Equal class counts would not suffice.
    forward, backward = {}, {}
    for item in items:
        p, q = predictions(item), outcomes(item)
        assert forward.setdefault(p, q) == q, ('merged too much', label, item, p)
        assert backward.setdefault(q, p) == p, ('kept too much', label, item, p)
        totals['histories_compared'] += 1
    totals['partitions'] += 1
    return len(forward)


@lru_cache(None)
def onto(t, s):
    return sum((-1)**(s - j) * comb(s, j) * j**t for j in range(s + 1))


def basic_counts(n, k, t, h):
    if not settles(n, k):
        return (1, 1, 1)
    srange = range(max(1, n - h), min(n, t) + 1)
    dead = int(1 < n - h)
    return tuple(dead + sum(comb(n, s) * m(s) for s in srange)
                 for m in (lambda _: 1, lambda s: s, lambda s: onto(t, s)))


def departure_class(n, k, x, u, h):
    seen, last = frozenset(x), x[-1]
    if len(seen) == 1:
        return ('constant', last if u else None)
    if not settles(n, k) or n - len(seen) > u + h:
        return 'always open'
    prior = next(y for y in reversed(x) if y != last)
    if not u:
        return (seen, prior)
    if n == 2 or n - len(seen) > h + 1:
        return (seen,)
    if n - len(seen) == h + 1:
        return (seen, last)
    return (seen, last, prior)


def indices(x, gate=None):
    return [j - 1 for j in range(1, len(x))
            if x[j] != x[j-1] and (gate is None or gate[j-1])]


def compare(n, k, t, h):
    oracle = compatible(n, k)
    p, suffixes = words(n, t), words(n, h)
    name = (n, k, t, h)
    def outcome(x, z, task):
        vals = oracle[frozenset(x + z)]
        if task == 'latest':
            return vals[z[-1]]
        if task == 'first':
            return vals[x[0]]
        if task == 'any':
            return tuple(vals[v] for v in x)
        pos = indices(x)
        return vals[x[pos[-1]]] if pos else ABSENT
    for choice, task in enumerate(('latest', 'first', 'any')):
        def predicted(x):
            s = frozenset(x)
            if not settles(n, k) or len(s) + h < n:
                return ()
            return s, (None, x[0], x)[choice]
        actual = same_classes(p, predicted, lambda x: tuple(outcome(x, z, task) for z in suffixes),
                              name + (task,))
        assert actual == basic_counts(n, k, t, h)[choice]
    # Move the message earlier. u more deliveries can still change which
    # event matters. Then h deliveries can only settle the original.
    for r in range(1, t + 1):
        u = t - r
        def changes(x):
            return tuple(outcome(x + v, z, 'change') for v in words(n, u) for z in suffixes)
        actual = same_classes(words(n, r), lambda x: departure_class(n, k, x, u, h),
                              changes, name + ('change', r))
        if r == t:
            sizes = range(max(2, n - h), min(t, n) + 1)
            expected = (1 + int(t >= 2 and 2 < n - h) + sum(comb(n, s)*s for s in sizes)
                        if settles(n, k) else 1 + int(t >= 2))
            assert actual == expected, (actual, expected, name)
        if n == 2 and settles(n, k):
            assert actual == (3 if r >= 2 else 2 if u else 1)
            if r >= 2:
                cut = lambda x: outcome(x, (0,), 'change')
                joint = lambda x: (cut(x), changes(x)) if u else (cut(x), outcome(x, (0,), 'latest'), outcome(x, (1,), 'latest'))
                assert len({joint(x) for x in words(n, r)}) == 4
                if u:
                    # Stronger task. Require each intervening write signal
                    # and the final value, even with the last step known.
                    def with_writes(x):
                        for v in words(n, u):
                            w=x+v
                            yield tuple(w[i-1]!=w[i] for i in range(r,t)),cut(w)
                    assert len({tuple(with_writes(x)) for x in words(n,r)})==4


def gate_comparison(t):
    # Binary, k = 2. At each change the old value is entered only if
    # enabled. All deliveries still reach the comparison.
    look = compatible(2, 2)
    for r in range(1, t + 1):
        u = t - r
        def state(item):
            x, gate = item
            saved = ABSENT
            prev = x[0]
            for bit, y in zip(gate, x[1:]):
                if bit and y != prev:
                    saved = prev
                prev = y
            return (prev, saved) if u else saved
        def future(item):
            x, gate = item
            for v in words(2, u):
                for g in words(2, u):
                    z = x + v
                    pending = indices(z, gate + g)
                    for y in (0, 1):
                        values = look[frozenset(z + (y,))]
                        yield values[z[pending[-1]]] if pending else ABSENT
        items = product(words(2, r), words(2, r-1))
        actual = same_classes(items, state, lambda item: tuple(future(item)), ('gate', t, r))
        expected = (2 if r == 1 else 4 if r == 2 else 6) if u else (3 if t >= 2 else 1)
        assert actual == expected
    # Same final input and identical deliveries, three different entries.
    if t == 3:
        assert [next(future(((0,1,0), g))) for g in ((0,0),(1,0),(1,1))] == [ABSENT,0,1]


def receiving_success():
    # Count only the recorder. Here the order offers y with the outcome
    # of an external comparison. The receiver never compares two signals.
    for r in range(1, 8):
        attainable = set()
        for x, permissions in product(words(2, r), words(2, r-1)):
            state = ABSENT
            for j in range(1, r):
                y = x[j]
                written = permissions[j-1] and x[j-1] != y
                if written:
                    state = 1 - y
            accepted = indices(x, permissions)
            assert state == (x[accepted[-1]] if accepted else ABSENT)
            # Appending 0 with the permission off gives the very same
            # received signal (0, no success) for every earlier history.
            kept = indices(x + (0,), permissions + (0,))
            assert kept == accepted
            attainable.add(state)
            totals['external_comparisons'] += 1
        assert len(attainable) == (1 if r == 1 else 3)
    assert not indices((0, 0, 0, 0), (0, 0, 1))
    assert indices((1, 1, 1, 0), (0, 0, 1)) == [2]


if __name__ == '__main__':
    receiving_success()
    for n in range(2, 7):
        periods = {2, 3, 6, 12, 60}
        for k in sorted(periods):
            compatible(n, k)
    for n, upper in ((2, 6), (3, 5), (4, 4), (5, 3)):
        for t in range(1, upper + 1):
            for h in range(1, min(n, 3) + 1):
                for k in (1, 60):
                    compare(n, k, t, h)
    for t in range(1, 7):
        gate_comparison(t)
    print(dict(totals))
    print('Binary, three early, one late', basic_counts(2, 2, 3, 1))

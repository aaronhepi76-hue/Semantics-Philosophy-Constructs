"""Independent enumeration of hidden masks on the middle frame.

Run python3 -ISB literal.py >literal.json for the hand comparisons
and the equal-marginal witness.
For another pair run python3 -ISB literal.py XP XQ M Y [p q] with
decimal or 0x-prefixed masks, bit 4*y+x for column x and row y.
The target indices default to 0,1. Velocities have ID 3*(dy+1)+dx+1.
"""
import json
import sys
from collections import Counter
from itertools import combinations

V = tuple((dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
SITES = range(16)


def move(i, v):
    dx, dy = V[v]
    return (i % 4 + dx) % 4 + 4 * ((i // 4 + dy) % 4)


def translate(mask, v):
    return sum(1 << move(i, v) for i in SITES if mask & (1 << i))


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s - 1) & mask
    yield 0


def memberships(m):
    # Each middle light belongs to A only, B only, or both, exactly once.
    for a in subsets(m):
        if a:
            for overlap in subsets(a):
                b = (m ^ a) | overlap
                if b:
                    yield a, b


def candidates(m, x, u, v, shift):
    # Optional speedup for a supplied larger case. Once A is assigned,
    # B must supply every still-missing light at times -1 and 0.
    # Enumerate every way of adding optional members to that actual B.
    for a in subsets(m):
        if not a:
            continue
        earlier_a = shift[8-u][a]
        if earlier_a & ~x:
            continue
        required = (m ^ a) | translate(x ^ earlier_a, v)
        if required & ~m or shift[8-v][required] & ~x:
            continue
        for extra in subsets(a & ~required):
            b = required | extra
            if b and not (shift[8-v][extra] & ~x):
                yield a, b


def classification(pairs):
    if not pairs:
        return 'conflict'
    same = any(v == w for v, w in pairs)
    different = any(v != w for v, w in pairs)
    return 'either' if same and different else ('same' if same else 'different')


class Observations:
    """Record only what occurs in individual, complete mask assignments."""

    def __init__(self, m, p, q):
        self.p, self.q = p, q
        self.lists = {i: set() for i in SITES if m & (1 << i)}
        self.edges = {(i, j): set() for i in self.lists
                      for j in (move(i, 5), move(i, 7)) if j in self.lists}
        self.histories = Counter()
        self.overlaps = Counter()
        self.witness = {}

    def add(self, support, masks):
        assert len(support) == len(masks) and all(masks)
        assert tuple(sorted(set(support))) == support
        self.histories[support] += 1
        if len(masks) == 2 and masks[0] & masks[1]:
            self.overlaps[support] += 1
        present = {i: [v for v, mask in zip(support, masks) if mask & (1 << i)]
                   for i in self.lists}
        for i, here in present.items():
            self.lists[i].update(here)
        for (i, j), pairs in self.edges.items():
            pairs.update((v, w) for v in present[i] for w in present[j])
        for v in present[self.p]:
            for w in present[self.q]:
                self.witness.setdefault((v, w), tuple(zip(support, masks)))

    def report(self):
        relation = sorted(self.witness)
        assert {v for v, w in relation} == self.lists[self.p]
        assert {w for v, w in relation} == self.lists[self.q]
        return dict(
            histories=sum(self.histories.values()),
            middle_overlaps=sum(self.overlaps.values()),
            supports=sorted(self.histories),
            histories_by_support=[self.histories[h] for h in sorted(self.histories)],
            lists={i: sorted(here) for i, here in self.lists.items()},
            counts=[len(here) for here in self.lists.values()],
            edges=[(i, j, classification(pairs)) for (i, j), pairs in self.edges.items()],
            target=[sorted(self.lists[self.p]), sorted(self.lists[self.q])],
            relation=relation, target_class=classification(relation),
            examples=[(pair, self.witness[pair]) for pair in relation])


def compare(xp, xq, m, y, p=0, q=1, *, full=False):
    if not all(0 <= mask <= 65535 for mask in (xp, xq, m, y)):
        raise ValueError('Each image must be a 16-bit mask')
    if (p not in SITES or q not in SITES or q not in [move(p, d) for d in (1, 3, 5, 7)]
            or not m & (1 << p) or not m & (1 << q)):
        raise ValueError('p and q must be orthogonal neighbouring lights in M')
    if xp == xq:
        raise ValueError('Use two distinct earlier images')
    shift = [{mask: translate(mask, v) for mask in subsets(m)} for v in range(9)]
    movies = {x: (Observations(m, p, q), Observations(m, p, q)) for x in (xp, xq)}
    generated = 0

    def emit(support, masks):
        nonlocal generated
        generated += 1
        earlier = later = 0
        for v, mask in zip(support, masks):
            earlier |= shift[8-v][mask]
            later |= shift[v][mask]
        if earlier in movies:
            prefix, triple = movies[earlier]
            prefix.add(support, masks)
            if later == y:
                triple.add(support, masks)

    for v in range(9):
        emit((v,), (m,))
    for u, v in combinations(range(9), 2):
        if full:
            for masks in memberships(m):
                emit((u, v), masks)
        else:
            for x in movies:
                for masks in candidates(m, x, u, v, shift):
                    emit((u, v), masks)
    if full:
        assert generated == 9 + 36 * (3 ** m.bit_count() - 2)
    (a, b), (c, d) = [[o.report() for o in obs] for obs in movies.values()]
    weak = bool(a['histories'] and c['histories']) and all(
        a[k] == c[k] for k in ('supports', 'target', 'edges'))
    if weak:
        assert a['relation'] == c['relation']
    common = bool(b['histories'] and d['histories'])
    return dict(
        XP=xp, XQ=xq, M=m, Y=y, p=p, q=q, full_generation=full, generated=generated,
        P=dict(prefix=a, triple=b), Q=dict(prefix=c, triple=d),
        equal_without_counts=weak, equal_with_counts=weak and a['counts'] == c['counts'],
        common_legal=common, equal_final_lists=b['target'] == d['target'] if common else None,
        equal_final_relation=b['relation'] == d['relation'] if common else None)


def frame(*rows):
    return sum(1 << (4 * row + int(col)) for row, fields in enumerate(rows) for col in fields)


def checked_generation(*args):
    result = compare(*args, full=True)
    pruned = compare(*args)
    for key in result:
        if key not in ('generated', 'full_generation'):
            assert result[key] == pruned[key], (key, args)
    return result


def hand_checks():
    overlap = checked_generation(3, 9, 3, 7)
    assert overlap['common_legal']
    for key in ('P', 'Q'):
        assert overlap[key]['triple']['middle_overlaps'] == 1
    conflict = checked_generation(3, 9, 3, 0)
    assert all(conflict[key]['triple']['target_class'] == 'conflict' for key in ('P', 'Q'))
    mixed = checked_generation(3, 9, 3, 3)
    assert mixed['P']['triple']['supports'] == [(4,)]
    assert mixed['Q']['triple']['target_class'] == 'conflict'
    assert mixed['equal_final_relation'] is None

    first = checked_generation(frame('13', '', '023', ''), frame('13', '', '012', ''),
                               frame('013', '', '0123', ''), frame('13', '', '123', ''))
    assert first['equal_without_counts'] and not first['equal_with_counts']
    for key, direction in (('P', 5), ('Q', 3)):
        before, after = first[key]['prefix'], first[key]['triple']
        assert before['supports'] == [(3, 4), (4, 5)]
        assert before['target'] == [[3, 5], [4]]
        assert before['lists'][3] == [4]
        assert all(label == 'either' for i, j, label in before['edges'] if i >= 8)
        assert after['relation'] == [(direction, 4)]
    assert len(first['P']['prefix']['lists'][9]) != len(first['Q']['prefix']['lists'][9])

    m = frame('02', '02', '01', '02')
    xp, xq = m | 2, m | 8
    second = checked_generation(xp, xq, m, xq, 9, 8)
    assert second['equal_with_counts'] and second['common_legal']
    prefix = second['P']['prefix']
    assert prefix['supports'] == [(0, 4), (2, 4), (3, 4), (4, 5), (4, 6), (4, 8)]
    assert prefix['counts'] == [2, 2, 3, 3, 2, 6, 3, 3]
    assert all(label == 'either' for i, j, label in prefix['edges'])
    assert second['P']['triple']['relation'] == [(4, 4)]
    assert second['Q']['triple']['relation'] == [(v, 4) for v in (0, 2, 4, 6, 8)]

    # Translate p to the origin and reflect the horizontal axis of motion.
    def transform(mask):
        return sum(1 << ((1-i) % 4 + 4 * ((i // 4 - 2) % 4)) for i in SITES if mask & (1 << i))

    transformed = checked_generation(*map(transform, (xp, xq, m, xq)))
    assert transformed['equal_with_counts'] and transformed['common_legal']
    flip = [V.index((-dx, dy)) for dx, dy in V]
    for key in ('P', 'Q'):
        for stage in ('prefix', 'triple'):
            a, b = second[key][stage], transformed[key][stage]
            assert a['histories'] == b['histories']
            assert sorted((flip[v], flip[w]) for v, w in a['relation']) == b['relation']
    joint = checked_generation(0xa2af, 0xa8af, 0x555f, 0x8aaf)
    assert joint['equal_with_counts'] and joint['common_legal']
    assert joint['equal_final_lists'] and not joint['equal_final_relation']
    shared = {(0, 3), (0, 5), (3, 3), (5, 5)}
    for key, other in [('P', {(6, 5), (8, 3)}), ('Q', {(6, 3), (8, 5)})]:
        before, after = joint[key]['prefix'], joint[key]['triple']
        assert len(before['supports']) == 13
        assert before['histories'] == 5413 and after['histories'] == 106
        assert after['target'] == [[0, 3, 5, 6, 8], [3, 5]]
        assert set(after['relation']) == shared | other
    for stage in ('prefix', 'triple'):
        for field in ('counts', 'edges'):
            assert joint['P'][stage][field] == joint['Q'][stage][field]
    return dict(retention=first, retention_review=second, transformed=transformed,
                equal_marginals=joint)


if __name__ == '__main__':
    if len(sys.argv) == 1:
        results = hand_checks()
    elif len(sys.argv) in (5, 7):
        results = compare(*(int(word, 0) for word in sys.argv[1:]))
    else:
        sys.exit(__doc__)
    print(json.dumps(dict(velocities=V, results=results), indent=2))

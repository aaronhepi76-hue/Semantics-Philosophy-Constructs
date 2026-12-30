"""Check ref_* against assignments of each lit middle site to one or both motions.

The law grants positive overlap and constant velocities. Every generated prefix
and complete film must agree, including packed fields and the two known films'
specific assignments. Mixed prefixes exercise event logic only.
"""
import json
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from coord import ref_prefix, ref_ordered, ref_triple, ref_events, ref_samples

DIRECTIONS = ((-1,-1),(0,-1),(1,-1),(-1,0),(0,0),(1,0),(-1,1),(0,1),(1,1))
SUPPORTS = [(a,b) for b in range(9) for a in range(b+1)]
BIT = {pair: 2**pos for pos, pair in enumerate(SUPPORTS)}
EDGES = [(i, (i//4)*4 + (i+1)%4) for i in range(16)] + [(i, (i+4)%16) for i in range(16)]


def assignments(m):
    lit = [i for i in range(16) if m >> i & 1]
    for lo, hi in SUPPORTS:
        options = ((lo,),) if lo == hi else ((lo,), (hi,), (lo,hi))
        for chosen in product(options, repeat=len(lit)):
            parts = {d: 0 for d in {lo, hi}}
            x = y = 0
            for i, ds in zip(lit, chosen):
                row, col = divmod(i, 4)
                for d in ds:
                    parts[d] |= 2**i
                    dc, dr = DIRECTIONS[d]
                    x |= 2**(4*((row-dr)%4) + (col-dc)%4)
                    y |= 2**(4*((row+dr)%4) + (col+dc)%4)
            if all(parts.values()):
                yield x, y, (lo,hi), dict(zip(lit, chosen)), tuple(sorted(parts.items()))


def pack(targets, supports):
    return sum(BIT[h] for h in supports) + sum(2**(offset+d) for ds, offset in
                                              zip(targets, (45, 54)) for d in ds)


def check_middle(m):
    prefixes = defaultdict(lambda: (set(), [set() for _ in range(16)], set()))
    films, witnesses = defaultdict(set), defaultdict(set)
    count = 0
    adjacent = [(k, i, j) for k, (i, j) in enumerate(EDGES) if m >> i & 1 and m >> j & 1]
    for x, y, pair, assigned, masks in assignments(m):
        count += 1
        if (m, y) == (0x005f, 0x208f) and x in (0x02af, 0x08af):
            witnesses[x].add(masks)
        supports, lists, edges = prefixes[x]
        supports.add(pair)
        for i, values in assigned.items():
            lists[i].update(values)
        for k, i, j in adjacent:
            for a, b in product(assigned[i], assigned[j]):
                edges.add(k if a == b else k+32)
        films[x,y].update(product(assigned[0], assigned[1]))
    assert count == 9 + 36*(3**m.bit_count() - 2)
    if m == 0x005f:
        assert count == 26181
        assert witnesses == {
            0x02af: {((2,0x41),(3,0x1f)), ((0,0x14),(5,0x4f))},
            0x08af: {((2,0x11),(5,0x4f)), ((0,0x44),(3,0x1f))}}
    for x, (supports, lists, edges) in prefixes.items():
        expected = (pack(lists[:2], supports),
                    int(''.join(str(len(s)) for s in reversed(lists)), 16),
                    sum(2**k for k in edges))
        assert ref_prefix(x, m) == expected, (x, m, expected)
    for (x, y), relation in films.items():
        assert ref_ordered(x, m, y) == tuple(sorted(relation)), (x, m, y)
        word = pack([set(ds) for ds in zip(*relation)], {tuple(sorted(p)) for p in relation})
        assert ref_triple(x, m, y) == word, (x, m, y, word)
    for x, middle, y in ref_samples():
        if m == middle:
            assert bool(ref_prefix(x, m)[0]) == (x in prefixes)
            assert bool(ref_triple(x, m, y)) == ((x, y) in films)
    return dict(m=hex(m), assignments=count, prefixes=len(prefixes), films=len(films))


def check():
    samples = ref_samples()
    assert samples == ref_samples() and 64 <= len(samples) == len(set(samples)) <= 160
    assert all(m & 3 == 3 for x, m, y in samples)
    assert all(0 <= w <= 65535 for film in samples for w in film)
    assert ref_prefix(0xffff, 0xffff) == (2**63-1, 0x9999999999999999, 2**64-1)
    assert ref_triple(0xffff, 0xffff, 0xffff) == 2**63-1
    assert ref_ordered(0x9000, 3, 0x60) == ((8, 8),)
    assert ref_ordered(9, 3, 6) == ((5, 5),)
    assert ref_ordered(1, 3, 5) == ((4, 5),)
    assert ref_ordered(3, 3, 3) == ((4, 4),)
    assert ref_events([0, 3], 3, 0) == 0
    assert ref_events([3], 3, 3) == 1
    assert ref_events([0, 3], 3, 3) == 3
    assert ref_prefix(0x02af, 0x005f) == ref_prefix(0x08af, 0x005f)
    assert ref_events([0x02af, 0x08af], 0x005f, 0x208f) == 141
    # Artificial mixed-prefix groups test reduction, not survey membership.
    assert ref_events([0, 3, 9], 0xb, 0xe) == 127
    assert ref_events([0x12f, 0x02af, 0x08af], 0x005f, 0x208f) == 141
    return dict(samples=len(samples), legal_sample_prefixes=sum(bool(ref_prefix(x,m)[0]) for x,m,y in samples),
                legal_sample_films=sum(bool(ref_triple(x,m,y)) for x,m,y in samples),
                literal=[check_middle(m) for m in (3, 0xb, 0x900b, 0x005f)], all_checked=True)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))

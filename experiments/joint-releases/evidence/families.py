"""Full joint calls on small fields after the comparison at 8269411.

Use one of ten choices per source, including inactive. Check every requested
endpoint independently. Apply each group again in reverse with new values.
"""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from physical import solve
from store import Camera


def picture(w, n, bits):
    return frozenset((i%w,i//w) for i in range(n) if (bits >> i) & 1)


def inputs(n):
    for pattern in product(range(-1,9), repeat=n):
        active = tuple((i,d) for i,d in enumerate(pattern) if d >= 0)
        steps = sum(1 << d for d in {d for _,d in active})
        yield active, steps


def test(w, h):
    n = w*h
    results = Counter()
    witnesses = {}
    groups = list(inputs(n))
    masks = {m for _,m in groups}
    for k in range(1,10):
        dev = Camera(w,h,k)
        for x,y in product(range(1<<n), repeat=2):
            X,Y = picture(w,n,x), picture(w,n,y)
            real = solve(w,h,k,X,Y)
            record = dev.sense(x,y)
            if real is None:
                assert record is None
                results['incompatible'] += 1
                continue
            results['compatible'] += 1
            assert record is not None
            M,P = real
            paths = {(a+w*b,d) for a,b,d in M}
            ok = {m for m in masks if any(m & p == m for p in P)}
            decoded = dev.decode(record)
            bypass = {m for m in masks if any((decoded >> j) & 1 and m & j == m
                                               for j in range(512))}
            assert ok <= bypass
            assert k==1 or ok==bypass
            for group, mask in groups:
                def note(category):
                    results[category] += 1
                    if category not in witnesses:
                        witnesses[category] = dict(k=k, x=x, y=y, group=group)
                allowed = mask in ok
                listed = all(pair in paths for pair in group)
                open_ = allowed and listed
                results['families'] += 1
                results['passed' if open_ else 'closed'] += 1
                for active in (tuple((i,d,-j) for j,(i,d) in enumerate(group)),
                               tuple((i,d,3+j) for j,(i,d) in enumerate(reversed(group)))):
                    actual = dev.release(record,active)
                    expected = tuple(v for _,_,v in active) if open_ else None
                    assert actual == expected, (w,h,x,y,k,active,actual,expected)
                if len(group) < 2:
                    continue
                endpoints = [(i%w+d%3-1,i//w+d//3-1) for i,d in group]
                inside = [q for q in endpoints if 0 <= q[0] < w and 0 <= q[1] < h]
                if open_:
                    if len(group) > mask.bit_count():
                        note('repeated_velocity_open')
                    if len(set(inside)) < len(inside):
                        note('shared_destination_open')
                    if len(inside) < len(endpoints):
                        note('exit_open')
                if mask in bypass and not listed:
                    note('without_receiver_membership')
                    if not allowed:
                        assert k==1
                        if any((i%w,i//w) not in X for i,d in group):
                            note('extra_dark_source')
                        elif set(inside) - Y:
                            note('extra_dark_target')
                        else:
                            note('extra_endpoints_free')
                if allowed and not listed:
                    note('unlisted_route_would_pass')
                    if any((i%w,i//w) not in X for i,d in group):
                        note('dark_source')
                    elif set(inside) - Y:
                        note('all_sources_lit_but_dark_target')
    assert results['families'] == results['compatible']*10**n
    return dict(w=w,h=h,counts=dict(results),first=witnesses)


if __name__ == '__main__':
    rows = [test(*shape) for shape in ((1,1),(2,1),(3,1),(1,3))]
    for name in ('repeated_velocity_open','shared_destination_open','exit_open',
                 'dark_source','all_sources_lit_but_dark_target'):
        assert any(name in row['first'] for row in rows)
    both = Camera(2,1,1)
    assert both.release(both.sense(3,3), ((0,4,0),(1,4,-1))) == (0,-1)
    single = Camera(2,1,2)
    assert single.release(single.sense(1,1), ((0,4,0),(1,5,-1))) is None
    light = Camera(3,1,1)
    both_west = ((0,3,1),(1,3,2))
    r = light.sense(3,3)
    assert light.release(r,both_west) is None
    assert light.decode(r) & (1 << (1 << 3))
    assert (1 << 3) not in solve(3,1,1,[(0,0),(1,0)],[(0,0),(1,0)])[1]
    print(json.dumps(rows,indent=1,sort_keys=True))

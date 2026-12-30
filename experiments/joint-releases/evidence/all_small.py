"""Exhaust every picture pair on small rectangles at every cap.

Generate the physical contributions of each velocity on an extended
camera. Compare supported routes and all exact k-sets with the proposed
record. At k=1 there can be no distinct velocity pair, so only single
support is used. Larger examples are checked separately.
"""
from itertools import product
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from store import Camera, BITS


def optical(w, h):
    def bit(x, y):
        return 1 << (y*w+x) if 0 <= x < w and 0 <= y < h else 0

    ray = []
    for y, x in product(range(-1, h+1), range(-1, w+1)):
        for dy, dx in product((-1, 0, 1), repeat=2):
            a, b = bit(x, y), bit(x+dx, y+dy)
            if a or b:
                d = 3*(dy+1)+dx+1
                ray.append((d, a, b))
    return ray


def reference(w, h, rays, old, new):
    # A set of nine possible footprints. The constructor never sees
    # these images or the independent calculation of what could travel.
    units = [0]*9
    local = [0]*(w*h)
    targets = [0]*9
    for i, a, b in rays:
        if a & ~old or b & ~new:
            continue
        units[i] |= a | b << (w*h)
        if a:
            local[a.bit_length()-1] |= 1 << i
            targets[i] |= b
    needed = old | new << (w*h)
    joins = [0]*512
    ok = [0]*10
    ever = [0]*10
    for g in range(1, 512):
        alone = g & -g
        joins[g] = joins[g-alone] | units[alone.bit_length()-1]
        if joins[g] == needed:
            k = g.bit_count()
            ok[k] |= 1 << g
            ever[k] |= g
    return local, ok, ever, targets


def all_pairs(w, h):
    rays = optical(w, h)
    totals = [dict(k=k, possible=0, impossible=0, visible_paths=0,
                   compatible_palettes=0, outside_only=0,
                   hidden_with_inside_endpoint=0) for k in range(10)]
    machines = [None] + [Camera(w,h,k) for k in range(1,10)]
    samples = {}
    for x, y in product(range(1 << (w*h)), repeat=2):
        allowed, actual, union, targets = reference(w, h, rays, x, y)
        for k in range(1, 10):
            dev = machines[k]
            record = dev.sense(x, y)
            counts = totals[k]
            if not actual[k]:
                assert record is None
                counts["impossible"] += 1
                continue
            counts["possible"] += 1
            counts["compatible_palettes"] += actual[k].bit_count()
            assert record is not None
            assert record.routes == tuple(m & union[k] for m in allowed)
            assert 0 <= record.code < (1 << BITS[k])
            found = dev.decode(record)
            if k > 1:
                assert actual[k] == found, (w,h,x,y,k,record)
            else:
                # Each nonempty legal set of input lines has one step,
                # which must be legal on the film by its own membership.
                assert record.code == 0 and found.bit_count() == 9
            counts["visible_paths"] += sum(m.bit_count() for m in record.routes)
            reached, potential = 0, 0
            for i, cells in enumerate(targets):
                potential |= cells
                if union[k] >> i & 1:
                    reached |= cells
            if y != reached:
                counts["outside_only"] += 1
            gap = potential & ~reached
            if gap:
                counts["hidden_with_inside_endpoint"] += 1
                samples.setdefault(k, dict(x=x,y=y,hidden=gap, record=record.routes))
            # Include actual calls with an empty group and a zero-valued
            # signal on one line. The full palette check covers the rest.
            assert dev.release(record, ()) == ()
            v = (x+y+k)%9
            resp = dev.release(record, ((0, v, 0),))
            assert resp == ((0,) if allowed[0] & union[k] & (1 << v) else None)
    return dict(w=w,h=h,pairs=4**(w*h),by_k=totals[1:],special=samples)


if __name__ == "__main__":
    shapes = [(w, 1) for w in range(1, 7)] + [(2,2), (3,2), (1,6), (2,3)]
    results = [all_pairs(*shape) for shape in shapes]
    print(json.dumps(results, sort_keys=True, indent=1))

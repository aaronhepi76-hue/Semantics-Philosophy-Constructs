"""Independent paths versus the short record and the causally used codes.

A pair of distinct code values should have a distinguishing set of active
lines. Test every pair. Test every valid exchange of a single binary place
as a special case. A separate recalculation consults the two pictures.
It ignores changes to a display that has the very same code.
"""
from collections import Counter
from dataclasses import replace
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from classes import scenes, wires
from store import Camera, BITS
from physical import solve


def photograph(w, points):
    return sum(1 << (x+w*y) for x,y in points)


def prepare(scene):
    w,h,k,X,Y,_ = scene
    camera = Camera(w,h,k)
    sample = camera.sense(photograph(w,X), photograph(w,Y))
    assert sample is not None
    out = Camera(w,h,k)
    roundtrip = out.read(camera.write(sample))
    assert roundtrip == sample
    return out,roundtrip


def from_reference(scene, record):
    w,h,k,X,Y,_ = scene
    visible, legal = solve(w, h, k, X, Y)
    expanded = frozenset((p%w, p//w, i) for p,mask in enumerate(record.routes)
                         for i in range(9) if mask >> i & 1)
    assert visible == expanded
    return legal


def activate(group):
    # Value zero is present on the first active line. It is not 'off'.
    return tuple((p,v,j*(-1)**j) for j,(p,v) in enumerate(group))


def expected(legal, signals):
    mask = 0
    for _, v, _ in signals:
        mask |= 1 << v
    return tuple(val for _,_,val in signals) if any(
        mask & m == mask for m in legal) else None


class Late:
    """This rival recomputes the permissions after inputs are supplied."""
    def __init__(self, scene, record):
        self.scene, self.display = scene, record.code

    def release(self, signals):
        dev, recalculated = prepare(self.scene)
        return dev.release(recalculated, signals)


def check(shape, k):
    # An ordinary preparation is finished for every film before the
    # examiner selects which line combinations to present to it.
    movies = list(scenes(shape,k))
    ready = [prepare(s) for s in movies]
    records = [r for _,r in ready]
    dev, base = ready[0]
    assert all(c == dev and r.routes == base.routes for c,r in ready)
    n = {2:43,3:47,4:47,5:16,6:16}[k]
    assert len(movies) == n and len(set(records)) == n
    word = [r.code for r in records]
    assert len(set(word)) == n and 0 <= min(word) <= max(word) < 2**BITS[k]
    signals = [activate(g) for g in wires(shape,*movies[0][:5],base.routes)]
    assert () in signals
    signatures = []
    physical = []
    for film,record in zip(movies,records):
        possible = from_reference(film, record)
        physical.append(possible)
        # Exact permitted sets at this bound, including unused directions.
        assert dev.decode(record) == sum(1 << i for i in possible)
        each = tuple(dev.release(record, active) for active in signals)
        assert all(result == expected(possible, active)
                   for result,active in zip(each, signals))
        signatures.append(tuple(reply is not None for reply in each))
    assert len(set(signatures)) == n

    shifted = 0
    bits = Counter()
    examples = []
    for i,j in combinations(range(n),2):
        cut = dev.w * dev.h * 9
        frozen = dev.write(records[i])
        donor = dev.write(records[j])
        assert len(frozen) == cut+BITS[k] and frozen[:cut] == donor[:cut]
        alt = dev.read(frozen[:cut]+donor[cut:])
        assert alt == records[j]
        # Earliest separator in fixed order of input subsets. Its values
        # are fresh. The exchange is made before presenting the inputs.
        loc = next(index for index,(x,y) in enumerate(zip(
            signatures[i],signatures[j])) if x != y)
        active = signals[loc]
        original = dev.release(records[i], active)
        altered = dev.release(alt, active)
        assert original == expected(physical[i], active)
        assert altered == expected(physical[j], active) and altered != original
        restored = dev.read(dev.write(alt)[:cut]+frozen[cut:])
        assert original == dev.release(restored, active)
        rival = Late(movies[i], records[i])
        rival.display = word[j]
        assert rival.release(active) == original
        shifted += 1
        delta = word[i]^word[j]
        if delta.bit_count() == 1:
            place = delta.bit_length()-1
            if place not in bits:
                examples.append(dict(bit=place,codes=(word[i],word[j]),
                                     activated=active, ordinary=original, changed=altered))
            changed = [p for p in range(len(donor)) if frozen[p] != donor[p]]
            assert changed == [cut+place]
            bits[place] += 1
    assert shifted == n*(n-1)//2
    assert all(bits[j] >= n-(1 << (BITS[k]-1)) for j in range(BITS[k]))
    return dict(band=shape, k=k, table_count=n,
                common_record=base.routes, binary_places=BITS[k],
                different_inputs=len(signals), ordinary_checks=len(signals)*n,
                swaps=shifted, single_bit=dict(bits), witnesses=examples,
                codes=[dict(requirements=f[-1],code=code,
                            allowed=''.join('1' if x else '0' for x in sig))
                       for f,code,sig in zip(movies,word,signatures)],
                active_lines=[[(p,v) for p,v,_ in a] for a in signals])


def bare():
    rows = []
    for shape, requests in (
            ("short", ((3,2,2),(3,0,8))),
            ("alternating", ((0,4,2),(4,4,0)))):
        movie = next(scenes(shape,2))
        dev, record = prepare(movie)
        trial = activate([(y*dev.w+x, v) for x,y,v in requests])
        assert all(dev.release(record, [line]) is not None for line in trial)
        assert dev.release(record, trial) is None
        assert not movie[-1] and not dev.book[record.code]
        assert expected(from_reference(movie,record), trial) is None
        rows.append(dict(shape=shape, both=False, singles=[True,True], signals=trial))
    return rows


def move_marks(k, share):
    """Equal number of bright lights, different exterior requirement.
    For each fixed stimulus both device branches see the identical inputs.
    """
    h = 2 if share else 6
    X = frozenset(product_grid(3,2) if share else product_grid(6,3))
    marks = [(4,0),(4,1)] if share else [(5,4),(0,4)]
    scenes_ = [(6,h,k,X,X|{mark},(mark,)) for mark in marks]
    (dev,a),(other,b) = [prepare(s) for s in scenes_]
    assert dev == other and a.routes == b.routes and a.code != b.code
    swaps = replace(a,code=b.code),replace(b,code=a.code)
    mirrors = [Late(s,r) for s,r in zip(scenes_,(a,b))]
    for mirror, swapped in zip(mirrors,swaps):
        mirror.display = swapped.code
    if share:
        sources = [(1,0),(1,1),(0,0),(2,0),(0,1),(2,1)][:k]
        points = [[(y*6+x,4+1-x-3*y) for x,y in sources],
                  [((1-y)*6+x,4+1-x+3*y) for x,y in sources]]
    else:
        points = [[(13,4),(14,5),(7,1),(10,2),(8,7),(9,8)][:k]]
    responses = []
    for ports in points:
        data = activate(ports)
        assert len(set(v for _,v,_ in data)) == k
        reference = [expected(from_reference(s,r),data) for s,r in zip(scenes_,(a,b))]
        original = [dev.release(r,data) for r in (a,b)]
        assert reference == original
        assert original[0] != original[1]
        for i,r in enumerate((a,b)):
            assert dev.release(swaps[i],data) == original[1-i]
            assert dev.release(replace(swaps[i],code=r.code),data) == original[i]
            assert mirrors[i].release(data) == original[i]
            for size in range(1,k):
                for some in combinations(data,size):
                    assert dev.release(r,some) == tuple(v for _,_,v in some)
        responses.append(dict(data=data, ordinary=original))
    assert responses[0]['ordinary'][0] is None
    if share:
        assert responses[1]['ordinary'][1] is None
    return dict(k=k, same_destination=share, responses=responses)


def product_grid(w,h):
    return [(x,y) for y in range(h) for x in range(w)]


if __name__ == '__main__':
    panels = [('short',2),('alternating',2)]+[('solid',k) for k in range(3,7)]
    print(json.dumps(dict(bands=[check(*p) for p in panels],
                          two_movies=[move_marks(k,s) for k in range(2,7)
                                      for s in (True,False)],
                          bare=bare()),sort_keys=True))

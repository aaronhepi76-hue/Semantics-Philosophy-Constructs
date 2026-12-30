"""Test Theorem 3 without restricting the allowed directions in the receiver.

Only the scene builder sees the mandatory displacements used to arrange
the distant lights. Withhold the last contact before preparing the circuit.
Any extra movement at early 1 or supplier at later 2, on either full film,
refutes the prediction. A shorter crop or one more permission must release
both advertised alternatives. See 950d2eb, 25b5d12 and 54be713.
"""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receiver import prepare, move
from uses import connect, paths, row, ONE, TWO, examine

L, R, STOP = (0, -1), (0, 1), (0, 0)
EXTRA = tuple(product((-1, 1), (-1, 0, 1)))


def scene(r, k, extra=()):
    assert r >= 4 and len(extra) == len(set(extra)) == max(0, k-2)
    assert set(extra) <= set(EXTRA)
    if k == 1:
        return r+2, row(*range(r)), row(*range(r)), (1, r)
    first, next_ = row(1, 2, r, r+2), row(1, 2, r+1)
    w = r+4
    for v in extra:
        p = (1, w+1)
        first |= {p}
        next_ |= {move(p, v)}
        w += 3
    return w, first, next_, (1, r)


def oriented(scene, orientation):
    w, first, new, missing = scene
    def tr(p):
        i, j = p
        if orientation & 1:
            i = 2-i
        if orientation & 2:
            j = w-1-j
        if orientation & 4:
            return j, i
        return i, j

    h1, w1 = (w, 3) if orientation & 4 else (3, w)
    return (h1, w1, frozenset(map(tr, first)), frozenset(map(tr, new)),
            tr(missing), tr)


def local(view, one, two):
    if view is None:
        raise AssertionError('incompatible movie')
    return tuple(({b for a, b in edges if a == one},
                  {a for a, b in edges if b == two}) for edges in view)


def trial(r, k, extra=(), orientation=0, deep=False):
    picture = scene(r, k, extra)
    h, w, early, later, site, tr = oriented(picture, orientation)
    one, two = tr(ONE), tr(TWO)
    base = prepare(h, w, early, later, k, site)
    both = {one, two}
    if deep:
        expected = examine(h, w, early, later, k, unknown_new={site})
        assert paths(base) == expected
        assert local(expected, one, two) == ((both, both), (set(), set()))
        crop = (4, row(*range(4)), row(*range(4)), None) if k == 1 else (
            4, row(1, 2), row(1, 2), None)
        assert crop[1] == {p for p in picture[1] if p[1] < 4}
        assert crop[2] == {p for p in picture[2] if p[1] < 4}
        cut = paths(prepare(3, *crop[:3], k))
        open_ = local(cut, ONE, TWO)
        assert open_[0] == ((row(0, 1, 2), row(1, 2, 3)) if k == 1 else
                            (row(1, 2), row(1, 2)))
        assert open_[1] == (set(), set())

    for right in (True, False):
        on = right == (k == 1)
        late = later | ({site} if on else set())
        final = base.read(on)
        supplier, destination = (one, two) if right else (two, one)
        decisive = ({destination}, {supplier})
        assert local(paths(final), one, two) == (decisive, decisive)
        ready = connect(final, one, two)
        live = {R if right else STOP}
        if k > 1:
            live.update((L, *extra))
        origin = tr((1, 1))
        transformed = frozenset((i-origin[0], j-origin[1])
                                for i, j in (tr(move(ONE, v)) for v in live))
        assert ready.control == {transformed}
        assert ready.source == base.port(False, one)
        assert ready.destination == base.port(True, two)
        assert ready.act({one: 1, two: 3}, 2) == (
            {destination: 1}, {supplier: 1 if right else -1})
        if deep:
            assert paths(final) == examine(h, w, early, late, k)
            assert paths(final) == paths(prepare(h, w, early, late, k))
            if k > 1:
                assert not prepare(h, w, early, late, k-1).live
            for loose in set([k+1, 9]):
                (out, inc), required = local(
                    paths(prepare(h, w, early, late, loose)), one, two)
                assert both <= out and both <= inc
                assert required == (set(), set())


def exceptions():
    # The mark's movement can be required even when a second supplier
    # can reach its target. A left-moving entry can join the forced NE.
    w, early, later, site = scene(4, 3, ((-1, 1),))
    pair = paths(prepare(3, w, early, later, 3, site).read(False))
    assert pair == examine(3, w, early, later, 3)
    can, need = pair
    target = (0, w-1)
    assert ((1, w-2), target) in need
    assert ((0, w), target) in can-need
    # At nine a change in compatibility differs from a unique reversal.
    before = row(1, 2, 4)
    pre = prepare(3, 6, before, row(1, 2), 9, (1, 4))
    assert not pre.read(False).live
    assert local(paths(pre.read(True)), ONE, TWO)[0] == (row(1, 2), row(1, 2))
    return dict(required_from=(1, w-2), optional_entry=(0, w), target=target,
                last_sample_at_nine=["impossible", "both"])


if __name__ == '__main__':
    detailed = Counter()
    # Test independently by backtracking and also by every orientation.
    for r, k, turn in product((4, 5, 11, 37), range(1, 9), range(8)):
        trial(r, k, EXTRA[:max(k-2, 0)], turn, deep=True)
        detailed[k] += 1
    orders = Counter()
    # Every ordering of distinct supplementary velocities, on one field
    # per length. k=1 has a different family above with no extra block.
    for k in range(2, 9):
        for steps in permutations(EXTRA, k-2):
            trial(4, k, steps)
            orders[k] += 1
    print(json.dumps(dict(orientations_and_distances=detailed,
                          ordered_extras=orders, controls=exceptions()),
                     sort_keys=True))

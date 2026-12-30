"""Post-review checks at 5c2c362. Known outputs are not used to choose rays.

Construct a whole path witness independently for every permitted marked
motion in every sample pattern and earlier start at the third-velocity grant.
Test impossibility of a blocked route directly against the measured endpoint.
Also try the shared-motion wire off its intended comparison.
"""
from pathlib import Path
import json
import sys
from itertools import combinations
sys.path.insert(0, str(Path(__file__).resolve().parent))
from six import A, B, FIELD, Q, S, R, V, advance, frame, patterns, prepare, index
from crossing import A as neighbour, Q as centre, Z, camera, receiver


def witness(past, light, dark, motion):
    # A physical completion of the two images. All earlier lights leave,
    # all measured later lights enter, and the mark has the proposed ray.
    far = advance(Q, motion, 1)
    if far in dark:
        return False
    left = (-1, 0)
    rays = {(p, R if p[0] else left) for p in past}
    for p in light:
        v = left if p[0] else R
        rays.add((advance(p, v, -1), v))
    rays.add((Q, motion))
    assert len({v for p, v in rays}) <= 3
    assert {p for p, v in rays} & FIELD == past
    destinations = {advance(p, v, 1) for p, v in rays}
    assert light <= destinations and not dark & destinations
    return True


def triplets():
    laws = tuple(combinations(V, 3))
    maps = []
    witnesses = 0
    for past in (A, B):
        machine = prepare(frame(-1, FIELD, past), FIELD, 0, (-1, Q), laws)
        answers = []
        for i, light, dark in patterns():
            permitted = {v for v in V if witness(past, light, dark, v)}
            witnesses += len(permitted)
            assert {v for v, x in machine.contact(light, dark).routes} == permitted
            answers.append(sum(1 << index(v) for v in permitted))
        maps.append(answers)
    assert maps[0] == maps[1]
    return dict(witnesses=witnesses, masks_both_films=maps[0])


def limitation():
    _, field = camera("A")
    old = {}
    for t in range(3):
        old.update(frame(t, field, {neighbour, centre}))
    result = receiver((old, field)).contact(dark={Z})
    usual = result.send(7, 1)
    special = result.send(7, 1, via_shared=(R, advance(centre, R, 2)))
    assert result.share and result.pairs == {(S, S)}
    assert set(usual) == {centre} and set(special) == {centre, (3, 0)}
    return dict(can_share=True, direct=sorted(usual), from_sharing=sorted(special))


if __name__ == "__main__":
    print(json.dumps(dict(counterexample=limitation(), third=triplets()), sort_keys=True))

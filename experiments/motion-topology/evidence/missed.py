"""What actually passes under the supplied rules on four adversarial films?"""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from groups import Groups
from physical import Board, colours, receives
from pictures import Film


def image(*rows):
    return {(x, y) for y, row in enumerate(rows)
            for x, token in enumerate(row) if token == '#'}


def two_rims(d, w, W):
    points = {(x, y) for x in range(-w, 1) for y in range(d+1)
              if x in (-w, 0) or y in (0, d)}
    points.update((x, y) for y in range(-2, d+3) for x in range(1, W+2)
                  if y in (-2, d+2) or x == W+1 or (x == 1 and (y <= 0 or y >= d))
                  or (x == 2 and 0 <= y <= d))
    return points


def compare(name, points, step, expected, ways, *, rounds=2):
    b = Board(points, parity=0, rounds=rounds, dense=False)
    source, target = step
    assert source in b.E and target in b.L and step in b.edges
    run = Groups(b).form({source}, set(b.E)-{source}, b.L)
    run.read(watch=('D', step, 'r'))
    f = Film(b.E, b.L)
    supported = {e for e in b.edges if f.hits[e]}
    assert all(not run.blocks(r) for r in range(rounds+1))
    assert not run.shared and set(b.edges) - supported == expected
    assert len(f.moves) == ways
    assert run.delivery == colours(b.edges, {source})
    assert run.answer == receives(run.delivery)
    admissible = receives(colours(supported, {source}))
    assert ('Y', target, 'r') in run.answer
    assert (('Y', target, 'r') in admissible) == (step not in expected)
    return {'name': name, 'sites': b.n, 'rounds': rounds, 'visits': run.ticks,
            'checks': run.checked, 'occupied': sorted(points), 'earlier': sorted(b.E),
            'steps': sorted(b.edges), 'red_step': step, 'unavailable': sorted(expected),
            'movements': ways, 'fired': sorted(run.answer), 'extra': sorted(run.answer - admissible)}


if __name__ == '__main__':
    strip = image('##..', '##..', '####', '..##', '..##')
    corner = image('.###', '.###', '####', '##..', '##..')
    pair = ((2, 2), (1, 2))
    near = ((0, 0), (1, 0))
    results = [compare('one crossing', strip, pair, {pair}, 9),
               compare('on a cycle', corner, pair, {pair, ((1, 1), (1, 2))}, 12),
               compare('even separation', two_rims(2, 3, 4), near, {near, ((0, 2), (1, 2))}, 4),
               compare('odd separation', two_rims(3, 2, 3), near, set(), 5)]
    print(json.dumps(results, sort_keys=True, separators=(',', ':')))

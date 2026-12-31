"""Exact check of the reference values and the single allowed movement.

The shape and disputed step came from the earlier survey. The reference
numbers, the cut argument and the drawings belong to the examiner.
"""
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gates import Supply, sample


def check():
    points = [(x, y) for x in range(4) for y in range(4) if x != 3 or y in (1, 2)]
    early, late = [[p for p in points if sum(p) % 2 == r] for r in (0, 1)]
    edges = [(u, v) for u in early for v in late if abs(u[0]-v[0])+abs(u[1]-v[1]) == 1]
    centre = ((2, 2), (2, 1))
    ways = []
    for destinations in permutations(late):
        used = list(zip(early, destinations))
        if all(e in edges for e in used):
            ways.append(used)
    with_centre = [w for w in ways if centre in w]
    assert len(ways) == 12 and len(with_centre) == 1
    assert set(edges) == set().union(*ways) and len(edges) == 20

    values = [[55, -11, 61], [7, 23, -5, 37]]
    h = {(x, y): values[min(y, 3-y)][x] for x, y in points}
    s = {(u, v): h[u]+h[v] for u, v in edges}
    assert s[centre] == -10
    assert min(a for e, a in s.items() if e != centre) == 12
    assert all(sum(max(0, a) for e, a in s.items() if p in e) == 106 for p in points)
    bypass = [((2, 2), (3, 2)), ((3, 1), (3, 2)), ((3, 1), (2, 1))]
    assert s[centre] == s[bypass[0]]-s[bypass[1]]+s[bypass[2]]
    eps = Fraction(1, 56)
    gap = 3*eps/2
    upper = Fraction(-10, 106)+3*gap
    assert upper < 0 and Fraction(12, 106)-gap > eps

    here = Path(__file__).resolve().parent
    records = json.loads((here/'survey.json').read_text(encoding='utf-8'))
    pairs = [(early.index(u), late.index(v)) for u, v in edges]
    checks = []
    for name in ('first', 'permanent'):
        grant = Supply(7, 4, name == 'permanent')
        g = records['grid']['7']['rules'][name]
        ps, ids, diff = g['negative_case']
        assert ps == [list(p) for p in points] and tuple(ids) == pairs[edges.index(centre)]
        assert g['negative_but_possible'] == 1
        result = sample(7, pairs, grant)
        assert result['live'] == (1 << len(edges))-1
        j = edges.index(centre)
        assert result['differences'][j] == diff
        unit = grant.constants()[1]
        assert Fraction(diff, unit) < upper
        checks.append(dict(rule=name, difference=diff, unit=unit, report=result['sent'][j],
                           after=result['settled']))
    return dict(earlier=early, later=late, edges=edges, disputed=centre, ways=ways,
                uses=with_centre[0], h_over_106=values+values[::-1],
                step_differences_over_106=[s[e] for e in edges], bypass=bypass,
                max_abs_change_per_other_step=str(gap), strict_upper_bound=str(upper),
                at_K7_D4=checks)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))

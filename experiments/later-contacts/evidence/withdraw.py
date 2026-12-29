"""Several supports for one direction. Withdraw whole parts by handle only."""
from copy import deepcopy
from itertools import combinations, product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from checking import Comparison, unary
from direct import _placements
from receiver import Language, OPEN


def trial(m):
    lang = Language(2, (1,), 0)
    names = tuple(str(i) for i in range(m))
    visits = {}
    retained = set()
    arrangements = set()
    comparisons = cells = 0
    for bits in product(range(2), repeat=m):
        c = Comparison(lang)
        c.add("places", unary("1-"))    # P goes to Q
        c.add("words", unary("1-"))     # W goes to X
        for key, bit in zip(names, bits):
            c.add(key, unary("11" if bit else "1-"))  # v goes to u
        comparisons += c.comparisons
        cells += c.cells
        initial = c.actuator.direct("words", 0, "places")
        assert initial == (0 if any(bits) else OPEN)
        if any(bits):
            joint = tuple(tuple(row.items()) for row in
                          _placements(2, (1,), c.records, ()))
            assert len(joint) == 1 and all(p == (0, 1) for _, p in joint[0])
            arrangements.add(joint)
            retained.add(tuple(c.r._views.items()))  # examiner only
        after = []
        for keep in names:
            # Each continuation starts from the very same post-delivery state.
            follow = deepcopy(c)
            for key in names:
                if key != keep:
                    follow.drop(key)
            comparisons += follow.comparisons - c.comparisons
            cells += follow.cells - c.cells
            after.append(follow.actuator.direct("words", 0, "places"))
        assert after == [0 if x else OPEN for x in bits]
        visits[bits] = tuple(after)

    assert len(retained) == (1 << m) - 1 and len(arrangements) == 1
    pairs = equal_weight = 0
    for u, v in combinations(visits, 2):
        i = next(k for k in range(m) if u[k] != v[k])
        # Exactly the same removal sequence after either history.
        assert visits[u][i] != visits[v][i]
        equal_weight += sum(u) == sum(v)
        pairs += 1
    result = dict(later_parts=m, histories=len(visits), pairs_separated=pairs,
                  even_with_equal_totals=equal_weight,
                  different_retained_nonempty=len(retained),
                  joint_arrangements_nonempty=len(arrangements),
                  comparisons=comparisons, cells=cells)
    if m == 2:
        result["responses_keeping_just_one"] = {
            "".join(map(str, bits)): ["P" if x == 0 else x for x in outcomes]
            for bits, outcomes in visits.items()
        }
    return result


if __name__ == "__main__":
    print(json.dumps([trial(m) for m in range(1, 7)], indent=2))

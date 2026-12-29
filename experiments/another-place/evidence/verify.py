"""Independent checks of the online receiver and its assignment procedure."""
from itertools import product, permutations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from connections import Receiver, Simultaneous, Starts, ABSENT, OPEN, CONFLICT, Result
import delay


def assignment_tests(n):
    names = [f"line{i}" for i in range(n)]
    sites = [f"switch{i}" for i in range(n)]
    all_matches = tuple(permutations(sites))
    count = 0
    for table in product((0, 1), repeat=n*n):
        rows = {name: {p: 0 for j, p in enumerate(sites) if table[n*i+j]}
                for i, name in enumerate(names)}
        fits = [a for a in all_matches if all(a[i] in rows[w] for i, w in enumerate(names))]
        expected = {w: Starts(frozenset(a[i] for a in fits), False)
                    for i, w in enumerate(names)}
        assert Simultaneous(rows, 0).publication() == expected
        count += 1
    return count


def extra_tests():
    cells = tuple(product("xy", ("a", "b", None)))
    count = 0
    for weights in product((0, 1, 2, 3), repeat=len(cells)):
        rows = {"x": {}, "y": {}}
        for (w, p), c in zip(cells, weights):
            if c < 3:
                rows[w][p] = c
        fits = [(a, b) for a, b in product(rows["x"], rows["y"])
                if (a is None or a != b) and rows["x"][a] + rows["y"][b] <= 2]
        expected = {}
        for i, w in enumerate(("x", "y")):
            options = {pair[i] for pair in fits}
            expected[w] = Starts(frozenset(options - {None}), None in options)
        assert Simultaneous(rows, 2).publication() == expected
        count += 1
    return count


def online():
    cases = changes = 0
    # Each shorter prefix also appears as a full history. Verify the
    # incrementally reached result, including silence and contradictions.
    for k in range(7):
        for events in product(delay.MOVES + delay.READS, repeat=k):
            pair = []
            for budget in (0, 1):
                r = Receiver(budget)
                for event in events:
                    r.receive(*event)
                actual = {w: val.site if val.site is not None else val.kind
                          for w, val in r.hand_over().items()}
                assert r.address("unseen") == ABSENT
                expected = delay.forecast(events, budget)
                assert actual == expected, (events, budget, actual, expected)
                pair.append(actual)
            cases += 1
            changes += pair[0] != pair[1]
    assert cases == 55987
    return dict(records=cases, max_events=6, comparisons=2*cases,
                some_direction_or_status_changed=changes)


def new_control():
    seq = (("read", "W", 0), ("read", "W", 1), ("move", "P"), ("read", "W", 0))
    result = []
    for budget in (0, 1):
        r = Receiver(budget)
        act = []
        for step in seq:
            r.receive(*step)
            act.append(r.address("W"))
        assert act == ([OPEN, CONFLICT, CONFLICT, CONFLICT] if budget == 0 else
                       [OPEN, OPEN, OPEN, Result("fixed", "P")])
        result.append([a.site or a.kind for a in act])
    return result


if __name__ == "__main__":
    print(json.dumps(dict(lists=[assignment_tests(n) for n in range(1, 5)],
                          costed=extra_tests(), queues=online(), late_P=new_control()),
                     indent=2))

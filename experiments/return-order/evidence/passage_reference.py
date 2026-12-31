"""Exact checks using only histories of pulses and the fractional field."""

import json
from fractions import Fraction
from pathlib import Path
from runpy import run_path


_fractional = run_path(str(Path(__file__).with_name("fractions_check.py")))
_ref = _fractional["_ref"]


def film_trace(n, grid, old, new, k, count):
    """Replay both picture masks, 2k steady visits, then count complete blocks."""
    return _fractional["trace"](n, grid, old, new, k, False, 3, count)


def marked_trace(n, u, suppressed, count):
    """Start at the ideal table, omit the film and wait, force the supplied marks."""
    visual = tuple(f"V{i}" for i in range(n))
    pair = (("a", ()), ("a", visual))
    setup = pair * ((n + 10) // 11) + ((("p", visual[u]), ()),)
    setup += tuple((("a", visual[i]), ()) for i in suppressed)
    block = pair + (("", visual),)
    history = _ref["_replay"](n, False, (), setup + block * count)
    return [(set(active), values) for active, values in history[len(setup):]]


def _check_block(rows, j, middle, third):
    reset, response, following = rows[3*j:3*j+3]
    assert reset == ({"a"}, {})
    assert response[0] == {"a"} | {f"V{i}" for i in middle}
    assert following[0] == {f"V{i}" for i in third}


def _passage(rows, start, order, n=16):
    """Check a predicted arc, including two quiet blocks."""
    for j, site in enumerate(order, start):
        _check_block(rows, j, [site], [(site-1) % n, (site+1) % n])
    quiet = start + len(order)
    for j in (quiet, quiet + 1):
        _check_block(rows, j, [], [])
    assert rows[3*quiet:3*quiet+3] == rows[3*quiet+3:3*quiet+6]


def _scaled(rows, block, sites):
    return [27 * rows[3*block+1][1][f"V{i}"] for i in sites]


def checks():
    result = {}
    forward = film_trace(16, False, 3, 6, 1, 22)
    reverse = film_trace(16, False, 24, 12, 1, 22)
    shifted = film_trace(16, False, 6, 12, 1, 22)
    _passage(forward, 6, range(2, 16))
    _passage(reverse, 6, [(2-j) % 16 for j in range(14)])
    _passage(shifted, 6, [(3+j) % 16 for j in range(14)])
    assert [group for group, _ in forward[18:22]] == [group for group, _ in reverse[18:22]]
    pair = [-20, Fraction(3, 7)]
    assert _scaled(forward, 7, [1, 3]) == _scaled(reverse, 7, [3, 1]) == pair
    result["next_middle"] = {"01-12": 3, "34-23": 1, "12-23": 4}
    result["z_at_1_3"] = [str(x) for x in pair]

    before = film_trace(16, False, 3, 6, 20, 22)
    edge = film_trace(16, False, 3, 6, 21, 23)
    _passage(before, 6, range(2, 16))
    _passage(edge, 6, [*range(2, 16), 0])
    assert _scaled(before, 20, [0]) == [0]
    assert _scaled(edge, 6, [0, 1, 3]) == [0, -21, Fraction(-4, 7)]
    assert _scaled(edge, 7, [2]) == [Fraction(-39, 7)]
    rounded = film_trace(16, True, 3, 6, 20, 23)
    _passage(rounded, 6, [*range(2, 16), 0])
    assert rounded[61][1]["V0"] == Fraction(1, 80313433200)
    result["endpoint_0"] = {"k20": False, "k21": True,
                            "k20_grid_drive": str(rounded[61][1]["V0"])}
    for grid, start in ((False, 7), (True, 8)):
        larger = film_trace(20, grid, 3, 6, 25, start + 21)
        _passage(larger, start, [*range(2, 20), 0], 20)
        assert all(len(group) > 2 for group, _ in larger[1:3*start:3])
    result["n20_k25_first"] = {"ideal": 8, "grid": 9}

    events = []
    for k, start, after in ((25, 7, Fraction(-13, 7)), (26, 7, Fraction(-3, 5)),
                            (27, 8, Fraction(-121, 10))):
        rows = film_trace(16, False, 3, 6, k, start + 17)
        _check_block(rows, start, [2], [1, 3])
        _check_block(rows, start+1, [3], [2, 4])
        assert _scaled(rows, start+1, [2]) == [after]
        assert _scaled(rows, start+2, [2]) == [after + 1]
        if k == 26:
            _check_block(rows, start+2, [2, 4], [3])
            _passage(rows, start+3, [])
        else:
            _passage(rows, start, [*range(2, 16), 0] if k == 25 else range(2, 16))
        events.append(dict(k=k, first=start+1, z2=str(after+1),
                           middle=[2, 4] if k == 26 else [4]))
    result["delays"] = events

    for film, marks in ((forward, [1, 0]), (reverse, [3, 4]), (edge, [1])):
        copy = marked_trace(16, 2, marks, len(film)//3 - 6)
        assert [group for group, _ in copy] == [group for group, _ in film[18:]]
        assert _scaled(copy, 0, [2]) == [Fraction(5, 8)] != _scaled(film, 6, [2])
    _check_block(marked_trace(16, 2, [], 2), 1, [1, 3], [2])
    _passage(marked_trace(16, 2, [1, 3], 3), 0, [2])
    result["marked_matches_visits"] = [len(film)-18 for film in (forward, reverse, edge)]

    ordinary = film_trace(16, False, 3, 6, 290, 30)
    visual = tuple(f"V{i}" for i in range(16))
    prefix = _ref["reference"](16, False, 3, 6, None)
    altered = _ref["_replay"](16, False, prefix, (("", visual),)*580 +
                              (("a", ()), ("a", visual), ("p", visual))*30)[-90:]
    for j in range(29):
        assert altered[3*j+1][0] == ordinary[3*j+1][0]
        assert altered[3*j+2][0] == ordinary[3*j+2][0] | {"p"}
        if j >= 7:
            _check_block(ordinary, j, [0, 2], [1])
    assert _scaled(ordinary, 29, [1]) == [-21]
    assert _scaled(altered, 29, [1]) == [1]
    assert ordinary[88][0] == {"a", "V2"}
    assert altered[88][0] == {"a", "V1", "V2"}
    result["k290_middle_30"] = {"ordinary": [2], "p_every_third": [1, 2]}

    long = film_trace(16, False, 3, 6, 414, 41)
    _check_block(long, 38, [2], [1, 3])
    _check_block(long, 39, [3], [0, 2, 4])
    _check_block(long, 40, [0, 2, 4], [])
    drive = long[3*39+2][1]["V0"]
    assert drive == Fraction(121, 315)
    result["k414_third_40_drive_0"] = str(drive)
    return result


if __name__ == "__main__":
    print(json.dumps(checks(), sort_keys=True))

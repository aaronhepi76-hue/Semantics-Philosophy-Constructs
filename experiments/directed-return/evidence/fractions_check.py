"""Replay ordinary contacts from the film onward using fractional pulse histories."""

import json
from fractions import Fraction
from pathlib import Path
from runpy import run_path


_ref = run_path(str(Path(__file__).with_name("twelve_reference.py")))


def trace(n, rounded, old, new, k, side_phase, length, blocks):
    """Return only the contacts in the supplied blocks. There is no prelude."""
    if k < 0 or (side_phase and k == 0) or blocks < 0 or length not in (2, 3):
        raise ValueError("invalid steady cut or block schedule")
    film = _ref["reference"](n, rounded, old, new, None)
    visual = tuple(f"V{j}" for j in range(n))
    steady = ("", visual)
    visits = 2 * k - int(side_phase)
    block = (("a", ()), ("a", visual), steady)[:length]
    history = _ref["_replay"](n, rounded, film, (steady,) * visits + block * blocks)
    return [(set(group), drives) for group, drives in history[len(film) + visits:]]


def checks():
    """Compare selected complete schedules with hand predictions."""
    result = []
    for n, rounded, k, centre, step, widths in (
        (16, False, 1, 1, 1, [14] * 6),
        (16, False, 1, 1, -1, [14] * 6),
        (16, False, 1, 3, -1, [14] * 6),
        (16, True, 1, 3, -1, [14] * 6),
        (16, False, 21, 1, 1, [14] * 6),
        (16, True, 21, 1, 1, [15] + [14] * 5),
        (16, False, 26, 1, 1, [15] * 7),
        (16, False, 27, 1, 1, [15] * 7 + [2]),
        (25, False, 35, 0, 1, [24] * 10),
    ):
        old, new = ((1 << centre) | (1 << ((centre + r * step) % n)) for r in (-1, 1))
        o, i, u, x = (f"V{(centre + r * step) % n}" for r in (-1, 0, 1, 2))
        outside = {f"V{j}" for j in range(n)} - {o, i, u}
        expected = {n - 1: outside | {o, u}, n - 2: outside | {u}, 2: {o, u}, 1: {u}}
        args = n, rounded, old, new, k
        event = len(widths) + 1
        short = trace(*args, False, 2, event + 1)
        long = trace(*args, False, 3, event)
        assert short == trace(*args, True, 2, event + 1)
        assert long == trace(*args, True, 3, event)
        assert short[:-2] == [row for j, row in enumerate(long) if j % 3 != 2]
        assert short[-1][0] == {"a"}
        for j, width in enumerate(widths + [1]):
            reset, middle, third = long[3 * j:3 * j + 3]
            assert reset == ({"a"}, {})
            assert middle[0] == expected[width] | {"a"}
            assert third[0] == ({i, x} if width == 1 else {i} if width == 2 else set())
        before, after = long[-2][1], long[-1][1]
        if k == 1 and not rounded:
            assert (before[x], before[u], after[x]) == (
                Fraction(-8, 378), Fraction(6, 378), Fraction(34, 9)
            )
        if k == 21:
            assert long[1][1][o] == (Fraction(1, 80313433200) if rounded else 0)
        if k in (26, 27):
            assert long[22][1][o] == Fraction(-3 if k == 26 else 2, 135)
            assert after[x] == 4 - Fraction(1, 7) - Fraction(2, 45) - Fraction(1, 27)
        if k == 35:
            assert before[o] == before[x] == short[-1][1][u] == 0
        result.append(dict(n=n, rounded=rounded, old=old, new=new, k=k,
                           block=event, x=x, drive=str(after[x])))

    zero = trace(16, False, 3, 6, 0, False, 2, 7)
    assert all(drives["V2"] == drives["V3"] for _, drives in zero[1::2])
    assert [len(active) - 1 for active, _ in zero[1::2]] == [14] * 6 + [0]
    return {"events": result, "no_delay_silent_block": 7}


if __name__ == "__main__":
    print(json.dumps(checks(), sort_keys=True))

"""Use two marks together, after the compared lower tables have converged."""
from itertools import product
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from cut import before, TAILS, state
from one_path import cases, advance, record


def lamp(strip, align=True):
    """Only retained marks. An unavailable frame prevents the operation."""
    if len(strip.past) < 2 or "?" in strip.past[-2:]:
        return "?"
    old, current = strip.past[-2:]
    if not align:
        return int("*" in old and "*" in current)
    return int(any(a == b == "*" for a, b in zip(old, current, strict=True)))


def run(t, u):
    stores, lower, ordinary = [], [], []
    for tail in TAILS:
        m, c, a, _ = before(tail, "three")
        for h in (t, u):
            primary, extra = advance(m, h)
            c.accept(primary)
            a.accept(extra)
        ordinary.append(c.repeat())
        lower.append(state(m))
        stores.append(a)
    assert lower[0] == lower[1]
    old = [s.past[-2] for s in stores]
    current = stores[0].past[-1]
    assert current == stores[1].past[-1]
    initial = tuple(map(lamp, stores))
    coarse = tuple(lamp(s, False) for s in stores)
    exchanged, covered, missed = [], [], []
    for i, s in enumerate(stores):
        s.past[-2] = old[1-i]
        exchanged.append(lamp(s))
        s.past[-2] = old[i]
        assert lamp(s) == initial[i]
        s.past[-2] = "." * 9
        covered.append(lamp(s))
        s.past[-2] = "?"
        missed.append(lamp(s))
        s.past[-2] = old[i]
        assert lamp(s) == initial[i] and s.past[-1] == current
    assert tuple(exchanged) == initial[::-1]
    assert covered == [0, 0] and missed == ["?", "?"]
    return (int(ordinary[0] == ordinary[1]), *old, current, *initial, *coarse,
            *exchanged, *covered, *missed, *map(lamp, stores))


def rows():
    yield ("T", "U", "old_comparison_histories_agree", "first_saved", "second_saved",
           "new_both", "first", "second", "coarse_first", "coarse_second",
           "swap_first", "swap_second", "blank_first", "blank_second",
           "miss_first", "miss_second", "restore_first", "restore_second")
    inputs = cases()
    for i, j in product(range(18), repeat=2):
        t, t_pair, _ = inputs[i]
        u, u_pair, _ = inputs[j]
        data = run(t, u)
        # Examiner checks the age consequences independently of the lamp.
        both = set(t_pair) & set(u_pair)
        assert data[4:6] == (int(4 in both), int(5 in both))
        assert data[0] == (5 not in t_pair)
        yield (i, j, *data)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use assertions. No arguments to replay.")
    data = record(rows())
    path = ROOT/"lamp.csv"
    if sys.argv[1:]:
        with path.open("xb") as f:
            f.write(data)
    else:
        assert path.read_bytes() == data
    print("Checked the use of two successive marks across", len(data.splitlines())-1, "schedule pairs.")

"""Check the two lamps directly from opening and arrival times, including the offline copy."""
from collections import Counter
import csv
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "experiments/one-path/evidence"
PAGE = ROOT / "reports/passage/Read.html"


def ages(openings, returns, *unused):
    arrived = returns.index("1")
    result = frozenset(arrived - i for i, event in enumerate(openings) if event != ".")
    assert len(result) == 2 and all(1 <= age <= 9 for age in result)
    return result


def rows(filename, *fields):
    with (EVIDENCE / filename).open(newline="", encoding="utf8") as f:
        data = list(csv.DictReader(f))
    result = {tuple(r[key] for key in fields): r for r in data}
    assert len(result) == len(data)
    return result


def strip(numbers):
    return "".join("*" if tick in numbers else "." for tick in range(1, 10))


def pair(numbers):
    return "".join(map(str, sorted(numbers)))


def bit(condition):
    return "1" if condition else "0"


def check():
    before = json.loads((EVIDENCE / "before.json").read_text(encoding="utf8"))
    left, right = (before["three-" + tail] for tail in ("CBCA", "CCBA"))
    assert left["cycles"] == right["cycles"]
    x, y = [[ages(*trace) for trace in row["contacts"][-3:]] for row in (left, right)]
    assert x[0] == y[1] and y[0] == x[1] and x[2] == y[2] == {4, 5}
    assert x[1] & x[2] == {4} and y[1] & y[2] == {5}

    pairs = {n: ages(r["immediate"], r["received"])
             for (n,), r in rows("starts.csv", "episode").items()}
    paths = rows("paths.csv", "T", "U")
    lamps = rows("lamp.csv", "T", "U")
    assert len(pairs) == 18 and len(set(pairs.values())) == 15
    assert set(paths) == set(lamps) == set(product(pairs, repeat=2))
    unique, routes, silent_difference, display = {}, {}, set(), {}
    for key, r in lamps.items():
        t, u = (pairs[i] for i in key)
        line = paths[key]
        first, second = x[1] & x[2] & t, y[1] & y[2] & t
        now = x[2] & t & u
        marks = [strip(s) for s in (first, second, now)]
        assert marks == [r["first_saved"], r["second_saved"], r["new_both"]]
        assert marks == [line[k] for k in ("ages_left", "ages_right", "ages_after_U")]
        old = tuple("1" if 5 in s else "-" for s in (first, second, now))
        assert tuple(line[k] for k in ("old_left", "old_right", "old_after_U")) == old
        assert r["old_comparison_histories_agree"] == bit(old[0] == old[1])
        route = "old" if old[0] != old[1] else "added only" if first != second else "neither"
        assert routes.setdefault(t, route) == route

        # The latest earlier pair is {4,5}. Each lamp has only one possible earlier tick.
        lit = "".join(bit(k in t and k in u) for k in (4, 5))
        any_tick = "".join(bit(k and now) for k in (first, second))
        assert lit == r["first"] + r["second"] == r["restore_first"] + r["restore_second"]
        assert lit[::-1] == r["swap_first"] + r["swap_second"]
        assert r["blank_first"] + r["blank_second"] == "00"
        assert r["miss_first"] + r["miss_second"] == "??"
        assert r["coarse_first"] + r["coarse_second"] == any_tick
        assert unique.setdefault((t, u), lit) == lit
        if old == ("-", "-", "-") and lit[0] != lit[1]:
            silent_difference.add((t, u))
        values = marks + list(lit + any_tick + lit[::-1] + "00??" + lit)
        assert display.setdefault(pair(t), {}).setdefault(pair(u), values) == values

    assert Counter(routes.values()) == {"old": 6, "added only": 5, "neither": 4}
    assert len(unique) == 225 and Counter(unique.values()) == {"00": 154, "10": 35, "01": 35, "11": 1}
    assert len(silent_difference) == 30
    assert all(4 in t & u and 5 not in t for t, u in silent_difference)
    assert Counter(light for (t, u), light in unique.items() if 5 not in t) == {"10": 30, "00": 105}
    prefix = "const lamps="
    (data,) = [s[len(prefix):] for s in PAGE.read_text(encoding="utf8").splitlines()
               if s.startswith(prefix)]
    assert json.loads(data.removesuffix(";")) == display
    print("Matched 324 schedule pairs, six settings and all displayed lamp data.")
    print("Of 15 first pairs, 6 differ through the old comparison, 5 through the added report alone and 4 through neither.")
    print("Of 225 distinct pairs of additions, 35 light the first lamp alone, 35 the second alone, 1 both and 154 neither.")
    print("In 30 cases the lamps differ while both old comparisons remain silent on both occasions.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check()

"""Check the stored paths and lamps using run lengths derived from physical timings."""
from collections import Counter
from csv import DictReader
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AGES = range(1, 10)


def rows(name):
    with (ROOT / name).open(newline="", encoding="ascii") as handle:
        return list(DictReader(handle))


def pair(code):
    return frozenset(map(int, code))


def step(state, addition):
    return tuple(min(3, k + 1) if a in addition else 0
                 for a, k in zip(AGES, state, strict=True))


def run(history):
    state = (0,) * 9
    for event in history:
        state = step(state, event)
    return state


def report(state):
    return frozenset(i for i, k in zip(AGES, state, strict=True) if k == 3)


def marks(ages):
    return "".join("*" if i in ages else "." for i in AGES)


def activity(schedules):
    paths, lamps = rows("paths.csv"), rows("lamp.csv")
    assert len(paths) == len(lamps) == 324
    keys = set(product(range(18), repeat=2))
    histories = [run(map(pair, seq.split())) for seq in ("56 46 45", "46 56 45")]
    for row, lamp in zip(paths, lamps, strict=True):
        i, j = int(row["T"]), int(row["U"])
        assert (i, j) == (int(lamp["T"]), int(lamp["U"]))
        keys.remove((i, j))
        at_t = [step(s, schedules[i]) for s in histories]
        at_u = [step(s, schedules[j]) for s in at_t]
        assert at_u[0] == at_u[1]
        new = report(at_u[0])
        assert marks(new) == row["ages_after_U"] == lamp["new_both"]
        assert row["old_after_U"] == ("1" if 5 in new else "-")
        for k, (side, label) in enumerate((("left", "first"), ("right", "second"))):
            saved = report(at_t[k])
            assert marks(saved) == row["ages_" + side] == lamp[label + "_saved"]
            assert row["old_" + side] == ("1" if 5 in saved else "-")
            assert int(lamp[label]) == bool(saved & new)
            assert int(lamp["coarse_" + label]) == bool(saved and new)
            assert int(lamp["swap_" + label]) == bool(report(at_t[1-k]) & new)
            assert lamp["blank_" + label] == "0" and lamp["miss_" + label] == "?"
            assert lamp["restore_" + label] == lamp[label]
        assert int(lamp["old_comparison_histories_agree"]) == (row["old_left"] == row["old_right"])
    assert not keys


def copies(pairs):
    states = sorted({run(h) for h in product(pairs, repeat=3)})
    assert len(states) == 129 and {s[4] for s in states} == set(range(4))
    paths = {}
    for t, u in product(pairs, repeat=2):
        paths[t, u] = [(report(s), report(step(s, t)), report(step(step(s, t), u)))
                       for s in states]
    recorded = rows("paths-on-copies.csv")
    assert len(recorded) == 225
    assert {(pair(r["T"]), pair(r["U"])) for r in recorded} == paths.keys()
    for r in recorded:
        t, u = pair(r["T"]), pair(r["U"])
        actual = paths[t, u]
        assert len(set(actual)) == int(r["patterns_age_report"])
        assert len({tuple(5 in x for x in answers) for answers in actual}) == int(r["patterns_old"])
        assert [(x, y, z & u) for x, y, z in paths[t, t]] == actual

    # Compare the actual response lists from the separate copies, without
    # assuming that an observed union of first pairs determines the count.
    fixed = rows("fixed.csv")
    assert len(fixed) == 7
    for n, row in enumerate(fixed):
        counts = Counter()
        for panel in combinations(pairs, n):
            replies = zip(*(paths[t, t] for t in panel)) if panel else map(report, states)
            counts[len(set(replies))] += 1
        assert n == int(row["copies"])
        assert max(counts) == int(row["largest_pattern_count"])
        assert sum(counts.values()) == int(row["first_pair_sets"])
        assert counts[129] == int(row["sets_covering_all"])

    witnesses = {(int(r["age"]), r["history_one"], r["history_two"])
                 for r in rows("witnesses.csv")}
    assert len(witnesses) == 6 and {age for age, _, _ in witnesses} == {1, 2, 3, 7, 8, 9}
    for age, first, second in witnesses:
        histories = [tuple(map(pair, ("45 56 " + text).split())) for text in (first, second)]
        assert histories[0][-1] == histories[1][-1]
        for n in (3, 4, 5):
            assert len({report(run(h[:n])) for h in histories}) == 1
        left, right = (states.index(run(h)) for h in histories)
        assert all((p[left] != p[right]) == (age in t) for (t, u), p in paths.items())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    schedules = []
    for r in rows("starts.csv"):
        gap = int(r["gap"])
        early = int(r["d"]) + gap * (r["source"] == "L")
        assert int(r["episode"]) == len(schedules)
        schedules.append(frozenset((early, early - gap)))
    alphabet = sorted(set(schedules), key=sorted)
    assert len(schedules) == 18 and len(alphabet) == 15
    activity(schedules)
    copies(alphabet)
    print("Checked 324 lamp pairs and controls, 225 paths, fixed sets and six witnesses.")

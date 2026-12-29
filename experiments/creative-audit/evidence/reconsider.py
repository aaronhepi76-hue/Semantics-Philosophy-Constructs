"""K1. Recalculate capabilities of the finite records. No simulated learner."""
from collections import defaultdict
import csv
from itertools import product
from pathlib import Path
import sys


def records(file):
    with file.open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def ages(row):
    # Work from ticks available at the receiver, including the time of the outgoing pulse.
    opens = [i for i, x in enumerate(row["immediate"]) if x != "."]
    arrival, returned = (i for i, x in enumerate(row["received"]) if x != ".")
    assert len(opens) == 2 and opens[1] < arrival and returned - arrival == 4
    assert [i for i, x in enumerate(row["sent"]) if x != "."] == [arrival]
    return tuple(arrival - t for t in opens)


def key(row):
    return int(row["gap"]), row["source"], int(row["d"])


def links(at, allowed):
    return "".join(x for x, age in zip("EL", at) if age in allowed) or "-"


def calculate(pairs):
    s = list(records(pairs / "starts.csv"))
    ids = range(18)
    assert [int(row["episode"]) for row in s] == list(ids)
    tests = [key(row) for row in s]
    assert set(tests) == set(product((1, 2, 3), "EL", (4, 5, 6)))
    start = [frozenset(ages(row)) for row in s]
    by_pair = defaultdict(dict)
    probes = {}
    for n, row in enumerate(records(pairs / "later.csv"), 2):
        h = int(row["first"]), int(row["second"])
        assert h[0] in ids and h[1] in ids
        probe = tests.index(key(row))
        signals = tuple(row[k] for k in ("immediate", "received", "sent"))
        assert probes.setdefault(probe, signals) == signals
        current = start[h[0]] & start[h[1]]
        assert row["kept"] == (" ".join(map(str, sorted(current))) or "-")
        assert ages(row) == ages(s[probe])
        assert row["links"] == links(ages(row), current)
        assert probe not in by_pair[h]
        by_pair[h][probe] = (row["links"], n)
    assert set(by_pair) == set(product(ids, repeat=2))
    assert all(set(v) == set(ids) for v in by_pair.values())
    answers = {h: tuple(r[k][0] for k in ids) for h, r in by_pair.items()}
    demands = set(), set(), set()
    equiv = {}
    for (i, j), now in answers.items():
        # If the first example is suppressed, j alone gives the same ages as j twice.
        omit1, omit2 = answers[j, j], answers[i, i]
        assert omit1 == tuple(links(ages(row), start[j]) for row in s)
        assert omit2 == tuple(links(ages(row), start[i]) for row in s)
        common = start[i] & start[j]
        assert equiv.setdefault(common, now) == now
        for k in ids:
            assert set(now[k]) - {"-"} <= set(omit1[k]) & set(omit2[k])
        for length, group in enumerate(demands, 1):
            group.add((now, omit1, omit2)[:length])
    assert len(equiv) == len(set(equiv.values()))
    print("Ordinary link entries checked:", len(answers) * len(ids))
    print("Different single-example age sets:", len(set(start)))
    print("Possible ages:", sorted(set().union(*start)))
    print("Possible singleton intersections:", sorted(next(iter(c)) for c in equiv if len(c) == 1))
    print("Distinct complete answer patterns (current, also omit first, also omit either):",
          [len(d) for d in demands])
    assert [len(d) for d in demands][::2] == [23, 225]
    assert 23 < len(demands[1]) < 225
    print("Witness. Tuples give (links, line of later.csv including header).")
    for j, expected in [(2, "L"), (10, "E")]:
        assert start[1] & start[j] == {5}
        a, b = (tests.index((1, origin, 6)) for origin in "EL")
        order = (by_pair[1, j][a], by_pair[1, j][b], by_pair[j, j][b])
        assert tuple(v[0] for v in order) == ("L", "-", expected)
        print((1, j), sorted(start[1]), sorted(start[j]), "use, other probe, omit first + other probe", order)
    # Check the finite closure used in the proof for arbitrary extra examples in this family.
    for state, addition in product(equiv, start):
        smaller = state & addition
        assert smaller <= state and smaller in equiv
        assert state or not smaller
    print("Same-pulse additions are closed on these records. The empty intersection stays empty.")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run with assertions enabled and the path to the pairs directory.")
    calculate(Path(sys.argv[1]))

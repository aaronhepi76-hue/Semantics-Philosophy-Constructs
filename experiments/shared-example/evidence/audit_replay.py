"""Rebuild the endpoint relation from intersections and count compatible messages."""
from collections import Counter
from csv import DictReader
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / name).open(newline="", encoding="ascii") as handle:
        return list(DictReader(handle))


def ages(immediate, received, *_):
    t = received.index("1")
    return frozenset(t - immediate.index(c) for c in "01")


def digits(label):
    return frozenset(int(c) for c in label if c != "-")


def earlier(schedules):
    prior = json.loads((ROOT / "before.json").read_bytes())
    cases = set(product(schedules, repeat=2))
    for r in rows("lamp.csv"):
        cases.remove((r["T"], r["U"]))
        t, u = schedules[r["T"]], schedules[r["U"]]
        for name, side in (("three-CBCA", "first"), ("three-CCBA", "second")):
            p, q = map(lambda c: ages(*c), prior[name]["contacts"][-2:])
            left, right = p & q & t, q & t & u
            for s, field in ((left, side + "_saved"), (right, "new_both")):
                assert s <= {4, 5} and (4 in s) == ((5 in s) != (len(s) == 1))
                assert r[field] == "".join("*" if j in s else "." for j in range(1, 10))
            assert bool(left & right) == int(r[side])
    assert not cases


def signals(possible, counts, far):
    prefix = "far" if far else "near"
    messages, combined = {}, {}
    for r in rows("first.csv"):
        s = digits(r["report"])
        assert s in possible and int(r["five"]) == (5 in s)
        token = r[prefix + "_extra"], int(r["five"])
        assert messages.setdefault(s, token) == token
        assert combined.setdefault(token, r[prefix]) == r[prefix]
    assert messages.keys() == possible
    assert len(set(combined.values())) == (21 if far else 6)
    answers = {}
    for a, b in counts:
        key = messages[a], messages[b]
        assert answers.setdefault(key, bool(a & b)) == bool(a & b)

    def forced(a, b):
        return any((a, x) in counts and (b, x) in counts and bool(a & x) != bool(b & x)
                   for x in possible)

    distinct = ({s - {1, 9} for s in possible} if far else
                set(map(digits, ("-", "3", "4", "5", "6", "46"))))
    no_five = {s for s in distinct if 5 not in s}
    with_five = {s for s in distinct if 5 in s} if far else {digits("5"), digits("45")}
    for group in (distinct, no_five, with_five):
        assert group <= possible and all(forced(x, y) for x, y in combinations(group, 2))
    assert len(distinct) == len(set(combined.values()))
    assert len(combined) == len(no_five) + len(with_five)
    assert len({label for label, _ in combined}) == max(len(no_five), len(with_five))
    if far:
        return

    singles = {k: frozenset((k,)) for k in range(2, 9)}
    assert all(forced(x, y) for x in singles.values() for y in (digits("-"), digits("46")))
    valid = set()
    for a, b, c in product(range(3, 7), repeat=3):
        colour = dict(zip(singles.values(), (a, 3, 4, 5, 6, b, c), strict=True))
        if any(colour[x] == colour[y] and forced(x, y) for x, y in combinations(colour, 2)):
            continue
        for x, y in counts:
            both = bool(x and y)
            same = both and (len(x) == 2 or len(y) == 2 or colour[x] == colour[y])
            assert same == bool(x & y)
        valid.add((a, b, c))
    assert valid == {(3, 3, 3), (3, 3, 4), (6, 3, 3), (6, 3, 4)}


def compare(pairs):
    # Count the intersection of each segment by length. The two outside
    # segments vary independently of the shared middle segment.
    pool = [Counter({frozenset(range(1, 10)): 1})]
    for _ in range(3):
        current = Counter()
        for s, weight in pool[-1].items():
            for p in pairs:
                current[s & p] += weight
        pool.append(current)
    possible = set(pool[3])
    assert len(possible) == 23
    local = [{p & q for q in pairs} for p in pairs]
    near = set().union(*(set(product(group, repeat=2)) for group in local))
    recorded = rows("deliveries.csv")
    for d in (1, 2, 3):
        counts = Counter()
        for x, y, z in product(pool[d], pool[d], pool[3-d]):
            counts[x & z, y & z] += pool[d][x] * pool[d][y] * pool[3-d][z]
        assert sum(counts.values()) == 15 ** (3 + d)
        assert set(counts) == (near if d < 3 else set(product(possible, repeat=2)))
        expected = {(digits(r["first"]), digits(r["second"])): int(r["sequences"])
                    for r in recorded if int(r["skipped"]) == d - 1}
        assert counts == expected
        assert all(counts[x, y] == counts[y, x] for x, y in counts)
        signals(possible, counts, d == 3)
        print("Additions", d, "sequences", sum(counts.values()), "report pairs", len(counts))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    schedules = {r["episode"]: ages(r["immediate"], r["received"]) for r in rows("starts.csv")}
    assert len(schedules) == 18 and len(set(schedules.values())) == 15
    earlier(schedules)
    compare(set(schedules.values()))

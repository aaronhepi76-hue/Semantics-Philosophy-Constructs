"""Check the records without importing either sender or either reader."""
from collections import Counter, defaultdict
from csv import DictReader
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIVE = 1 << 5


def load(filename):
    with (HERE / filename).open(newline="", encoding="ascii") as source:
        return list(DictReader(source))


def mask(text):
    return sum(1 << int(c) for c in text if c.isdigit())


def alphabet():
    # Use gaps and the physical travel duration, independently of the received time streams.
    result = set()
    for row in load("starts.csv"):
        gap = int(row["gap"])
        t = int(row["d"]) + (gap if row["source"] == "L" else 0)
        result.add((1 << t) | (1 << (t - gap)))
    assert len(result) == 15
    return sorted(result)


def actual(history, skipped, pairs):
    p = list(map(mask, history.split()))
    assert len(p) == skipped + 4 and set(p) <= set(pairs)
    return (p[0] & p[1] & p[2], p[-3] & p[-2] & p[-1])


def totals(pairs, skipped):
    # Enumerate every sequence, without a test for compatibility of endpoint reports.
    result = Counter()
    for h in product(pairs, repeat=skipped + 4):
        result[h[0] & h[1] & h[2], h[-3] & h[-2] & h[-1]] += 1
    return result


def main():
    pairs = alphabet()
    signals, initial = {}, set()
    for r in load("first.csv"):
        x, y, z = h = tuple(mask(r[k]) for k in "xyz")
        a = x & y & z
        assert mask(r["report"]) == a and int(r["five"]) == bool(a & FIVE)
        initial.add(h)
        for key in ("near", "far"):
            for extra in (False, True):
                name = key + ("_extra" if extra else "")
                token = (r[name], bool(a & FIVE) if extra else None)
                assert signals.setdefault((a, name), token) == token
    assert initial == set(product(pairs, repeat=3))
    valid = {x & y & z for x, y, z in initial}
    assert len(valid) == 23
    for key, n in (("near", 6), ("near_extra", 5), ("far", 21), ("far_extra", 14)):
        assert len({signals[s, key][0] for s in valid}) == n
    for skipped in range(3):
        data, group = {}, defaultdict(set)
        for r in load("deliveries.csv"):
            if int(r["skipped"]) != skipped:
                continue
            a, b = actual(r["example"], skipped, pairs)
            assert (a, b) == (mask(r["first"]), mask(r["second"])) and (a, b) not in data
            data[a, b] = int(r["sequences"])
            outcome = bool(a & b)
            assert int(r["required"]) == outcome == int(r["far_rule"])
            for method in ("near", "near_extra", "far", "far_extra"):
                group[method, signals[a, method], signals[b, method]].add(outcome)
            if skipped < 2:
                assert int(r["near_rule"]) == outcome
        enumerated = totals(pairs, skipped)
        assert data == enumerated
        conflicts = {method for (method, _, _), outputs in group.items() if len(outputs) > 1}
        assert conflicts == ({"near", "near_extra"} if skipped == 2 else set())
        # Test whether cardinality plus the original signal can also do the job.
        short = defaultdict(set)
        for a, b in data:
            short[a.bit_count(), bool(a & FIVE), b.bit_count(), bool(b & FIVE)].add(bool(a & b))
        assert short[1, False, 1, False] == {False, True}
        forced, forced_no_five = set(), set()
        for r in load("forced.csv"):
            if int(r["skipped"]) != skipped:
                continue
            a, b = actual(r["history_A"], skipped, pairs)
            c, d = actual(r["history_B"], skipped, pairs)
            assert (a, c, b) == tuple(mask(r[k]) for k in ("first_A", "first_B", "same_second"))
            assert b == d and bool(a & b) != bool(c & d)
            assert bool(a & b) == int(r["answer_A"]) and bool(c & d) == int(r["answer_B"])
            forced.add(frozenset((a, c)))
            no_five = not ((a | c) & FIVE)
            assert no_five == int(r["both_without_five"])
            if no_five:
                forced_no_five.add(frozenset((a, c)))
        sizes = (6, 5) if skipped < 2 else (21, 14)
        for cases, size in zip((forced, forced_no_five), sizes):
            states = set.union(set(), *cases)
            assert len(states) == size
            assert {frozenset(p) for p in combinations(states, 2)} == cases
        print("Skipped", skipped, "verified", sum(data.values()), "sequences and", len(data),
              "report pairs. Necessary and sufficient message counts", *sizes)
    print("Every forced distinction has an actual common second report. Cardinality and five fail together.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    main()

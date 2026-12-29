"""Follow-up. Which singles must share a message even if labels and readers are redesigned?"""
import csv
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    with (HERE / name).open(newline="", encoding="ascii") as f:
        return list(csv.DictReader(f))


def lamp(a, b):
    return "-" not in (a, b) and (a == b or "D" in (a, b))


def token(s, singles, trim=False):
    if trim:
        s = s.strip("19")
    return singles[s] if s in singles else "-" if s == "-" else "D"


def check():
    data = load("deliveries.csv")
    relation = [{(r["first"], r["second"]): int(r["required"]) for r in data
                 if int(r["skipped"]) == i} for i in range(3)]
    near, once, far = relation
    assert near == once and len(near) == 149 and len(far) == 529
    reports = sorted({a for a, _ in far})
    singles = "2345678"

    def force(row, a, b):
        return any((a, t) in row and (b, t) in row and row[a, t] != row[b, t] for t in reports)

    def good(row, family):
        return all(force(row, a, b) for a, b in combinations(family, 2))

    # All six labels are already used. Name them after these first reports.
    anchors = ("-", "3", "4", "5", "6", "46")
    assert good(near, anchors)
    assert all(force(near, a, b) for a in singles for b in ("-", "46"))
    choices = []
    for labels in product(anchors, repeat=3):
        assignment = dict(zip(anchors + ("2", "7", "8"), anchors + labels))
        if any(assignment[a] == assignment[b] and force(near, a, b)
               for a, b in combinations(assignment, 2)):
            continue
        # Extend every surviving assignment to an actual symmetric code and reader.
        code = {s: token(s, {i: assignment[i] for i in singles}) for s in reports}
        assert len(set(code.values())) == 6
        assert all(lamp(code[a], code[b]) == v for (a, b), v in near.items())
        choices.append(code)
    assert len(choices) == 4
    print("All labels for 2, 7 and 8 with 3, 4, 5, 6 fixed",
          [tuple(c[i] for i in "278") for c in choices])
    merged = [(a, b) for a, b in combinations(singles, 2) if all(c[a] == c[b] for c in choices)]
    assert merged == [("3", "7")]
    print("Only forced merger of singles", merged)
    # Reversing the history makes the same argument for the other end.
    assert all(near[a, b] == near[b, a] for a, b in near)
    assert near["3", "3"] == near["7", "7"] == 1 and far["3", "7"] == 0
    assert ("3", "7") not in near
    # A seventh value shows that the six-value limit is consequential.
    split = {**choices[0], "7": "7"}
    assert len(set(split.values())) == 7
    assert all(lamp(split[a], split[b]) == v for (a, b), v in near.items())
    assert not lamp(split["3"], split["7"])
    print("Seven values can separate three from seven and preserve every short result.")

    for i, row in enumerate((near, far)):
        absent = list(anchors) if not i else [s for s in reports if "1" not in s and "9" not in s]
        absent = [s for s in absent if "5" not in s]
        present = ["5", "45"] if not i else [s for s in reports if "5" in s]
        assert good(row, absent) and good(row, present)
        extra = ("near" if not i else "far") + "_extra"
        seen = {(r[extra], r["five"]) for r in load("first.csv")}
        assert len(seen) == len(absent) + len(present)
        assert len({x for x, _ in seen}) == max(len(absent), len(present))
        print("No five", len(absent), "with five", len(present), "joint values", len(seen))

    # The same lamp rule with two different ways of grouping the inputs.
    original = choices[0]
    rival = {s: token(s, dict(zip(singles, "6345634")), True) for s in reports}
    for code in (original, rival):
        assert len(set(code.values())) == 6
        assert all(lamp(code[a], code[b]) == v for (a, b), v in near.items())
        bins = {}
        for (a, b), value in far.items():
            bins.setdefault((code[a], code[b]), set()).add(value)
        ambiguous = sum(len(v) == 2 for v in bins.values())
        assert ambiguous == (10 if code is original else 12)
        different = sum(lamp(code[a], code[b]) != v for (a, b), v in far.items())
        assert different == (270 if code is original else 242)
        print("After expiry, message pairs requiring both answers", ambiguous,
              "different answers on underlying report pairs", different)
    for a, b, x, y in (("2", "7", 1, 0), ("2", "6", 0, 1), ("3", "7", 1, 1)):
        assert far[a, b] == 0
        assert lamp(original[a], original[b]) == x and lamp(rival[a], rival[b]) == y
        example = next(r["example"] for r in data if r["skipped"] == "2" and
                       (r["first"], r["second"]) == (a, b))
        print(a, b, "require off. Original", x, "rival", y, "history", example)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    check()

"""Regroup saved records. No new recipient, tasks, or training.

Run with Python 3.10 or newer, with assertions enabled.
The examiner's paths below are for checking the record only.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import gzip
import json


ROOT = Path(__file__).resolve().parent / "records"
HASHES = {
    "motion.jsonl.gz": "df47bdd88d70b8c78b068f23d7035aa58dfc08e7a3913748644c0856c0c0d0e0",
    "motion_levels.jsonl.gz": "22dc8c4ca80eee95552f3fa63439394cc8118c8b602a35d6b99b3003f61b46d7",
    "access.json": "17b0cc6ae44860bc9352d750f41f288ff5c79d8fd2f880e44036538919bce116",
    "moving.json": "31a0abfc4b80b7e59261bdedc3d1ae3b98d259866ef4eb3873c281ec0fed2f7c",
}


def freeze(value):
    return tuple(map(freeze, value)) if isinstance(value, list) else value


def load_lines(name):
    with gzip.open(ROOT / name, "rt", encoding="utf8") as inp:
        return [json.loads(line) for line in inp]


def views(field):
    a, b, c, d, e, f = field
    return ((a+b, c+d, e+f), (f+a, b+c, d+e))


def decode(row):
    """Independently recover the report and the retained state from complete paths.

    Each of the two paths starts at its own place in increasing order.
    The initially lower place has strength 1 and the other 3.
    Each later strength is 2. The examiner checks ALL possible routes.
    """
    reports, states = set(), set()
    tape = freeze(row["views"])
    for path in row["possible"]:
        assert len(path) == 4 and path[0][0] < path[0][1]
        for t, (i, j) in enumerate(path):
            assert i != j
            field = [0] * 6
            field[i], field[j] = (2, 2) if t else (1, 3)
            assert views(field) == tape[t]
        branch, memories = [], []
        for track, first in zip(zip(*path), (1, 3), strict=True):
            assert all((a-b) % 6 in (0, 1, 5) for a, b in zip(track, track[1:]))
            j = track[-1]
            mark = "above" if 2 * 3 > first + 4 else "below"
            visit = "again" if j in track[:-1] else "new"
            branch.append((j, 3, mark, visit))
            mask = sum(1 << p for p in set(track))
            memories.append((j, 4, first + 6, mask))
        reports.add(tuple(sorted(branch)))
        states.add(tuple(sorted(memories)))
    # The outward record includes the current readings. Every final level is 2.
    now = tuple(sorted((j, 2) for j in row["possible"][0][-1]))
    assert tuple(sorted(reports)) == freeze(row["observations"])
    return (now, tuple(sorted(reports))), (False, tuple(sorted(states)))


def movement():
    rows = load_lines("motion.jsonl.gz")
    pairs = [decode(row) for row in rows]
    assert len(rows) == len(set(freeze(r["views"]) for r in rows)) == 6441
    by_report, by_memory, by_both = defaultdict(set), defaultdict(set), Counter()
    counts = defaultdict(set)
    for row, (report, memory) in zip(rows, pairs, strict=True):
        by_report[report].add(memory)
        by_memory[memory].add(report)
        by_both[report, memory] += 1
        counts[report].add(len(row["possible"]))
    def multi(groups):
        return sum(len(g) > 1 for g in groups.values())
    assert (len(by_report), multi(by_report)) == (308, 244)
    assert (len(by_memory), multi(by_memory)) == (1230, 518)
    assert (len(by_both), sum(v > 1 for v in by_both.values())) == (1986, 973)
    assert Counter(tuple(sorted(g)) for g in counts.values() if len(g) > 1) == {
        (2, 4): 12, (4, 8): 6
    }
    assert pairs[2][0] == pairs[21][0]
    assert [len(rows[j-1]["possible"]) for j in (3, 22)] == [4, 2]
    print("All 6,441 distinct input sequences checked against their possible paths.")
    print("244 of 308 different last reports accompany more than one final state.")
    print("518 of 1,230 final states accompany more than one last report.")
    print("973 of 1,986 report and state pairs occur for multiple input sequences.")
    print("18 last reports allow different path counts across input sequences.")
    print("Rows 3 and 22 give the same report with 4 and 2 possible paths.")
    for name, number, places, visit, mask in [
        ("A", 4568, "1111", "again", 2), ("B", 5553, "0011", "again", 3),
        ("C", 5568, "0001", "new", 3), ("D", 5454, "0101", "again", 3)
    ]:
        row = rows[number-1]
        assert len(row["possible"]) == 1
        track, other = zip(*row["possible"][0])
        assert track == tuple(map(int, places)) and other == (3,)*4
        report, state = pairs[number-1]
        assert report == (((1, 2), (3, 2)), (((1, 3, "above", visit),
                                              (3, 3, "below", "again")),))
        assert state == (False, (((1, 4, 7, mask), (3, 4, 9, 8)),))
        print(name, number, "places", places, "report", visit, "kept", sorted(set(track)))


def other_comparisons():
    level_rows = load_lines("motion_levels.jsonl.gz")
    for i, start, on_return, if_new in [
        (1823, [1, 3], "above", "below"), (4739, [3, 1], "below", "above")
    ]:
        levels, (_, _, near) = level_rows[i-1]
        assert levels == [start, [2, 2], [2, 2], [2, 2]]
        assert {(part[0][2], part[0][3]) for part in near} == {
            (on_return, "again"), (if_new, "new")}
    print("The two alternatives at place 0 pair differently in rows 1823 and 4739.")
    missing = json.loads((ROOT / "access.json").read_text())["missing"]
    x, y = missing["first"], missing["second"]
    assert x["prior"] == y["prior"] and x["ordinary"] == y["ordinary"]
    assert x["after"] == y["after"] and x["more"] != y["more"]
    assert x["previous"] != y["previous"]
    assert [t[1] for t in x["previous"]] == [t[1] for t in y["previous"]]
    assert missing["earlier"] == [[1,2,3,3,2,1], [1,3,3,3,1,1]]
    for seq, record in zip(missing["earlier"], (x, y), strict=True):
        earlier = [dict(frame[0])[loc[0]] for frame, loc in
                   zip(record["previous"], missing["route"][:-1], strict=True)]
        assert seq == earlier and sum(seq) == 12
        assert record["additional"][0][1][-1] == (2 in seq)
        assert record["ordinary"][1][0][1] == [3, 6, "equal", "again"]
        print("Earlier", seq, "total", sum(seq), "old 2 read as 1", sum(seq)-seq.count(2))


def arithmetic():
    # These deductions widen or change the conditions. They are not new trials.
    six = [t for t in product((1, 2, 3), repeat=6) if sum(t) == 12]
    assert all(t.count(1) == t.count(3) for t in six)
    assert Counter(t.count(2) for t in six) == {0: 20, 2: 90, 4: 30, 6: 1}
    print("All 141 six-term sequences totalling 12 balance 1s and 3s.")
    print("Possible counts of 2 are 0, 2, 4 and 6.")
    # G is a counterexample constructed after inspecting E and F.
    E, F, G = [(1,2,3,3,2,1), (1,3,3,3,1,1), (3,2,2,2,2,1)]
    assert all(row in six for row in [E, F, G])
    assert set(E) == set(G) and set(E) != set(F)
    assert [sum(1 if x == 2 else x for x in t) for t in [E,F,G]] == [10,12,8]
    assert all((2 in t) == (sum(1 if x == 2 else x for x in t) < 12) for t in six)
    print("E and G have the same values present but different recalculated totals.")
    saved = json.loads((ROOT / "moving.json").read_text())["spatial"]["three"]
    first = ((1,1,1), (1,1,1))
    second = ((1,1,1), (3,0,0))
    fields = list(product(range(4), repeat=6))
    assert freeze(saved["views"]) == first
    assert [t for t in fields if views(t) == first] == list(freeze(saved["possible"]))
    assert len(saved["possible"]) == 2
    assert not any(views(t) == second for t in fields)
    print("All 4,096 fields checked. Two fit the first pair of views, none the second.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for name, digest in HASHES.items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    movement()
    other_comparisons()
    arithmetic()

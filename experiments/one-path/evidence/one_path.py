"""Second phase. A single subsequent history for each pair of recipients."""
import csv
from itertools import product
import io
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from apparatus import History
from prepare import read, further, encode
from cut import before, check, state, TAILS, MEMORY
from receiving import ports, Comparison, Intervals


def cases():
    trials = []
    with (ROOT/"starts.csv").open(newline="") as f:
        for x in csv.DictReader(f):
            h = History("01", "11", int(x["gap"]), "EL".index(x["source"]), int(x["d"]), 4, 0)
            r, sig = read(h)
            assert sig == (x["immediate"], x["received"], x["sent"])
            trials.append((h, tuple(e.age for e in r.entries), sig))
    return trials


def record(rows):
    handle = io.StringIO(newline="")
    csv.writer(handle, lineterminator="\n").writerows(rows)
    return handle.getvalue().encode("ascii")


def advance(m, history):
    r, _ = read(history)
    m.example(r)
    return ports(m, m.cycle())


def single(seal, kind, t, u, mode="normal"):
    assert mode in ("normal", "cross", "miss", "no-store", "restore")
    # The examiner pairs the runs for comparison and the marked cross only.
    lower, first, rich = [], [], []
    for tail in TAILS:
        m, c, a, snapshot = before(tail, kind, keep=mode != "no-store")
        original = seal[kind+"-"+tail]
        assert json.loads(encode(snapshot["cycles"])) == original["cycles"]
        assert json.loads(encode(snapshot["contacts"])) == original["contacts"]
        assert state(m) == original["private_table"]
        lower.append(m)
        first.append(c)
        rich.append(a)
    outgoing = [advance(m, t) for m in lower]
    same_storage = state(lower[0]) == state(lower[1])
    frames = outgoing.copy()
    if mode in ("cross", "restore"):
        frames.reverse()
        if mode == "restore":
            frames.reverse()
    if mode == "miss":
        frames = [(None, None)] * 2
    now = [(first[i].accept(f), rich[i].accept(g)) for i, (f, g) in enumerate(frames)]
    later = [advance(m, u) for m in lower]
    new_marks = [(first[i].accept(f), rich[i].accept(g)) for i, (f, g) in enumerate(later)]
    equal_after_u = state(lower[0]) == state(lower[1])
    assert equal_after_u and later[0] == later[1] and new_marks[0] == new_marks[1]
    # Only the strip is available to this later read.
    old = (first[0].repeat() != first[1].repeat(), rich[0].repeat() != rich[1].repeat())
    if mode == "no-store":
        assert all(x.repeat() == () for x in first + rich)
    return dict(sent=outgoing, marks=now, storage_equal=same_storage,
                after=new_marks[0], stored=old)


def main_cases(seal):
    starts = cases()
    rows = [("T","U","age_E","age_L","old_left","old_right","ages_left","ages_right",
             "old_after_U","ages_after_U","old_still_differs","ages_still_differ",
             "same_rows_at_T","same_runs_at_T")]
    for i, j in product(range(18), repeat=2):
        (t, ages, _), (u, _, _) = starts[i], starts[j]
        one, two = (single(seal, kind, t, u) for kind in MEMORY)
        for field in ("marks", "sent", "after", "stored"):
            assert one[field] == two[field]
        assert not one["storage_equal"]
        assert two["storage_equal"] == (4 not in ages and 5 not in ages)
        assert one["stored"] == (5 in ages, 4 in ages or 5 in ages)
        (a, x), (b, y) = one["marks"]
        rows.append((i, j, *ages, a, b, x, y, *one["after"],
                     *(int(v) for v in one["stored"]),
                     int(one["storage_equal"]), int(two["storage_equal"])))
    return record(rows)


def interventions(seal):
    rows = [("T","age_E","age_L","mode","old_left","old_right","ages_left","ages_right",
             "old_after_U","ages_after_U","old_still_differs","ages_still_differ")]
    u = further(4, "A")
    for i, (t, ages, _) in enumerate(cases()):
        base = single(seal, "three", t, u)
        for mode in ("normal", "cross", "restore", "miss", "no-store"):
            got = single(seal, "three", t, u, mode)
            assert got["sent"] == base["sent"] and got["after"] == base["after"]
            assert got["storage_equal"] == base["storage_equal"]
            if mode == "cross":
                assert got["marks"] == base["marks"][::-1]
            if mode in ("normal", "restore"):
                assert got == base
            if mode == "miss":
                assert got["marks"] == [("?", "?")] * 2
            if mode == "no-store":
                assert got["marks"] == base["marks"]
            assert got["stored"] == ((False, False) if mode in ("no-store", "miss")
                                      else base["stored"])
            (a, x), (b, y) = got["marks"]
            rows.append((i, *ages, mode, a, b, x, y, *got["after"],
                         *(int(v) for v in got["stored"])))
    # These interface checks do not describe a zero in the main histories.
    c, a = Comparison(), Intervals()
    assert [c.accept(v) for v in (None, (), (0,), (1,))] == ["?", "-", "0", "1"]
    assert [a.accept(v) for v in (None, (), (1, 9))] == ["?", ".........", "*.......*"]
    return record(rows)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Leave assertions on. No arguments for replay.")
    seal = check()
    for name, data in (("paths.csv", main_cases(seal)), ("edits.csv", interventions(seal))):
        if sys.argv[1:]:
            with (ROOT/name).open("xb") as f:
                f.write(data)
        else:
            assert data == (ROOT/name).read_bytes(), name
        print(name, len(data.splitlines())-1, "recorded pairs of histories")

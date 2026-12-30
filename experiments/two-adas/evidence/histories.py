"""What each recipient actually read, retained and passed under the wiring alternatives."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receivers import contact, state, start, WIRES

HISTORIES = {
    "adjacent": ("100110", "101010"),
    "position": ("001000000", "000000100"),
    "runs": ("0011101", "0110101", "1100101", "0101101"),
}
EXPECTED = {
    "adjacent": ["10", "00"],
    "position": ["11", "00"],
    "runs": ["01", "11", "01", "11"],
}


def history(job, w, mode="both", join=1, change=None):
    pair = start(job, mode if mode in ("AA", "BB", "BA") else "AB")
    wire = mode if mode in WIRES else "both"
    steps = []
    for i, x in enumerate(w, 1):
        force = (None, None) if change is None else change(i, state(pair))
        steps.append(contact(pair, int(x), wiring=wire if i >= join else "apart",
                             force=force))
    return pair, steps


def record(job, w, mode="both", join=1):
    pair, steps = history(job, w, mode, join)
    before = state(pair)
    # No waiting letters. Without any further shared update, A and B route a new reading.
    fresh = contact(pair, 0, (0, 1), wiring="apart")
    assert before == fresh["pulse"] == fresh["old"]
    return {"steps": steps, "cut": before, "fresh": fresh}


def comparisons(job):
    words = HISTORIES[job]
    records = {}
    for mode in ("both", "apart", "AtoB", "BtoA", "AA", "BB", "BA"):
        records[mode] = [record(job, w, mode) for w in words]
        ends = [r["cut"] for r in records[mode]]
        if mode == "both":
            assert ends == EXPECTED[job], (job, mode, ends)
        elif mode == "BA":
            assert ends == [s[::-1] for s in EXPECTED[job]]
            for a,b in zip(records["both"], records[mode], strict=True):
                assert all(u["after"] == v["after"][::-1] for u,v in
                           zip(a["steps"], b["steps"], strict=True))
        else:
            assert len(set(ends)) == 1, (job, mode, ends)
            if job == "adjacent" and mode in WIRES:
                assert len({tuple(e["after"] for e in r["steps"])
                            for r in records[mode]}) == 1
            if job == "runs":
                assert len({r["steps"][4]["after"] for r in records[mode]}) == 1
    return {"words": words, "modes": records}


def joining():
    rows = {}
    expected = [("10", "00"),("10","00"),("10","10"),("10","00"),
                ("10","10"),("00","00"),("11","11")]
    for j in range(1, 8):
        cases = [record("adjacent", w, join=j) for w in HISTORIES["adjacent"]]
        assert tuple(row["cut"] for row in cases) == expected[j-1]
        rows[str(j)] = cases
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions on")
    print(json.dumps({"comparisons": {j: comparisons(j) for j in HISTORIES},
                      "first_linked_step": joining()}, indent=2))

"""Re-read the two earlier histories. Can a single extra distinction serve their lamps?"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(row):
    # Decode the timelines again. The opening labels or true sender do not reach the reader.
    prompt, delayed = row[:2]
    t = delayed.index("1")
    return {t - prompt.index("0"), t - prompt.index("1")}


def from_old_and_single(five, exactly_one):
    # Only correct when the original set is a subset of {4,5}.
    return (five != exactly_one, five)


def main():
    prior = json.loads((HERE / "before.json").read_text())
    endings = [[read(c) for c in prior["three-" + k]["contacts"][-2:]] for k in ("CBCA", "CCBA")]
    with (HERE / "starts.csv").open() as f:
        inputs = {r["episode"]: read((r["immediate"], r["received"])) for r in csv.DictReader(f)}
    with (HERE / "lamp.csv").open() as f:
        records = list(csv.DictReader(f))
    checked, without_extra, only_nonempty = set(), {}, {}
    for r in records:
        t, u = inputs[r["T"]], inputs[r["U"]]
        for i, (first, last) in enumerate(endings):
            a, b = first & last & t, last & t & u
            assert a | b <= {4, 5}
            m, n = (from_old_and_single(5 in s, len(s) == 1) for s in (a, b))
            result = int(any(x and y for x, y in zip(m, n)))
            assert result == int(r[("first", "second")[i]])
            checked.add((r["T"], r["U"], i))
            without_extra.setdefault((5 in a, 5 in b), set()).add(result)
            only_nonempty.setdefault((5 in a, bool(a), 5 in b, bool(b)), set()).add(result)
    assert len(records) == 324 and len(checked) == 648
    assert without_extra[False, False] == {0, 1}
    assert only_nonempty[False, True, True, True] == {0, 1}
    print("All 648 earlier ordinary outcomes reconstructed from five present and exactly one present.")
    print("Five present alone fails. Adding just nonempty also fails.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    main()

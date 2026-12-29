"""Build the first report, before any later addition. All times are local tick counts."""
import csv
from io import StringIO
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def table(name):
    with (HERE / name).open(encoding="ascii", newline="") as f:
        return list(csv.DictReader(f))


def ages(openings, returns, *unused):
    receipt = returns.index("1")
    s = frozenset(receipt - t for t, event in enumerate(openings) if event != ".")
    assert len(s) == 2 and all(1 <= k <= 9 for k in s)
    return s


def name(s):
    return "".join(map(str, sorted(s))) or "-"


def members(token):
    return frozenset(int(d) for d in token if d != "-")


def catalogue():
    return [ages(r["immediate"], r["received"]) for r in table("starts.csv")]


# The two proposed senders. Each sees just its own present report.
# The 'extra' version has an independent free signal for five.
def near(s, extra=False):
    if not s:
        return "-"
    if len(s) == 2:
        return "D"
    (n,) = s
    if n in (4, 6) or (n == 5 and not extra):
        return str(n)
    return "O"


def far(s, extra=False):
    omitted = {1, 5, 9} if extra else {1, 9}
    return name(s - omitted)


def record(file, rows):
    text = StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerows(rows)
    data = text.getvalue().encode("ascii")
    location = HERE / file
    if sys.argv[1:] == ["--record"]:
        with location.open("xb") as out:
            out.write(data)
    else:
        assert not sys.argv[1:] and location.read_bytes() == data, file
    print(file, len(rows) - 1, "rows")


def main():
    pairs = sorted(set(catalogue()), key=name)
    rows = [("x", "y", "z", "report", "five", "near", "near_extra", "far", "far_extra")]
    for x, y, z in product(pairs, repeat=3):
        s = x & y & z
        rows.append((name(x), name(y), name(z), name(s), int(5 in s),
                     near(s), near(s, True), far(s), far(s, True)))
    record("first.csv", rows)
    for field in (3, 5, 6, 7, 8):
        codes = sorted({r[field] for r in rows[1:]})
        print(rows[0][field], len(codes), *codes)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    main()

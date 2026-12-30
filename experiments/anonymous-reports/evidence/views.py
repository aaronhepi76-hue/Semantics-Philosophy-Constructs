"""Compute the information available at a restricted boundary.

Optional argument is the path of the previously built Blood sweep. Its input
is a table made in Python. It independently compares the labelled rows.
"""
import json
from pathlib import Path
import struct
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from worlds import table


def encode():
    expected = table("01001101")
    labels = [{} for _ in range(5)]
    rows = []
    for r, (origins, values) in sorted(expected.items()):
        word = "".join(r)
        prefix = [""] * len(r)
        history = []
        for j, pool in enumerate(r):
            for bit in pool:
                prefix[j] += bit
                placed = expected[tuple(prefix)][0]
                history.append(tuple((i, x, word[i]) for i, x in enumerate(placed)
                                     if x.bit_count() == 1))
        view = tuple(map(len, r)), tuple(history), origins, word.count("0"), word
        codes = tuple(d.setdefault(v, len(d)) for d, v in zip(labels, view))
        rows.append((*codes, values[6]))
    return rows


def compare(rows, mask):
    keys = {}
    mixed = set()
    first = (0, 0)
    for i, row in enumerate(rows, 1):
        key = (row[0],) + tuple(row[j+1] for j in range(4) if mask >> j & 1)
        pos, prior = keys.setdefault(key, (i, row[-1]))
        if prior != row[-1]:
            if not mixed:
                first = (pos, i)
            mixed.add(key)
    return mask, len(keys), len(mixed), *first


def check(binary=None):
    rows = encode()
    assert 1 <= len(rows) <= 65535
    comparisons = [compare(rows, mask) for mask in range(16)]
    # Even the count of zeros and both forms of address information
    # together can leave the required set at G undetermined.
    assert all((mixed == 0) == bool(mask & 8) for mask, _, mixed, _, _ in comparisons)
    if binary is not None:
        data = b"".join(struct.pack("<6H", *row) for row in rows)
        raw = subprocess.run([binary], input=data, capture_output=True, check=True)
        assert [tuple(map(int, line.split())) for line in raw.stdout.splitlines()] == comparisons
    return {"signals": "01001101", "rows": len(rows), "required": "possible bits at G",
            "always": "number of reports in each pair, canonical timings",
            "optional": ["timed history of settled reports and bits", "all final origin sets",
                         "total zeros", "ordered bits"],
            "columns": ["mask", "groups", "disagreements", "first row", "second row"],
            "comparisons": comparisons}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps(check(Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None), indent=2))

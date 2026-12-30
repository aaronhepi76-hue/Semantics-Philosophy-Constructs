"""Optional reuse of the Blood sweep. Supply the path to the compiled checker.

The input rows and required answers come from necessity.direct. Blood has no
access to the proposed theorem. The examiner groups jobs by predicted required
incoming paths to make even a single discrepant view detectable.
"""
from collections import defaultdict
import json
from pathlib import Path
import struct
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from necessity import SITES, family, minimal_exclusions, demands, direct


def trials(budget, conflict):
    batches = defaultdict(list)
    for r, worlds in enumerate(family()):
        must = demands(minimal_exclusions(worlds), budget, conflict)
        answers = direct(worlds, budget, conflict)
        for i in SITES:
            a, b = [j for j in SITES if j != i]
            need = int((a, i) in must) + 2*int((b, i) in must)
            for p, value in answers.items():
                base = 9*r + 3*i + (p[i]+1)
                batches[need].append((base, p[a]+1, p[b]+1, 0, 0, value[i]))
    return batches


def reference(rows, mask, need):
    by_view = {}
    mixed = set()
    affected = set()
    first = (0, 0)
    for i, (base, x, y, _, _, answer) in enumerate(rows, 1):
        key = base, x if mask & 1 else 0, y if mask & 2 else 0
        pos, earlier = by_view.setdefault(key, (i, answer))
        if earlier != answer:
            if not mixed:
                first = pos, i
            mixed.add(key)
            affected.add(base // 3)
    jobs = {row[0] // 3 for row in rows}
    assert affected == (jobs if need & ~mask else set())
    return (len(by_view), len(mixed), *first)


def check(binary, rows, need):
    assert 1 <= len(rows) <= 65535
    data = b"".join(struct.pack("<6H", *r) for r in rows)
    result = subprocess.run([binary], input=data, capture_output=True, check=True)
    actual = [tuple(map(int, line.split())) for line in result.stdout.splitlines()]
    refs = [reference(rows, k, need) for k in range(4)]
    assert actual == [(k, *refs[k & 3]) for k in range(16)]
    for mask, _, count, left, right in actual:
        if count:
            x, y = rows[left-1], rows[right-1]
            assert 1 <= left < right <= len(rows)
            assert x[0] == y[0] and x[-1] != y[-1]
            assert all(x[j+1] == y[j+1] for j in range(4) if mask >> j & 1)
    return sum(n > 0 for _, _, n, _, _ in actual)


def run(binary):
    results = []
    for b in range(4):
        for c in (False, True):
            batches = trials(b, c)
            witnesses = sum(check(binary, rows, need) for need, rows in batches.items())
            results.append(dict(budget=b, job="conflict" if c else "compatible",
                                rows=sum(map(len, batches.values())), calls=len(batches),
                                masks_checked=16*len(batches), witnesses_checked=witnesses))
    return results


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(run(Path(sys.argv[1]).resolve()), indent=2))

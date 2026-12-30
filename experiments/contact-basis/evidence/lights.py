"""What if one later contact could disclose one property at a final place?

This is a calculation by the examiner on the earlier two-light archive.
The old recipients never received the proposed pins. Python 3.11+.
"""
from collections import Counter
import gzip
import hashlib
import itertools as it
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
STUDIES = HERE.parents[1]
sys.path.insert(0, str(HERE if (HERE / "reference_motion.py").exists()
                       else STUDIES.parent / "verifier"))
import reference_motion

ARCHIVE = STUDIES / "what-changed/evidence/records/motion.jsonl.gz"
SHA = "df47bdd88d70b8c78b068f23d7035aa58dfc08e7a3913748644c0856c0c0d0e0"
NAMES = ("SL", "SH", "VL", "VH")
FIELDS = range(4)


def reports():
    assert hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() == SHA
    outside = reference_motion.check(ARCHIVE)
    assert outside["groups"] == 6441
    prepared, numbers = [], {}
    with gzip.open(ARCHIVE, "rt", encoding="utf-8") as data:
        for line, raw in enumerate(data, 1):
            record = json.loads(raw)
            # All walks here agree on the occupied places at each display.
            keys = {" ".join("".join(map(str, sorted(pair))) for pair in path)
                    for path in record["possible"]}
            assert len(keys) == 1
            key, = keys
            assert key not in numbers
            numbers[key] = line
            rows = set()
            for low, high in record["observations"]:
                assert low[0] < high[0] and low[1] == high[1] == 3
                assert {low[2], high[2]} == {"above", "below"}
                rows.add(tuple((item[0], item[1], item[attribute])
                               for attribute in (2, 3) for item in (low, high)))
            assert rows and len(rows) == len(record["observations"])
            prepared.append(frozenset(rows))
    return prepared, numbers, outside["routes"]


def project(rows, *fields):
    return frozenset(tuple(w[i] for i in fields) for w in rows)


def local_sets(rows):
    return tuple(frozenset(col) for col in zip(*rows))


def projection_profile(rows, allowed):
    result = [project(rows, i) for i in FIELDS]
    for j, k in it.combinations(FIELDS, 2):
        if j in allowed or k in allowed:
            result.append(project(rows, j, k))
    return tuple(result)


def following_pins(rows, allowed):
    # The full relation stays with the examiner. Do not infer an answer by
    # inspection of the pairs in projection_profile.
    result = {None: local_sets(rows)}
    for field in allowed:
        for v in result[None][field]:
            surviving = [w for w in rows if w[field] == v]
            result[field, v] = local_sets(surviving)
    return result


def can_separate(one, other):
    return any(pin in other and reply != other[pin] for pin, reply in one.items())


def partition(keys):
    numbering = {}
    return tuple(numbering.setdefault(k, len(numbering)) for k in keys)


def properties(rows):
    return project(rows, 0, 1), project(rows, 2, 3)


def measure(all_rows, allowed):
    labels = partition(projection_profile(r, allowed) for r in all_rows)
    actual = [following_pins(r, allowed) for r in all_rows]
    uncovered = 0
    for a, b in it.combinations(range(len(all_rows)), 2):
        different = can_separate(actual[a], actual[b])
        assert different == (labels[a] != labels[b]), (a, b, allowed)
        uncovered += not different
    if allowed in ((2,), (3,)):
        i, = allowed
        old = partition((properties(r), project(r, i-2, i)) for r in all_rows)
        assert labels == old
    counts = Counter(labels)
    unresolved = sum(n > 1 for n in counts.values())
    if allowed in ((2,), (3,)):
        assert unresolved == 16
    if 0 in allowed or 1 in allowed or {2, 3} <= set(allowed):
        assert len(counts) == 308
    return dict(allowed=[NAMES[i] for i in allowed], states=len(counts),
                unresolved_groups=unresolved, pairs_left_together=uncovered,
                largest_group=max(counts.values()))


def controls(archive, numbers):
    def lookup(line):
        return archive[line - 1]

    def positions(records):
        return [numbers[row] for row in records]

    def result(line, index, value):
        rows = [w for w in lookup(line) if w[index][2] == value]
        assert rows
        return tuple(sorted({w[2][2][0] + w[3][2][0] for w in rows}))

    def visits(lines, i, value):
        return tuple(result(line, i, value) for line in lines)

    a, b = positions(["02 01 12 12", "15 01 12 12"])
    x, y = positions(["35 45 34 34", "04 45 34 34"])
    for left, right, inlet in [(a, b, 2), (x, y, 3)]:
        assert lookup(left) != lookup(right)
        assert following_pins(lookup(left), (inlet,)) == following_pins(lookup(right), (inlet,))
    assert visits((a, b), 0, "above") == (("aa",), ("an",))
    assert visits((x, y), 1, "below") == (("aa",), ("na",))
    assert visits((87, 2719), 0, "above") == (("aa",), ("nn",))
    assert visits((87, 1), 0, "above") == (("aa",), ("aa",))
    assert visits((87, 1), 0, "below") == (("nn",), ("aa", "nn"))
    old, new = positions(["03 03 03 03", "14 03 03 03"])
    assert lookup(old) == lookup(new) and len(lookup(old)) == 1
    other = numbers["25 34 34 45"]
    assert local_sets(lookup(other)) == local_sets(lookup(2719))
    assert project(lookup(other), 0, 2) == project(lookup(2719), 0, 2)
    assert visits((other, 2719), 2, "new") == (("na",), ("nn",))
    return dict(legend="a = again, n = new. Pairs in lower, higher order.",
                first_pair=[a, b], lower_above=visits((a, b), 0, "above"),
                reflected=[x, y], higher_below=visits((x, y), 1, "below"),
                same_singleton=[old, new], same_low_association=[other, 2719],
                lower_new=visits((other, 2719), 2, "new"),
                earlier_pair=[87, 2719], above_at_four=visits((87, 2719), 0, "above"),
                earlier_control=[87, 1], below_at_four=visits((87, 1), 0, "below"))


def main():
    archive, numbers, routes = reports()
    distinct = list(dict.fromkeys(archive))
    assert len(archive) == 6441 and len(distinct) == 308
    by_place = partition((project(r, 0, 2), project(r, 1, 3)) for r in distinct)
    assert len(set(by_place)) == len(distinct)
    old = Counter(properties(r) for r in distinct)
    assert len(old) == 236 and sum(v > 1 for v in old.values()) == 42
    return dict(archive_lines=len(archive), walks=routes, report_sets=len(distinct),
                comparisons_per_permission=len(distinct)*(len(distinct)-1)//2,
                controls=controls(archive, numbers),
                permissions=[measure(distinct, allowed)
                             for n in range(5) for allowed in it.combinations(FIELDS, n)])


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(main(), indent=2))

"""Retrospective comparison from tick positions. Imports no experiment programs."""
from collections import Counter
from csv import DictReader
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT/name).open(encoding="ascii", newline="") as f:
        return list(DictReader(f))


def mask(x):
    return sum(1 << (int(k)-1) for k in x if k != "-")


def from_trace(trace):
    opens, received, sent = trace
    i = received.index("1")
    assert i == sent.index("1")
    return mask([i-t for t, v in enumerate(opens) if v != "."])


def marks(n):
    return "".join("*" if n & (1 << i) else "." for i in range(9))


def flag(n):
    return "1" if n & 16 else "-"


def first():
    data = json.loads((ROOT/"before.json").read_text())
    for case in data.values():
        raw = case["contacts"]
        assert len(raw) == 10
        sequence = list(map(from_trace, [*raw[:2], *raw[6:]]))
        assert sequence[:2] == [mask("45"), mask("56")]
        assert from_trace(raw[4]) == mask("56")
        assert len(case["cycles"]) == 5
        for i, cycle in enumerate(case["cycles"], 2):
            shared = sequence[i-1] & sequence[i-2]
            if i > 2:
                shared &= sequence[i-3]
            assert cycle["marks"] == [flag(shared), marks(shared)]
            assert cycle["control"] == [[1], 5, 5]
            assert mask(cycle["delivered"][1]) == shared
            assert cycle["delivered"][0] == ([1] if shared & 16 else [])
    for kind in ("runs", "three"):
        one, two = (data[kind+"-"+s] for s in ("CBCA", "CCBA"))
        assert one["cycles"] == two["cycles"] and one["later_stores"] == two["later_stores"]
        assert one["private_table"] != two["private_table"]
        assert [i for i, (x, y) in enumerate(zip(one["contacts"], two["contacts"]))
                if x != y] == [7, 8]
        assert all(u[1:] == v[1:] for u, v in zip(one["contacts"], two["contacts"]))
    print("Earlier reports and timer firings agree. Earlier immediate contacts differ at two events.")


def inspect():
    source = rows("starts.csv")
    pairs = [from_trace([row[k] for k in ("immediate","received","sent")]) for row in source]
    assert len(pairs) == 18 and len(set(pairs)) == 15
    unique = set(pairs)
    kinds = Counter("old" if m & 16 else "added" if m & 8 else "neither" for m in unique)
    print("Distinct next pairs, old", kinds["old"], "added only", kinds["added"],
          "neither", kinds["neither"])
    assert kinds == {"old": 6, "added": 5, "neither": 4}
    all_rows = rows("paths.csv")
    assert len(all_rows) == 324
    checks = set()
    for row in all_rows:
        i, j = int(row["T"]), int(row["U"])
        checks.add((i, j))
        t, u = pairs[i], pairs[j]
        assert mask((row["age_E"],row["age_L"])) == t
        assert row["old_left"] == "-" and row["old_right"] == flag(t)
        assert (row["ages_left"], row["ages_right"]) == (marks(t & 8), marks(t & 16))
        common = t & u & mask("45")
        assert (row["old_after_U"], row["ages_after_U"]) == (flag(common), marks(common))
        assert int(row["old_still_differs"]) == bool(t & 16)
        assert int(row["ages_still_differ"]) == bool(t & 24)
        assert row["same_rows_at_T"] == "0" and int(row["same_runs_at_T"]) == (not t & 24)
    assert len(checks) == 324
    edits = rows("edits.csv")
    assert len(edits) == 90
    seen = set()
    for row in edits:
        i, action = int(row["T"]), row["mode"]
        seen.add((i, action))
        t = pairs[i]
        old = (flag(0), flag(t))
        late = (marks(t & 8), marks(t & 16))
        if action == "cross":
            old, late = old[::-1], late[::-1]
        if action == "miss":
            old = late = ("?", "?")
        assert (row["old_left"],row["old_right"]) == old
        assert (row["ages_left"],row["ages_right"]) == late
        retained = action not in ("miss","no-store")
        assert int(row["old_still_differs"]) == (retained and bool(t & 16))
        assert int(row["ages_still_differ"]) == (retained and bool(t & 24))
        assert (row["old_after_U"],row["ages_after_U"]) == (flag(t & 24),marks(t & 24))
    assert len(seen) == 90
    print("Matched 324 ordinary schedule pairs and 90 report or storage interventions.")
    return sorted(unique)


def branches(alphabet):
    triples = {(x & y & z, y & z, z) for x, y, z in product(alphabet, repeat=3)}
    assert len(triples) == 129
    seen = set()
    for row in rows("paths-on-copies.csv"):
        t, u = mask(row["T"]), mask(row["U"])
        seen.add((t, u))
        visible = {(a, b & t, c & t & u) for a, b, c in triples}
        assert len(visible) == int(row["patterns_age_report"])
        assert len({(a & 16,b & 16,c & 16) for a,b,c in visible}) == int(row["patterns_old"])
    assert seen == set(product(alphabet, repeat=2))
    # A fixed set of repeated branches makes the union of their tested ages
    # visible in the last two intersections. Only 512 unions could be needed.
    by_union = {}
    tests = rows("fixed.csv")
    assert len(tests) == 7
    for i, row in enumerate(tests):
        sizes = Counter()
        for choices in combinations(alphabet, i):
            group = 0
            for pair in choices:
                group |= pair
            if group not in by_union:
                by_union[group] = len({(a,b & group,c & group) for a,b,c in triples})
            sizes[by_union[group]] += 1
        assert i == int(row["copies"])
        assert sum(sizes.values()) == int(row["first_pair_sets"])
        assert max(sizes) == int(row["largest_pattern_count"])
        assert sizes[129] == int(row["sets_covering_all"])
        print(i, "fixed paths, maximum patterns", max(sizes), "all visible in", sizes[129], "sets")
    assert all((k == 511) == (v == 129) for k,v in by_union.items())
    witnesses = set()
    for row in rows("witnesses.csv"):
        v, t = mask(row["age"]), mask(row["first_pair"])
        witnesses.add((v,t))
        responses = []
        for col in ("history_one","history_two"):
            x,y,z = map(mask, row[col].split())
            assert all(item in alphabet for item in (x,y,z))
            responses.append((x & y & z, y & z & t, z & t))
        l, r = responses
        assert l[0] == r[0] == mask(row["common_before"])
        assert l[1] == mask(row["admitted_one"]) and r[1] == mask(row["admitted_two"])
        assert l[2] == r[2] and l[1] ^ r[1] == v & t
    assert witnesses == set(product([1,2,4,64,128,256],alphabet))
    print("Checked all six missing-age witnesses. Each separates only through its first new pair.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Do not disable checks.")
    first()
    branches(inspect())

"""Examine staged records. Try each fixed delay without reading recipient code."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "pairs"


def rows(name):
    with (ROOT / (name+".csv")).open(encoding="ascii", newline="") as f:
        yield from csv.DictReader(f)


def sensory(row):
    return tuple(row[k] for k in ("immediate", "received", "sent"))


def decode(channels):
    direct, answer, outgoing = channels
    events = lambda c: [(i,x) for i,x in enumerate(c) if x != "."]
    (start, a), (gap, b) = events(direct)
    (end, y), (test, p) = events(answer)
    assert len(direct) == len(answer) == len(outgoing) == test+1
    assert (start,a,b) == (0,"0","1") and start < gap < end
    assert events(outgoing) == [(end,"1")] and (test-end,p) == (4,"1")
    return gap, end, y


def durations(*traces):
    cases = [decode(t) for t in traces]
    assert all(y=="1" for _,_,y in cases)
    return [d for d in range(1,10)
            if all(t == d or t == gap+d for gap,t,_ in cases)]


def compare(row, feasible):
    assert row["kept"] == (" ".join(map(str,feasible)) or "-")
    g, t, value = decode(sensory(row))
    # Infer release by which external perturbation actually changed the delivery.
    source = ""
    for m in "EL":
        new = row["change_B_"+m]
        if new != row["received"]:
            assert new == row["received"][:t]+str(1-int(value))+row["received"][t+1:]
            source += m
    assert source in ("E","L")
    # Infer use by editing the original immediate entries before copying.
    uses = "".join(m for m in "EL" if row["words"] != row["edit_"+m])
    predicted = "".join(m for m,x in [("E",0),("L",g)] if any(x+d==t for d in feasible))
    assert uses == predicted and (uses or "-") == row["links"]
    for edit in ("","E","L"):
        words = " ".join(f"eq({int(k=='L')^int(edit==k)},{value})" for k in uses)
        assert (words or "-") == row["edit_"+edit if edit else "words"]
    return source, uses, g, t if source=="E" else t-g, value


def classify(grid, seen):
    kept = durations(*(sensory(r) for r in grid))
    truth = set(int(r["d"]) for r in grid)
    category = "constant" if len(truth)==1 else "variable"
    if len(kept)==1:
        result = "occurred" if kept[0] in truth else "never_occurred"
    else:
        result = "empty" if not kept else "two"
    if result=="never_occurred":
        seen[kept[0]] += 1
    return category, result, kept


def paired_examples():
    tested = {}
    for row in rows("witness"):
        key = (row["history"], int(row["extra_gap"]), int(row["extra_d"]), row["extra_source"])
        mode, g, d, s = key
        assert key not in tested
        context = [tuple(row[m].split("/")) for m in ("first_trace","second_trace","extra_trace")
                   if row[m]!="-"]
        assert [decode(t) for t in context[:2]] == [(1,5,"1"), (1,6,"1")]
        if g:
            assert decode(context[2]) == (g,d+(g if s=="L" else 0),"1")
        else:
            assert len(context)==2
        kept = durations(*context)
        release, uses, gap, original, value = compare(row, kept)
        assert (gap,value) == (1,"1")
        assert (release, original) == (("L",5) if mode=="constant" else ("E",6))
        assert row["union_links"]=="EL"
        seen = sorted({z for t in context for z in durations(t)})
        assert row["union"] == " ".join(map(str,seen))
        expect = not g or d==5 or (g==1 and (d,s) in ((4,"L"),(6,"E")))
        assert (kept, uses) == (([5],"L") if expect else ([], ""))
        assert row["words"] == ("eq(1,1)" if expect else "-")
        tested[key] = (context,sensory(row),row["links"],row["words"])
    assert len(tested)==26
    for mode,g,d,s in tested:
        assert tested[mode,g,d,s]==tested["variable",g,d,s]==tested["constant",g,d,s]
    return dict(matched_pairs=len(tested)//2,
                shared_baseline=tested["constant",0,0,"-"],
                gap_two_with_4_or_6="empty for both sources",
                gap_two_with_5="late for both sources")


def audit():
    if not __debug__:
        raise SystemExit("Keep assertions on.")
    for line in (ROOT/"prepared.sha256").read_text().splitlines():
        digest, name = line.split()
        assert digest == sha256((ROOT/name).read_bytes()).hexdigest()
    grid = set(product((1,2,3), "EL", (4,5,6)))
    beginnings = {r["episode"]:r for r in rows("starts")}
    assert len(beginnings)==len(grid)
    assert {(int(r["gap"]),r["source"],int(r["d"])) for r in beginnings.values()}==grid
    for r in beginnings.values():
        g, t, v = decode(sensory(r))
        assert (g,t,v)==(int(r["gap"]), int(r["d"])+(g if r["source"]=="L" else 0), "1")
    cases = Counter()
    pairs, types = {}, defaultdict(Counter)
    for key in product(beginnings,repeat=2):
        kind, result, candidate = classify([beginnings[k] for k in key], cases)
        pairs[key] = (kind, result, candidate)
        types[kind][result] += 1
    assert types["constant"] == {"occurred":90, "two":18}
    assert types["variable"] == {"occurred":60,"never_occurred":22,"two":6,"empty":128}
    assert sum(cases[d] for d in (4,5,6)) == 6
    tests = defaultdict(set)
    totals, fixed, spurious = Counter(), Counter(), Counter()
    for row in rows("later"):
        key = row["first"], row["second"]
        kind, result, candidate = pairs[key]
        source, uses, gap, d, value = compare(row,candidate)
        assert (gap,d,source)==(int(row["gap"]),int(row["d"]),row["source"])
        assert value == ("1" if source=="E" else "0")
        assert (gap,source,d) not in tests[key]
        tests[key].add((gap,source,d))
        outcome = {"":"empty", "EL":"open"}.get(uses, "right" if uses==source else "wrong")
        totals[outcome] += 1
        if result=="never_occurred":
            spurious[outcome] += 1
        if kind=="constant" and int(beginnings[key[0]]["d"])==d:
            assert source in uses
            if result=="occurred":
                assert uses==source
            fixed[result+"_"+outcome] += 1
    assert set(tests)==set(pairs) and all(t==grid for t in tests.values())
    assert fixed["occurred_right"]==540 and sum(fixed.values())==648
    return dict(starts=types, never_occurred_by_retained_duration=cases,
                later=totals, later_when_duration_never_occurred_in_examples=spurious,
                constant_through_test=fixed, witnesses=paired_examples())


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))

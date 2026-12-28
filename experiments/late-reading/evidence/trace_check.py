"""Group by the complete accessible history. Independent of the reader and examiner.

CSV inputs only. A reference is checked against what could have produced
the trace under the round, not against a calculation on the two stored ages.
"""
from collections import Counter, defaultdict
from itertools import product
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "records"
ROUNDS = ("same", "reversed", "independent")
EQUAL = {(4,4), (5,5), (6,6)}
OPPOSITE = {(4,6), (5,5), (6,4)}
FREE = set(product((4,5,6), repeat=2))


def lines(name):
    with (ROOT / (name + ".csv")).open(encoding="ascii", newline="") as f:
        return list(csv.DictReader(f))


def allowed():
    rows = lines("calibration")
    assert len(rows) == 54
    answers = {}
    for kind, expected in zip(ROUNDS, (EQUAL, OPPOSITE, FREE)):
        forward = []
        for order in ("0","1"):
            selected = [r for r in rows if r["round"] == kind and r["reverse_order"] == order]
            pairs = []
            for i, r in enumerate(selected):
                assert int(r["episode"]) == i
                first = r["received"].index("1")
                second = r["received"].rindex("1")
                assert r["immediate"] == "0" + "."*second
                assert r["received"] == "."*first + "1" + "."*(second-first-1) + "1"
                assert r["sent"] == "."*first + "1" + "."*(second-first)
                assert first == int(r["measured_age"])
                assert second-first == int(r["measured_test"])
                pairs.append((first, second-first))
            assert len(pairs) == 9 and set(pairs) == expected
            assert all(sorted(column) == [4]*3+[5]*3+[6]*3 for column in zip(*pairs))
            if order == "0":
                forward = pairs
            else:
                assert pairs == forward[::-1]
        answers[kind] = expected
    return answers


def generate_signals(h):
    # The shutter makes the second value from just one item travel.
    a, b, g, src, d, p, exchange = h
    t = d if src == "E" else d + g
    bit = a[1] if src == "E" else b[1]
    immediate = a[0] + "."*(g-1) + b[0] + "."*(t+p-g)
    received = "."*t + bit + "."*(p-1) + "1"
    sent = "."*t + "1" + "."*p
    return immediate, received, sent


def build():
    if not __debug__:
        raise SystemExit("Keep assertions on.")
    rules = allowed()
    hosts, incoming, prepared = (lines(n) for n in ("outside","signals","prepared"))
    assert len(hosts) == len(incoming) == 1728 and len(prepared) == 5184
    outside = {r["episode"]: (r["first"],r["second"],int(r["gap"]),r["source"],
               int(r["travel"]),int(r["test"]),int(r["exchange"])) for r in hosts}
    items = ("00", "01", "10", "11")
    assert set(outside.values()) == set(product(items,items,range(1,4),"EL",
                                                 range(4,7),range(4,7),(0,1)))
    carried = {r["episode"]: r for r in incoming}
    index = {(r["episode"],r["round"]):r for r in prepared}
    assert set(index) == set(product(outside, ROUNDS))
    assert outside.keys() == carried.keys()
    group = defaultdict(list)
    prefix = defaultdict(set)
    for n,h in outside.items():
        r = carried[n]
        seq = tuple(r[c] for c in ("immediate","received","sent"))
        assert seq == generate_signals(h)
        # A second independent reconstruction of the intervention on the shutter.
        for i,col in enumerate(("change_B_E","change_B_L")):
            alter = list(h)
            alter[i] = h[i][0] + str(1-int(h[i][1]))
            assert r[col] == generate_signals(alter)[1]
        # Only observable ticks go into these keys. The segment ends at the first pulse.
        word = tuple(zip(*seq))
        cut = seq[2].index("1")+1
        group[word].append(n)
        prefix[word[:cut]].add(h[3])
    counts = Counter()
    significant = {k: [] for k in ROUNDS}
    required = Counter()
    examples = []
    for word, keys in sorted(group.items()):
        first = word[:next(i for i,x in enumerate(word) if x[2]=="1")+1]
        multiplicities = Counter(outside[n][3] for n in keys)
        assert set(multiplicities.values()) == {4}
        both = len(multiplicities) == 2
        counts["two_sources" if both else "one_source"] += 1
        counts["minimum_wrong_if_always_one"] += len(keys)-max(multiplicities.values())
        entry = {"input": ["".join(c) for c in zip(*word)], "episodes": keys,
                 "possible_before": "".join(sorted(prefix[first])), "rounds": {}}
        for k in ROUNDS:
            consistent = [n for n in keys if outside[n][4:6] in rules[k]]
            feasible = {outside[n][3] for n in consistent}
            if k != "independent":
                assert len(feasible) <= 1
            expected = "".join(sorted(feasible)) or "-"
            decisions = [index[n,k] for n in keys]
            assert {v["before"] for v in decisions} == {entry["possible_before"]}
            assert {v["links"] for v in decisions} == {expected}
            assert len({v["words"] for v in decisions}) == 1
            # On matched histories, isolation of selected local memory is observable.
            for v in decisions:
                depends = "".join(z for z in "EL" if v["words"] != v["edit_"+z]) or "-"
                assert depends == expected
            false_singles = [n for n in keys if len(feasible)==1 and
                             outside[n][3] not in feasible]
            if false_singles:
                assert both and len(consistent) == len(false_singles) == 4
                significant[k].append((consistent[0],false_singles[0]))
            required[k] += len(false_singles)
            entry["rounds"][k] = dict(possible=expected, one_compatible=next(iter(consistent),None),
                                       forced_if_exact=false_singles)
        examples.append(entry)
    assert len(prefix) == 120 and len(group) == 360
    assert counts == dict(two_sources=72,one_source=288,minimum_wrong_if_always_one=288)
    assert required == Counter(same=192,reversed=192)
    assert [len(significant[k]) for k in ROUNDS] == [48,48,0]
    return dict(prefixes=len(prefix),complete=len(group),counts=counts,
                forced_per_round=dict(required),groups_with_forced_errors={
                    k: len(v) for k,v in significant.items()},
                one_pair_per_group=significant,groups=examples)


if __name__ == "__main__":
    print(json.dumps(build(), sort_keys=True, indent=1))

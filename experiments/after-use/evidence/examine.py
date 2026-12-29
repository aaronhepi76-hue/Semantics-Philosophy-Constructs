"""Separate check of delivered records. No recipient, apparatus or driver imports."""
from collections import Counter, defaultdict
from csv import DictReader
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DASH = "-"
PASTS = ("II", "IJ", "JI", "JJ")
ORDERS = ("45", "54")
RULES = ("keep", "global", "any", "fresh", "depend", "delete", "copy")
MEMORIES = ("all", "runs", "three")
PULSES = "45"
STEPS = {"A": (1, 5), "B": (1, 6), "C": (2, 6), "D": (2, 5)}


def rows(name):
    with (ROOT / name).open(encoding="ascii", newline="") as f:
        return list(DictReader(f))


def contacts(letter, pulse):
    gap, arrival = STEPS[letter]
    end = arrival + int(pulse)
    return tuple("".join(events.get(t, DASH) for t in range(end+1)).replace("-", ".")
                 for events in ({0: "0", gap: "1"}, {arrival: "1", end: "1"},
                                {arrival: "1"}))


def ages(signals):
    instant, incoming, sent = signals
    assert len(instant) == len(incoming) == len(sent)
    openings, deliveries = ([i for i, x in enumerate(s) if x != "."] for s in signals[:2])
    assert len(openings) == len(deliveries) == 2
    arrival, echo = deliveries
    assert sent.count("1") == 1 and sent[arrival] == "1"
    return frozenset(arrival-i for i in openings), str(echo-arrival)


def prefixes():
    file = (ROOT / "first.json").read_bytes()
    assert (ROOT / "first.sha256").read_text().split()[0] == sha256(file).hexdigest()
    stored = json.loads(file)
    original = rows("original.csv")
    assert len(stored) == 8
    flags = set()
    for past, order in product(PASTS, ORDERS):
        rec = stored[past+"-"+order]
        expected = [contacts(c, p) for p in PULSES for c in "AB"]
        expected.extend(contacts("B", p) for p in order)
        assert [tuple(x) for x in rec["contacts"]] == expected
        table = {}
        for sig in expected[:4]:
            s, p = ages(sig)
            table[p] = s & table.get(p, s)
        assert rec["admitted"] == {p: sorted(s) for p, s in table.items()}
        for k, p in enumerate(order):
            world = past[int(p)-4]
            earlier = original["IJ".index(world)]
            # The old witness has a four-tick return. Compare at that duration.
            if p == "4":
                for n, name in enumerate(("first_trace", "second_trace")):
                    assert earlier[name] == "/".join(expected[n])
                assert tuple(earlier[x] for x in ("immediate", "received", "sent")) == expected[k+4]
            obs = rec["observed"][k]
            assert obs == {"ages": [6, 5], "values": [0, 1], "late": 1}
            assert rec["matched"][k] == {"age_at_use": 5, "index": 1}
            assert rec["measured"][k] == int(p)
            assert rec["first"][k] == {"through": [1], "deposits": [1], "tick": 5}
            # Hidden paths from the stated plan, independent of the tick device.
            source, journey, items = ((1, 5, ("00", "11")) if world == "I"
                                       else (0, 6, ("01", "10")))
            assert source + journey == 6 and items[source][1] == "1"
            assert [int(v[0]) for v in items] == obs["values"]
            # A release-bit intervention reveals the sender only to the examiner.
            for n, col in enumerate(("change_B_E", "change_B_L")):
                assert (earlier[col][6] != earlier["received"][6]) == (n == source)
        flags.add(tuple(past[int(p)-4] == "I" for p in order))
    assert len(flags) == 4
    print("Eight first records. Two visible prefixes, one per order. All four correctness pairs.")
    for order in ORDERS:
        assert len({json.dumps(stored[p+"-"+order], sort_keys=True) for p in PASTS}) == 1
    # Deliberately forget counts and all timings except the observed ages.
    without = [{k: v for k, v in row.items() if k not in ("measured", "contacts")}
               for row in stored.values()]
    assert all(row == without[0] for row in without)
    print("One record after withholding old traces and their return counts.")


def cycles():
    groups = defaultdict(list)
    for row in rows("cycles.csv"):
        k = tuple(row[x] for x in ("prefix", "changed_pulse", "memory", "rule", "sequence"))
        groups[k].append(row)
    wanted = set(product([p+"-"+o for p in PASTS for o in ORDERS],
                         PULSES, MEMORIES, RULES, ("CCABA", "D")))
    assert set(groups) == wanted
    total, stopped, answers = 0, Counter(), defaultdict(set)
    for (name, chosen, memory, rule, sequence), group in groups.items():
        order = name[-2:]
        lessons = {p: [ages(contacts(s, p))[0] for s in "AB"] for p in PULSES}
        assert len(group) == len(sequence)+1
        dead = set()
        for n, (r, letter) in enumerate(zip(group, "." + sequence, strict=True)):
            assert r["cycle"] == str(n) and r["added"] == letter
            seen = tuple(r[f] for f in ("instant", "received", "sent"))
            if letter == ".":
                assert seen == (DASH,)*3
            else:
                assert seen == contacts(letter, chosen)
                pair, which = ages(seen)
                lessons[which].append(pair)
            sets = {}
            for p, history in lessons.items():
                selected = history if memory == "all" else history[-3:]
                sets[p] = {x for x in range(1, 10) if all(x in h for h in selected)}
                assert r["admitted"+p] == (",".join(map(str, sorted(sets[p]))) or DASH)
                if 5 not in sets[p]:
                    dead.add(p)
            result = []
            for k, p in enumerate(order, 1):
                have = sets[p]
                if rule == "fresh":
                    via = ("E" if 6 in have else "") + ("L" if 5 in have else "")
                else:
                    allowed = {"keep": True, "depend": 5 in have, "copy": 5 in have,
                               "delete": p not in dead, "any": bool(have),
                               "global": all(5 in v for v in sets.values())}
                    via = "L" if allowed[rule] else ""
                delivered = via.replace("E", "0").replace("L", "1")
                if rule == "copy" and not via:
                    delivered = "1"
                assert r[f"passed{k}"] == (via or DASH)
                assert r[f"deposit{k}"] == (delivered or DASH)
                assert r[f"timer{k}"] == "5"
                result.append(delivered or DASH)
            if n == 1 and letter == "C" and memory == "all" and rule == "depend":
                index = order.index(chosen)
                was_right = name[int(chosen)-4] == "I"
                assert result[index] == DASH and result[1-index] == "1"
                stopped[was_right] += 1
                answers[chosen].add(tuple(result))
            total += 1
    assert all(v == {("1", DASH), (DASH, "1")} for v in answers.values())
    print("Reconstructed", total, "cycles in", len(groups), "paths from contacts and rules.")
    print("First C, all-history, indexed use stopped. Previously right", stopped[True],
          "previously wrong", stopped[False])
    print("Each later C has two different destination answers and one identical total.")


def controls():
    records = rows("edits.csv")
    edits = {(r["series"], r["step"]): (r["passed1"], r["passed2"],
             r["deposit1"], r["deposit2"], r["timer1"], r["timer2"]) for r in records}
    assert len(records) == len(edits) == 56
    before = ("L", "L", "1", "1", "5", "5")
    stopped = ("-", "L", "-", "1", "5", "5")
    for s, base in (("before", before), ("suspended", stopped)):
        assert edits[s, "initial"] == base
        for name in ("E", "L", "arrival", "interval L"):
            changed = list(base)
            if name == "interval L":
                changed[4] = "6"
            if s == "before" and name in ("L", "arrival"):
                changed[2] = "0"
            assert edits[s, "change "+name] == tuple(changed)
            assert edits[s, "restore "+name] == base
    assert edits["association", "exchange stored pulse associations"] == (
        "L", "-", "1", "-", "5", "5")
    for name in ("after C", "restore associations", "restore later table entry"):
        assert edits["association", name] == stopped
    for name in ("before", "restore earlier table entry"):
        assert edits["association", name] == before
    for rule in ("depend", "fresh", "copy", "delete"):
        s = "changed dormant input " + rule
        for name in ("suspended", "change L", "1 add C", "2 add A", "3 add B",
                     "4 add A", "restore L"):
            expected = list(stopped)
            if rule == "copy":
                expected[2] = "1"
            if rule == "fresh" and name == "1 add C":
                expected[0], expected[2] = "E", "0"
            if name in ("4 add A", "restore L") and rule != "delete":
                expected[0], expected[2] = "L", ("0" if name == "4 add A" else "1")
            assert edits[s, name] == tuple(expected)
    assert edits["same class 44", "before"] == edits["same class 55", "before"] == before
    assert edits["same class 44", "after C"] == ("-", "-", "-", "-", "5", "5")
    assert edits["same class 55", "after C"] == before
    print("Checked 56 intervention records. Timer, operands, association, restoration and bypass.")


def crossed():
    counts = Counter()
    for g, i, d in product((1, 2), (0, 1), (4, 5, 6)):
        a = d + g*i
        active = 5 in (a, a-g)
        for position in (0, 1):
            ends = ["L", "L"]
            if not active:
                ends[position] = "-"
            counts[g, "EL"[i], d, a, a-g, *ends] += 128
    raw = rows("crossed.csv")
    assert len(raw) == len(counts)
    for r in raw:
        key = (int(r["gap"]), r["sender"], int(r["transit"]), int(r["age_E"]),
               int(r["age_L"]), r["passed1"], r["passed2"])
        assert counts.pop(key) == int(r["cases"])
    assert not counts
    print("Verified expected group sizes for 3,072 single additions in the item cross.")


def order_case():
    expected = []
    for h in ("ABCBCA", "ABCCBA"):
        sig = [contacts(x, "4") for x in h[2:]]
        received = [ages(contacts(x, "4"))[0] for x in h+"A"]
        live = [frozenset.intersection(*received[max(0, i-3):i]) for i in range(2, 8)]
        expected.append((sig, live))
    (one, a), (two, b) = expected
    assert a[:-1] == b[:-1] and a[-1] == {4} and b[-1] == {5}
    assert Counter(one) == Counter(two) and one[-1] == two[-1]
    assert [len(u[0]) for u in one] == [len(v[0]) for v in two]
    assert all(u[1:] == v[1:] for u, v in zip(one, two, strict=True))
    print("Order case. Even the receipt and pulse streams and every episode length agree.")
    print("Only the spacing in the middle two new examples differs. Adding A gives 4 versus 5.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave checks on.")
    prefixes()
    cycles()
    controls()
    crossed()
    order_case()

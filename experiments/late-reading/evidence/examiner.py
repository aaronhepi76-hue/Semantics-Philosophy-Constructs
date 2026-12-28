"""An arithmetic comparison with the plan. No recipient or apparatus is imported."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "records"
KINDS = ("same", "reversed", "independent")
OTHER = {"E": "L", "L": "E"}


def read(file):
    with (DATA / (file + ".csv")).open(encoding="ascii", newline="") as f:
        yield from csv.DictReader(f)


def reply(word):
    # These are the first actual evaluations of the equality expressions.
    table = {"eq(0,0)": 1, "eq(1,1)": 1, "eq(0,1)": 0, "eq(1,0)": 0}
    return table[word]


def forecast(g, source, d, p, kind):
    # Closed form from the plan. This calculation uses the true origin.
    other_age = d - g if source == "E" else d + g
    before = "EL" if 4 <= other_age <= 6 else source
    if kind == "independent":
        return before, before
    inferred = p if kind == "same" else 10 - p
    if inferred == d:
        return before, source
    if inferred == other_age:
        return before, OTHER[source]
    return before, "-"


def solution():
    if not __debug__:
        raise SystemExit("Keep assertions enabled.")
    for line in (DATA / "prepared.sha256").read_text().splitlines():
        digest, name = line.split("  ")
        assert sha256((DATA / name).read_bytes()).hexdigest() == digest
    outside = {v["episode"]: v for v in read("outside")}
    frames = {v["episode"]: v for v in read("signals")}
    assert outside.keys() == frames.keys() and len(frames) == 1728
    counts = {k: Counter() for k in KINDS}
    by_gap = {k: defaultdict(Counter) for k in KINDS}
    mistakes = {k: Counter() for k in KINDS}
    effects = {k: Counter() for k in KINDS}
    examples, seen = {}, set()
    for r in read("prepared"):
        n, k = r["episode"], r["round"]
        assert (n, k) not in seen
        seen.add((n, k))
        h, trace = outside[n], frames[n]
        a, b, source = h["first"], h["second"], h["source"]
        g, d, p = (int(h[c]) for c in ("gap", "travel", "test"))
        items = {"E": a, "L": b}
        actual = items[source]
        other = items[OTHER[source]]
        before, after = forecast(g, source, d, p, k)
        assert before == r["before"] and after == r["links"], (n, k, r)
        assert r["opposite_order"] == after == r["other_body"]
        assert r["restore_duration"] == forecast(g, source, d, d, k)[1]
        assert r["words"] == r["restore_edits"]
        # Targets survive arbitrary values at the other opening.
        for name in ("E", "L"):
            assert r[f"edit_B_{name}_links"] == after
            assert (r[f"edit_B_{name}_words"] != r["words"]) == (
                name == source and after != "-")
            assert (trace["received"] != trace[f"change_B_{name}"]) == (name == source)
        selected = "" if after == "-" else after
        # Reconstruct words independently from the actual stored cells.
        expected = [f"eq({items[x][0]},{actual[1]})" for x in selected]
        words = [] if r["words"] == "-" else r["words"].split()
        assert words == expected
        answers = [reply(word) for word in words]
        true_answer = int(actual[0] == actual[1])
        for name in ("E", "L"):
            assert (r[f"edit_{name}"] != r["words"]) == (name in selected)
        assert (r["swap_refs"] != r["words"]) == (
            bool(selected) and a[0] != b[0])
        if after == "-":
            label = "empty"
        elif after == "EL":
            label = "open"
            effects[k]["two_references_same_word" if words[0] == words[1]
                       else "two_references_different_words"] += 1
        elif after == source:
            label = "right"
            assert answers == [true_answer]
        else:
            label = "wrong"
            assert before == "EL"
            applied = items[after][0] + actual[1]
            category = ("same_as_source" if applied == actual else
                        "other_only" if applied == other else "neither")
            mistakes[k][category] += 1
            assert (answers == [true_answer]) == (category == "same_as_source")
            effects[k]["wrong_E_used_L" if source == "E" else "wrong_L_used_E"] += 1
        counts[k][label] += 1
        by_gap[k][g][label] += 1
        if before == "EL":
            effects[k]["initially_open"] += 1
        if k != "independent" and ((k == "same" and d == p) or
                                    (k == "reversed" and d + p == 10)):
            assert label == "right"

        # A small objective selection of cases from the written plan plus a
        # matched-content control, retained separately from the population.
        name = ""
        if g == 2 and source == "E" and d == 6:
            if (a, b) == ("01", "10"):
                name = f"early_test_{p}_" + ("swap" if h["exchange"] == "1" else "keep")
            if (a, b, p, h["exchange"]) == ("01", "00", 4, "1"):
                name = "same_first_values"
            if (a, b, p, h["exchange"]) == ("01", "01", 4, "1"):
                name = "identical_items"
        if (g, source, d, p, a, b, h["exchange"]) == (2, "L", 4, 4, "00", "11", "0"):
            name = "genuine_late"
        if name:
            case = examples.setdefault(name, {"outside": h, "trace": trace, "uses": {}})
            case["uses"][k] = dict(record=r, status=label, replies=answers,
                                    answer_for_true_occurrence=true_answer)
    assert len(seen) == 5184 and len(examples) == 9
    for k in ("same", "reversed"):
        assert counts[k] == dict(right=576, wrong=192, empty=960)
        assert mistakes[k] == dict(same_as_source=96, other_only=48, neither=48)
        for g in (1, 2, 3):
            assert by_gap[k][g] == Counter(right=192, wrong=64*(3-g), empty=64*(3+g))
        assert effects[k]["wrong_E_used_L"] == effects[k]["wrong_L_used_E"] == 96
    assert counts["independent"] == dict(right=1152, open=576)
    assert effects["independent"]["two_references_same_word"] == 288
    assert all(effects[k]["initially_open"] == 576 for k in KINDS)
    x, y = examples["early_test_4_swap"], examples["genuine_late"]
    assert all(x["trace"][f] == y["trace"][f] for f in ("immediate", "received", "sent"))
    assert x["outside"]["source"] != y["outside"]["source"]
    assert all(x["uses"]["same"]["record"][f] == y["uses"]["same"]["record"][f]
               for f in ("words", "links", "before", "edit_E", "edit_L"))
    return dict(episodes_per_round=len(frames), main_uses=len(seen), counts=counts,
                by_gap=by_gap, wrong_pairs=mistakes, other_effects=effects, examples=examples)


if __name__ == "__main__":
    print(json.dumps(solution(), indent=2, sort_keys=True))

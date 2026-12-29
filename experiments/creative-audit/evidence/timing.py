"""Compare constant and varying transit durations on identical visible histories."""
import csv
import hashlib
import io
import json
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit('python3 -ISB timing.py BASE')
base = Path(sys.argv[1]) / "experiments" / "late-reading" / "evidence"
items = ("00", "01", "10", "11")
actual = (4, 5, 6)
times = list(product((1, 2, 3), "EL", actual))


def read(path):
    with (base / path).open(encoding="ascii", newline="") as source:
        return list(csv.DictReader(source))


def tracks(row):
    return tuple(row[n] for n in ("immediate", "received", "sent"))


def stream(x, y, gap, origin, trip, pulse=4):
    """Build full channels directly from positions and the two transit times."""
    t = trip + gap * (origin == "L")
    item = x if origin == "E" else y
    duration = t + pulse + 1
    frames = [{0: x[0], gap: y[0]}, {t: item[1], t + pulse: "1"}, {t: "1"}]
    return tuple("".join(channel.get(i, ".") for i in range(duration)) for channel in frames)


def events(seq):
    return [(k, bit) for k, bit in enumerate(seq) if bit != "."]


def ages(view):
    t = events(view[1])[0][0]
    return tuple(t - tick for tick, _ in events(view[0]))


def choose(view, possible):
    return "".join(k for k, v in zip("EL", ages(view)) if v in possible) or "-"


def word(view, choices):
    bits = dict(zip("EL", (v for k, v in events(view[0]))))
    delayed = events(view[1])[0][1]
    return " ".join(f"eq({bits[key]},{delayed})" for key in choices if key != "-") or "-"


def kind(use, real):
    return {"EL": "open", "-": "empty"}.get(use, "right" if real == use else "wrong")


def first():
    groups = defaultdict(list)
    rounds = defaultdict(list)
    for row in read("records/calibration.csv"):
        i, r, s = tracks(row)
        (at, bit), (end, reply) = events(r)
        assert events(i) == [(0, "0")] and events(s) == [(at, "1")] and bit == reply == "1"
        assert len(i) == len(r) == len(s) == end + 1
        assert (at, end - at) == (int(row["measured_age"]), int(row["measured_test"]))
        rounds[row["round"], row["reverse_order"]].append((at, end - at))
    names = ["same", "reversed", "independent"]
    for n in names:
        pairs = rounds[n, "0"]
        assert pairs == rounds[n, "1"][::-1]
        assert all(Counter(c) == {v: 3 for v in actual} for c in zip(*pairs))
    world = read("records/outside.csv")
    signals = read("records/signals.csv")
    prepared = {(r["episode"], r["round"]): r for r in read("records/prepared.csv")}
    all_input = set(product(items, items, (1, 2, 3), "EL", actual, actual, (0, 1)))
    edits = Counter()
    outcomes = defaultdict(Counter)
    for h, r in zip(world, signals, strict=True):
        ep = h["episode"]
        assert ep == r["episode"]
        x, y = h["first"], h["second"]
        gap, src, d, p = int(h["gap"]), h["source"], int(h["travel"]), int(h["test"])
        all_input.remove((x, y, gap, src, d, p, int(h["exchange"])))
        view = tracks(r)
        assert view == stream(x, y, gap, src, d, p)
        observed_src = "".join(b for b in "EL" if r["change_B_" + b] != view[1])
        assert observed_src == src
        groups[view].append((src, p == d))
        for n in names:
            a = prepared.pop((ep, n))
            pairs = rounds[n, "0"]
            prior = choose(view, {u for u, _ in pairs})
            use = choose(view, {u for u, v in pairs if v == p})
            assert prior == a["before"] and use == a["links"] == a["opposite_order"] == a["other_body"]
            assert choose(view, {u for u, v in pairs if v == d}) == a["restore_duration"]
            assert word(view, use) == a["words"] == a["restore_edits"]
            inferred = "".join(k for k in "EL" if a["edit_" + k] != a["words"]) or "-"
            assert use == inferred
            for k in "EL":
                assert a[f"edit_B_{k}_links"] == use
                assert (a[f"edit_B_{k}_words"] != a["words"]) == (k == src and use != "-")
            edits["episodes"] += 1
            edits["immediate_edits"] += 2
            edits["immediate_changed_in_new_copy"] += len(use.strip("-"))
            edits["references_changed_on_fresh_attachment"] += use in ("E", "L")
            edits["delayed_edit_changed_words_when_reattached"] += use != "-"
            outcomes[n][kind(use, src)] += 1
    assert not all_input and not prepared
    bound = same = ambiguous = 0
    for group in groups.values():
        freq = Counter(s for s, _ in group)
        assert set(freq.values()) == {4}
        ambiguous += len(freq) == 2
        bound += len(group) - max(freq.values())
        required = {s for s, eq in group if eq}
        assert len(required) <= 1
        if required:
            same += sum(s not in required for s, _ in group)
    assert (len(groups), ambiguous, bound, same) == (360, 72, 288, 192)
    redo = json.loads((base / "records/registration.json").read_text())
    assert edits == Counter(redo["counts"])
    assert redo["counts"]["immediate_changed_in_old_copy"] == 0
    print("One opening during calibration:", {n: dict(c) for n, c in outcomes.items()})
    print("Complete groups / ambiguous / always-single minimum / equal-only minimum:",
          len(groups), ambiguous, bound, same)
    print("Predicted edit counts from the prepared selections agree with the registration summary.")
    print("These calculations do not repeat in-memory interventions.")


def crossed():
    starts = read("pairs/starts.csv")
    assert len(starts) == 18
    for i, (g, s, d) in enumerate(times):
        r = starts[i]
        assert (int(r["episode"]), int(r["gap"]), r["source"], int(r["d"])) == (i, g, s, d)
        assert tracks(r) == stream("01", "11", g, s, d)
    original = {(int(r["first"]), int(r["second"]), int(r["gap"]), r["source"], int(r["d"])): r
                for r in read("pairs/later.csv")}
    batches = {(int(r["first"]), int(r["second"])): r["sha256"] for r in read("pairs/items.csv")}
    groups = defaultdict(list)
    pair_counts, raw = Counter(), Counter()
    shortcuts = false_word_right = 0
    for i, j in product(range(18), repeat=2):
        a, b = tracks(starts[i]), tracks(starts[j])
        overlap = set(ages(a)).intersection(ages(b))
        lengths = {times[i][2], times[j][2]}
        if len(overlap) == 1:
            key = "seen" if lengths & overlap else "never"
        else:
            key = "both" if overlap else "empty"
        pair_counts[len(lengths), key] += 1
        buf = io.StringIO(newline="")
        writer = csv.writer(buf, lineterminator="\n")
        for x, y in product(items, repeat=2):
            for g, s, d in times:
                vv = stream(x, y, g, s, d)
                use = choose(vv, overlap)
                w = word(vv, use)
                writer.writerow((x, y, g, s, d, *vv, use, w))
                if (x, y) == ("01", "10"):
                    r = original.pop((i, j, g, s, d))
                    assert tracks(r) == vv and (r["links"], r["words"]) == (use, w)
                    assert r["kept"] == (" ".join(map(str, sorted(overlap))) or "-")
                    assert ("".join(k for k in "EL" if r["edit_" + k] != w) or "-") == use
                    assert "".join(k for k in "EL" if r["change_B_" + k] != vv[1]) == s
                raw[kind(use, s)] += 1
                false_word_right += kind(use, s) == "wrong" and w == word(vv, s)
                shortcuts += ("E" if events(vv[1])[0][1] == "1" else "L") != s
                # No hidden labels in this grouping. All three visible histories count.
                groups[a, b, vv].append((s, len(lengths | {d}) == 1))
        assert hashlib.sha256(buf.getvalue().encode("ascii")).hexdigest() == batches.pop((i, j))
    assert not original and not batches
    ref = json.loads((base / "pairs/items.json").read_text())
    assert raw == ref["outcomes"] and shortcuts == ref["checks"]["shortcut_wrong"]
    assert false_word_right == ref["checks"]["wrong_with_right_word"]
    print("Earlier pairs by number of actual durations and shared ages:", dict(pair_counts))
    print("All 324 digests and 5,832 restricted later uses match.")
    print("Crossed items:", dict(raw), "wrong with right word:", false_word_right, "shortcut misses:", shortcuts)
    classes, duties, errors, original_to_rival, rival = (Counter() for _ in range(5))
    always = forced = constant = 0
    for (a, b, test), worlds in groups.items():
        freq = Counter(s for s, _ in worlds)
        always += len(worlds) - max(freq.values())
        required = {s for s, equal in worlds if equal}
        classes[len(required)] += 1
        duties[len(required)] += sum(equal for _, equal in worlds)
        complete = set(ages(a)) & set(ages(b))
        rule = choose(test, complete)
        candidate = choose(test, complete & set(actual))
        assert set(candidate.strip("-")) == required
        if len(required) == 1:
            forced += sum(s not in required for s, _ in worlds)
        for s, equal in worlds:
            constant += equal
            if equal and len(required) == 1:
                assert candidate == s
            old, new = kind(rule, s), kind(candidate, s)
            original_to_rival[old, new] += 1
            rival[new] += 1
            if old == "wrong":
                chosen_age = ages(test)["EL".index(rule)]
                errors[chosen_age] += 1
                assert (chosen_age in actual) == (len(required) == 1 and s not in required)
    assert always == ref["checks"]["minimum_wrong_if_always_one"]
    assert forced == rival["wrong"]
    print("New calculation. All three episodes grouped by complete visible traces:", len(groups))
    print("By number of distinct constant origins, groups:", dict(classes), "constant histories:", dict(duties))
    print("All constant histories:", constant, "always-single minimum:", always)
    print("Raw wrong singles by chosen age:", dict(sorted(errors.items())))
    print("Minimum when exact on uniquely determined constant origins only:", forced)
    print("Rival with range:", dict(rival), "raw to rival:", dict(original_to_rival))


first()
crossed()

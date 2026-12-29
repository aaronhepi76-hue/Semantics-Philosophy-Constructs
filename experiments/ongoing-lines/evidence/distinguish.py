"""The examiner looks for common separating records, then checks both recipients."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from table import begin
from compare import representatives, answer
from contacts import parse, events_text, A, B
from oracle import placements
from probes import separate


def check(a, b, d):
    words = (a, b)
    alarm = [begin(d, True).after(x) for x in words]
    plain = [begin(d, False).after(x) for x in words]
    assert all(s.K is not None for s in alarm)
    proof = separate(a, b, d, alarms=True)
    contact = separate(a, b, d, alarms=False)
    assert (proof is None) == (alarm[0] == alarm[1]), (words, d)
    assert (contact is None) == (plain[0] == plain[1]), (words, d)
    if proof is None:
        assert contact is None
        return dict(case="equal", events=0)
    kind, extra = proof
    lawful = contact is not None
    assert (kind != "alarm") == lawful
    if lawful:
        assert contact == proof
    full = (a+extra, b+extra)
    options = [placements(word, d) for word in full]
    assert sum(map(bool, options)) == 1 + int(lawful), (kind, d, full)
    lines = sorted({e[1] for e in full[0] if e[0] == "read"})
    assert set(lines) == {e[1] for e in full[1] if e[0] == "read"}
    expected = [[answer(available, lines, w) for w in lines] for available in options]
    assert expected[0] != expected[1], (words, d, kind, extra, expected)
    for j in range(2):
        for old in (alarm[j], plain[j]):
            if options[j] or old.alarms:
                new = old.after(extra)
                assert [new.answer(w) for w in lines] == expected[j]
    ix = next(i for i in range(len(lines)) if expected[0][i] != expected[1][i])
    return dict(case=kind, events=len(extra), line=lines[ix],
                responses=[s[ix] for s in expected], sequel=extra)


def pairs(d, names):
    prefixes = representatives(d, names)
    tally = Counter()
    examples = {}
    for a, b in combinations(prefixes, 2):
        info = check(a, b, d)
        key = info["case"]
        assert key != "equal"
        tally[key] += 1
        if key not in examples or info["events"] < examples[key]["events"]:
            examples[key] = dict(inputs=list(map(events_text, (a, b))), **info)
    assert sum(tally.values()) == len(prefixes) * (len(prefixes)-1) // 2
    plain = {begin(d, False).after(w) for w in prefixes}
    return dict(d=d, lines=names, representatives=len(prefixes), truthful_descriptions=len(plain),
                pairs=sum(tally.values()), by_case=dict(sorted(tally.items())),
                one_per_case=examples)


def extra_cases():
    # The first pair differs truthfully. An alarm also separates by a
    # different input, so searching only until the first alarm could mislead.
    examples = [(0, "W0 P W1 P X0", "W0 P W1 X1"),
                (1, "W0 P P W1 W0", "W0 P P P P W1 W0 W1 W0"),
                (1, "W0 W1 P", "W0 P W1"),
                (1, events_text(A), events_text(B)),
                (1, events_text(A) + " P P X1 X0", events_text(B) + " P P X1 X0"),
                (1, "X0 Y0 P Q Y1 X1", "X0 Y0 P Y1 Q X1"),
                (2, "", "P"),
                (7, "P P X0", "X1 Q")]
    results = []
    for d, x, y in examples:
        forward = check(parse(x), parse(y), d)
        backward = check(parse(y), parse(x), d)
        assert forward["case"] == backward["case"]
        results.append(dict(d=d, inputs=[x, y], **forward))
    assert results[0]["case"] == "reserve" and results[1]["case"] == "equal"
    assert results[4]["case"] == "alarm"
    return results


def spare_regression():
    for d in range(12):
        a, b = [tuple(("read", "X", bit ^ (j % 2)) for j in range(d+1))
                for bit in (0, 1)]
        assert check(a, b, d)["case"] == "reserve"
        suffix = (("move", "P"), ("read", "X", 1 ^ (d % 2)))
        assert [begin(d, False).after(x+suffix).answer("X") for x in (a, b)] == [
            ("fixed", "P"), ("open",)]
    return dict(allowances=list(range(12)), counts="d changes", open_alternative=True)


if __name__ == "__main__":
    records = [pairs(d, names) for names in [(), ("X",), ("Y",), ("X", "Y")] for d in range(3)]
    assert [r["pairs"] for r in records[-3:]] == [780, 1326, 1540]
    print(json.dumps(dict(through_four=records, single_regression=spare_regression(),
                          additional_both_orders=extra_cases()), separators=(",", ":")))

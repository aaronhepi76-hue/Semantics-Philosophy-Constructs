"""Audit study records 19 and their links to 15 with an independent prefix walk.

Run with python3 -ISB check_joint.py STUDY_ROOT. Only the standard library
and the recorded results are used. This reads no implementation modules.
"""
from collections import Counter
from gzip import open as gzopen
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys


def read(folder, name):
    if name.endswith(".gz"):
        with gzopen(folder / name, "rt", encoding="utf-8") as stream:
            return [json.loads(line) for line in stream]
    return json.loads((folder / name).read_text(encoding="utf-8"))


def pair(word, inverted):
    """Predicted outputs ordered by erasable bit 0 then 1."""
    assert word and set(word) <= set("ab")
    height = low = high = 0
    for letter in word:
        height += 1 if letter == "a" else -1
        low = min(low, height)
        high = max(high, height)
    if height == 0 and low == 0:
        return [1 - inverted] * 2
    if height == 0 and high == 0:
        return [inverted] * 2
    return [1, 0]


def verdict(values):
    options = set(values)
    assert options and options <= {0, 1}
    return options.pop() if len(options) == 1 else "?"


def old_cases(records):
    words = ["".join(seq) for size in range(1, 11)
             for seq in product("ab", repeat=size)
             if "".join(seq) not in {"a", "ab", "ba"}]
    words.extend("a"*size + "b"*size for size in (17, 41, 128, 513))
    words.extend(["b"*41 + "a"*41, "a"*127 + "b"*128,
                  "ab"*73, "a"*54 + "b"*53])
    assert len(words) == 2051
    assert read(records, "15-inputs.json") == words
    original = [pair(word, 0)[1] for word in words]
    assert read(records, "15-after.json") == original
    before = read(records, "15-before.json")
    releases = read(records, "15-releases.json")
    expected = set(product(("ab", "ba"), (0, 1), permutations(range(3))))
    for row, release in zip(before, releases, strict=True):
        name, inv, order = row["name"], row["invert"], tuple(row["order"])
        expected.remove((name, inv, order))
        items = [[name[0], inv], [name, 1 - inv], [name[::-1], inv]]
        assert (release["mark"], release["invert"]) == (name, inv)
        assert release["log"] == [items[n] for n in order]
        assert release["chosen"] == 1 - inv
        assert row["bits"] == [bit ^ inv for bit in original]
    assert not expected
    controls = read(records, "15-controls.json")
    assert [row["word"] for row in controls] == [
        "aabb", "bbaa", "aa", "b", "baab", "abba", "abab", "baba", "ab", "a", "ba"]
    recovered = []
    for row in controls:
        word = row["word"]
        assert row["full"]["value"] == row["restored"]["value"] == pair(word, 0)[1]
        old = row["no_first"]["value"]
        assert old == {"ab": 1, "ba": 0}.get(word, "?")
        if old == "?" and verdict(pair(word, 0)) != "?":
            recovered.append(word)
    assert recovered == ["aabb", "bbaa", "abab", "baba"]
    print("15 overlap matches 24 releases and 2,051 old words.")
    print("No-first controls with recoverable answers:", ", ".join(recovered))
    return words


def check_conflict(records):
    long = "a"*17 + "b"*17
    conflict = read(records, "15-conflict.json")
    raw = conflict["raw"]
    assert raw == {"a": 0, "ab": 1, "ba": 0, long: 0}
    assert pair(long, 0) == [1, 1]
    assert conflict["ports"][long] == ["!", 0]
    # Each function respects the erasure law on all words by construction.
    # The modulo example permits exactly multiples of 17 b's to disappear.
    examples = {"ab": lambda w: 0,
                "ba": lambda w: int(w.count("b") % 17 != 0),
                long: lambda w: pair(w, 0)[1]}
    for removed, example in examples.items():
        misses = {word for word, bit in raw.items() if example(word) != bit}
        assert misses == {removed}
    print("15 conflict still forced without a. All three one-deletion witnesses pass.")


def check_joint(records, continued):
    joint = read(records, "19-joint.json")
    diagonal = [[0, 0], [1, 1]]
    square = [[0, 0], [0, 1], [1, 0], [1, 1]]
    crossed = [[0, 1], [1, 0]]
    assert joint["links"] == [diagonal, square, crossed, diagonal]
    words = ["a", "b", "b"*25, "a"*35+"b"*36, "ab"*17+"ba"*11]
    assert len(joint["results"]) == 10
    for row, terms in zip(joint["results"], combinations(words, 2), strict=True):
        vals = [pair(word, 0) for word in terms]
        assert vals == [[1, 0], [1, 0]]
        assert row["terms"] == list(terms)
        assert row["possibilities"] == vals
        joint_sets = [{(vals[0][i], vals[1][j]) for i, j in links}
                      for links in joint["links"]]
        for each in joint_sets:
            assert {x for x, y in each} == {y for x, y in each} == {0, 1}
        effects = [verdict(int(x == y) for x, y in each) for each in joint_sets]
        assert row["effects"] == effects == [1, "?", 0, 1]
        # The two recorded continuations test equality within one setting.
        real = {tuple(continued[0, 0, first][w] for w in terms) for first in (0, 1)}
        assert real == joint_sets[0] == {(0, 0), (1, 1)}
    print("19 joint. Ten pairs retain both marginals under four linkings.")
    print("Effects are 1, ?, 0, 1. Only the diagonal occurs within one fixed law.")


def main(root):
    records = root / "records"
    old = old_cases(records)
    check_conflict(records)
    more = ["a"*23+"b"*23, "b"*99+"a"*99, "ab"*17+"ba"*11,
            "b"*25, "a"*35+"b"*36]
    words = old + more
    assert len(set(words)) == len(words) == 2056
    before = read(records, "19-before.jsonl.gz")
    after = read(records, "19-after.jsonl.gz")
    summary = []
    continued = {}
    for entry, (inv, rev) in zip(before, product((0, 1), repeat=2), strict=True):
        assert (entry["inv"], entry["rev"]) == (inv, rev)
        starts = [["ab", 1-inv], ["ba", inv]]
        assert entry["start"] == (starts[::-1] if rev else starts)
        counts = Counter()
        additional = []
        for n, (word, row) in enumerate(zip(words, entry["panel"], strict=True)):
            possibilities = pair(word, inv)
            common = verdict(possibilities)
            assert row == [word, "?", possibilities, common,
                           possibilities[0], common], (inv, rev, n, word)
            if n < len(old):
                counts[str(common)] += 1
            else:
                additional.append(common)
        assert (counts[str(inv)], counts[str(1-inv)], counts["?"]) == (64, 68, 1919)
        assert additional == [1 - inv, inv, "?", "?", "?"]
        summary.append([inv, rev, [[k, counts[k]] for k in sorted(counts)]])
        for first in (0, 1):
            pole = 1 - first
            answers = [pair(word, inv)[pole] for word in words]
            pos = 4*inv + 2*rev + first
            assert after[pos] == [inv, rev, first, pole, answers], (inv, rev, first)
            continued[inv, rev, first] = dict(zip(words, answers), a=first)
        differences = 0
        for word, _, _, common, duplicate, restored in entry["panel"]:
            x, y = [continued[inv, rev, first][word] for first in (0, 1)]
            if x == y:
                assert common == duplicate == restored == x
            else:
                assert (x, y) == (0, 1)
                assert common == restored == "?" and duplicate == 1
                differences += 1
        assert differences == 1922
    assert len(after) == 8
    assert read(records, "19-split.json") == summary
    print("19 matches 4 panels of 2,056 rows and 8 continuations of 2,056 replies.")
    print("Per panel, 132 old and 2 additional common answers. No changes.")
    print("All 1,919 old and 3 additional open answers follow the later bit on a.")
    check_joint(records, continued)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        sys.exit("Usage with assertions enabled: python3 -ISB check_joint.py STUDY_ROOT")
    main(Path(sys.argv[1]))

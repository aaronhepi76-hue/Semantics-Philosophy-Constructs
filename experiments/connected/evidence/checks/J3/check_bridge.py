"""Check records 18 and 21 against the two streams in 16.
Run python3 -ISB check_bridge.py STUDY_ROOT. The study code is read as
syntax for an interface check. No study code is imported or executed.
"""
import ast
from functools import lru_cache
import gzip
from itertools import product
import json
from pathlib import Path
import sys


def read(folder, name):
    return json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))


def check_syntax(root):
    # Check the scope of the claim about forgetting, under ordinary Python
    # value semantics. The driver still knows the original gate and source.
    def inspect(filename):
        tree = ast.parse((root / filename).read_text(encoding="utf-8"))
        return {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}

    a, b = inspect("route.py"), inspect("same.py")
    for func, names in [
        (a["forego"], "amount report path route GAP"),
        (b["make"], "p frame"),
        (b["later"], "handed link copy make frame sorted set x common"),
        (b["route"], "replies w options answers len set GAP"),
    ]:
        used = {n.id for n in ast.walk(func) if isinstance(n, ast.Name)
                and isinstance(n.ctx, ast.Load)}
        assert used == set(names.split()), (func.name, used)
        assert not any(isinstance(n, ast.Attribute) for n in ast.walk(func))

    def keyword(body, name):
        matches = [ast.unparse(n.value) for n in ast.walk(body)
                   if isinstance(n, ast.keyword) and n.arg == name]
        assert len(matches) == 1
        return matches[0]

    assert keyword(a["experiments"], "lost") == "forego(sig.value, report, None)"
    assert keyword(b["main"], "lost") == "later(base, frame)"
    assert keyword(b["main"], "independent") == "later(base, frame, copy=x)"
    print("Lost calls receive no ancestry or gate. The extra copy uses x itself.")


@lru_cache(None)
def ends(w, rules):
    """Collect all terminal remainders, trying every possible next deletion."""
    children = {w[:i] + w[i+len(p):] for i in range(len(w))
                for p in rules if w.startswith(p, i)}
    if not children:
        return frozenset([w])
    return frozenset().union(*(ends(v, rules) for v in children))


def reduce_one(w, rules):
    (unique,) = ends(w, rules)
    return unique


def route18(records):
    first = {"a": 0, "ab": 1, "ba": 0}
    # Erasing a would force opposite readings on b. Erasing ab remains viable.
    assert reduce_one("ab", ("a",)) == reduce_one("ba", ("a",)) == "b"
    readings = []
    for direct, law in product([False, True], repeat=2):
        log = dict(first, aab=0) if direct else first
        pair = {}
        for w in ["aab", "ab", "aabb"]:
            r = reduce_one(w, ("ab",)) if law else w
            pair[w] = [log.get(w, "?"), 1 if r == "" else first.get(r, "?")]
        readings.append([direct, law, pair])

    links = [[name, side] for name in ("receipt", "removal") for side in range(2)]
    separate = [1, [["separate", "ab"]]]
    def delivered(i, value):
        name, side = links[i]
        return [value, [["made", name], ["delivery", name, side], ["filed", "aab"]]]

    prior = read(records, "18-prior")
    same = readings[-1][2]["aab"]
    assert same == [0, 0]
    signals = [[delivered(i, 0), separate] for i in range(4)]
    assert prior == dict(computations=readings, ordered_links=links, signals=signals)

    uses = read(records, "18-uses")
    assert uses["common_lost_state"] == [0, separate, same, "aab"]
    signatures = set()
    wrong = 0
    panel = []
    for i in range(4):
        # Four independent interventions, each flipping one wire to one.
        outcomes = []
        for j in range(4):
            wires = [0] * 4
            wires[j] = 1
            effect = bool(wires[i])
            outcomes.append(effect)
            coarse = links[i][0] == links[j][0]
            wrong += coarse != effect
            # Rival fixed switch. No need for the original derivations.
            def act(k):
                return "withheld" if k == j else "ab"
            controls = dict(normal=act(i), same_source_other_delivery=act(i ^ 1),
                            other_source=act(i ^ 2), descriptive_copy_only="ab",
                            lost="?", no_report="ab", restored=act(i),
                            separate="ba", recomputation=same)
            panel.append(dict(original=i, report=j, depends=effect,
                              after_early_change=delivered(i, wires[i]),
                              coarse_alarm=coarse, acts=controls))
        signatures.add(tuple(outcomes))
    assert uses["panel"] == panel
    assert wrong == len(signatures) == 4
    print("18 matches 4 receipt/grant pairs and 16 interventions. A fixed switch")
    print("matches all acts. Four delivery profiles, four errors using only source.")

    words = ["ab", "ba"]
    before, after = [], []
    for i in range(2):
        forms = [words[i], words[1-i], "?", words[i], words[i]]
        before.append(dict(attachment=i, formed=forms, compatible=words))
        after.append(dict(index=i, access=[first.get(w, "?") for w in forms],
                          supplied_later=first[words[i]], two_possible=[0, 1]))
    assert read(records, "18-formed") == before
    assert read(records, "18-retrieved") == after
    print("18 also matches both old word selections and ten accesses.")


def stream16(records):
    sources, boundary = {}, []
    with gzip.open(records / "16-stream.jsonl.gz", "rt", encoding="utf-8") as f:
        for label, rules in [("plain", ("aA", "bB")), ("extended", ("aA", "bB", "aaaBBB"))]:
            stock = ()
            source = sources[label] = {}
            for n in range(1, 7):
                for tup in product("abAB", repeat=n):
                    w = "".join(tup)
                    prior = int(reduce_one(w, stock) == "")
                    bit = int(reduce_one(w, rules) == "")
                    if prior != bit:
                        assert bit == 1
                        stock += (w,)
                    assert json.loads(next(f)) == [label, w, prior, bit, len(stock)]
                    source[w] = bit
                if n == 4:
                    boundary.append((list(map(list, source.items())), stock))
            assert len(source) == 5460 and stock == rules
        assert f.read() == ""
    assert boundary[0] == boundary[1]
    prefix, stock = boundary[0]
    assert len(prefix) == 340 and stock == ("aA", "bB")
    assert [w for w in sources["plain"] if sources["plain"][w] != sources["extended"][w]] == ["aaaBBB"]
    print("16 matches 10,920 stream events under every deletion order.")
    return prefix, stock, sources


def form21(records, prefix, stock):
    early = dict(prefix)
    alternatives = []
    for piece in ["aB", "bA"]:
        u = reduce_one(piece, stock)
        whole = "a" + u + "B"
        assert u == piece and early[u] == early[whole] == 0
        alternatives.append([u, whole, early[whole]])
    common = dict(old_result=0, alternatives=alternatives, stock=list(stock))
    carried = [[common, entry[0]] for entry in alternatives]
    assert read(records, "21-boundary") == dict(original=prefix, carried=carried)

    # Fix the choices without access to later replies. Check a rival using
    # only one letter and a fixed two-entry table for this one frame.
    fixed = {"a": "aaaBBB", "b": "aabABB"}
    both = sorted(fixed.values())
    assert all(w not in early for w in both)
    plans = []
    for i in range(2):
        x, y = carried[i][1], carried[1-i][1]
        assert fixed[x[0]] == "aa" + x + "BB"
        choice = [fixed[x[0]]]
        plans.append(dict(carried=choice, independent=choice, lost=both,
                          restored=choice, supplied=choice, switched=[fixed[y[0]]]))
    assert read(records, "21-formed") == plans
    print("21 matches the 340-entry boundary. Both pieces survive unchanged.")
    print("A first-letter table reproduces all 12 choices, including controls.")
    return plans


def check_results(records, plans, sources):
    result = {}
    for label, source in sources.items():
        def common(words):
            values = {source[w] for w in words}
            return values.pop() if len(values) == 1 else "?"
        replies = [{k: common(v) for k, v in choices.items()} for choices in plans]
        pairs = [[w, source[w]] for w in plans[0]["lost"]]
        assert [b for w,b in pairs] == [int(label == "extended"), 0]
        result[label] = dict(answers=replies, pairs=pairs)
    assert read(records, "21-results") == result
    print("21 requires two choices for the particular act in either world.")
    print("The two corresponding bits agree in plain and differ in extended.")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        sys.exit("Run with python3 -ISB check_bridge.py STUDY_ROOT")
    root = Path(sys.argv[1])
    folder = root / "records"
    check_syntax(root)
    route18(folder)
    prefix, stock, sources = stream16(folder)
    plans = form21(folder, prefix, stock)
    check_results(folder, plans, sources)

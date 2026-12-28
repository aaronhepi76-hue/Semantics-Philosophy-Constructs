"""I2. Run with one positional STUDY_ROOT. No study imports."""
import gzip
import json
import sys
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("Run python3 check_more.py STUDY_ROOT with assertions enabled")
records = Path(sys.argv[1]) / "records"


def read(name):
    return json.loads((records / ("16-" + name + ".json")).read_bytes())


def rows(name):
    with gzip.open(records / ("16-" + name + ".jsonl.gz")) as f:
        return list(map(json.loads, f))


@lru_cache(None)
def ends(w, rules):
    # Explore all reachable terminal strings, including every overlapping move.
    shorter = {w[:i] + w[i+len(r):] for i in range(len(w))
               for r in rules if w.startswith(r, i)}
    return set().union(*(ends(v, rules) for v in shorter)) if shorter else {w}


def residual(w, rules):
    r, = ends(w, rules)
    return r


def bit(w, rules):
    return int(residual(w, rules) == "")


basic = ("aA", "bB")
extra = "aaaBBB"
trial = "a"*13 + extra + "A"*13
future = [trial, "a"*16+"A"*16, "A"+trial, "b"+extra+"B", "b"*15+"A"*15]
expected, snapshots, actual = [], [], []
for source, laws, bound in (("plain", basic, 2), ("extended", basic+(extra,), 6)):
    seen, stock, states = {}, (), []
    for length in range(1, 7):
        for w in map("".join, product("abAB", repeat=length)):
            prior = bit(w, stock)
            reply = bit(w, laws)
            assert prior <= reply
            # Independent stock construction via minimality in the contact record.
            if reply and not any(seen.get(w[i:j]) for i in range(length)
                                 for j in range(i+1, length+1)):
                stock += (w,)
            seen[w] = reply
            expected.append([source, w, prior, reply, len(stock)])
        if length not in (2, 4, 6):
            continue
        views = []
        for w in future:
            assert w not in seen
            r = residual(w, stock)
            now = int(not r)
            simple = seen.get(r, "?") if r else 1
            guarded = now if length >= bound else simple
            cut = bit(w, tuple(x for x in stock if x != extra))
            views.append(dict(w=w, provisional=now, simple=simple, with_bound=guarded,
                              retained=seen.get(extra, "?"), cut=cut, restored=now))
            assert ends(r, laws) == ends(w, laws)  # old valid deletions survive
        states.append(dict(through=length, receipts=len(seen), formed=list(stock),
                           granted_max=bound, views=views))
    assert stock == laws
    snapshots.append(dict(source=source, snapshots=states))
    for i, w in enumerate(future):
        b = bit(w, laws)
        actual.append([source, w, b])
        for state in states:
            view = state["views"][i]
            assert all(view[k] in (b, "?") for k in ("simple", "with_bound"))
            if state["through"] >= bound:
                assert view["with_bound"] == b
assert rows("stream") == expected and read("before") == snapshots and read("after") == actual
print("Stream rows", len(expected), "changes", [(s, w) for s,w,p,b,_ in expected if p != b])
print("All 30 views and 10 later replies agree. Stock extensions preserved the replies.")
for i in (0, 3):
    view = snapshots[1]["snapshots"][-1]["views"][i]
    assert [view[k] for k in ("retained", "provisional", "cut", "restored")] == [1,1,0,1]
assert seen["Aa"] == 0 and "Aa"+future[2] == "A"+"aA"+trial
assert snapshots[1]["snapshots"][1]["views"][2]["simple"] == "?"
print("Two decisive cuts. The A-prefixed trial after length four has a gap despite forced 0.")

choices = rows("choices")
assert len(choices) == 64
options = ["a"+"b"*n+"A" for n in range(1, 37)]
for mask, (given, panel) in zip(product(range(2), repeat=6), choices):
    rules = basic + tuple(w for w,b in zip(options, mask) if b)
    assert list(mask) == given
    assert panel == [[bit(x, rules) for x in (w, "b"+w+"B", "A"+w, "aaa"+w+"AAA")]
                     for w in options[:6]] == [[b,b,0,b] for b in mask]
squares = basic + tuple(w for n,w in enumerate(options,1) if isqrt(n)**2 == n)
stock, log = (), []
for w in basic + tuple(options):
    assert bit(w, stock) == 0
    reply = bit(w, squares)
    if reply:
        stock += (w,)
    log.append([w, 0, reply, list(stock)])
assert rows("growing") == log and stock == squares
print("All 64 selections, 1536 panel entries and 38 growth rows agree.")

pair = ("aa","ab","ba","bb")
assert ends("aab", pair) == {"a","b"}
assert read("parity") == dict(original="aab", pieces=list(pair), residues=["b","a"], output=0)
assert bit("aab", ("a",)) == 0 != bit("a", ("a",))
print("Parity leaves a or b. Under a separate all-a source, saved a gives 1 but aab gives 0.")

word = "abBA"
proper = {word[i:j] for i in range(4) for j in range(i+1, 5)} - {word}
assert all(bit(x, basic) == bit(x, ("bB",)) for x in proper)
assert bit(word, basic) == 1 and bit(word, ("bB",)) == 0
print("All proper factors of abBA agree across two sources that disagree on abBA.")

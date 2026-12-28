"""K2 r1. Run python3 verify.py STUDY_ROOT. Read-only study audit."""
import gzip, json, sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

if len(sys.argv) != 2 or not __debug__:
    raise SystemExit("Run python3 verify.py STUDY_ROOT with assertions enabled.")
folder = Path(sys.argv[1]) / "records"
def rows(name):
    with gzip.open(folder / (name + ".jsonl.gz"), "rt") as f:
        yield from map(json.loads, f)

def trim(w, pieces):
    # Simultaneously remove disjoint occurrences of each piece, to closure.
    while True:
        last = w
        for piece in pieces:
            w = w.replace(piece, "")
        if w == last:
            return w

laws = {"plain": ["aA", "bB"], "extended": ["aA", "bB", "aaaBBB"]}
stream = {k: {} for k in laws}
for world, w, _, bit, _ in rows("16-stream"):
    assert w not in stream[world] and bit == int(not trim(w, laws[world]))
    stream[world][w] = bit
plain, extended = stream.values()
prefix = list(plain.items())[:340]
assert prefix == list(extended.items())[:340] and all(len(w) <= 4 for w,_ in prefix)
stock = []
for w, b in prefix:
    if b and trim(w, stock):
        stock.append(w)
assert stock == ["aA", "bB"]
def insertions(w):
    return [w[:i] + t + w[i:] for i in range(3) for t in stock]

expected = Counter((k, pair[::sense], i, j)
                   for k, pair, sense, i, j in product(laws, product(insertions("aB"), insertions("bA")),
                                                        (1,-1), (0,1), (0,1)))
seen, totals = Counter(), Counter()
views, first = defaultdict(set), defaultdict(set)
for h, (r, t) in enumerate(zip(rows("22-before"), rows("22-after"), strict=True)):
    k, raw, i, j = r["world"], tuple(r["raw"]), r["old"], r["current"]
    seen[k, raw, i, j] += 1
    assert t["index"] == h and (h // 2) % 2 == i
    def read(w):
        return int(not trim(w, laws[k]))
    short = [trim(w, stock) for w in raw]
    assert sorted(short) == ["aB", "bA"] and all(dict(prefix)[w] == 0 for w in raw)
    assert all((w.count("a")-w.count("A") == 1) == (s == "aB") for w,s in zip(raw, short))
    def contact(a, b):
        sent = ["a" + short[a] + "B", "aa" + short[b] + "BB"]
        return [sent, [stream[k][w] for w in sent]]
    x, y = r["received"]
    assert x == 0 and [r["sent"], [x,y]] == contact(i,j)
    assert r["intervention"] == contact(1-i,1-j) and r["copy"] == [x,1-y]
    truth = read("baa" + raw[i] + "BBB")
    assert truth == t["correct_old_result"]
    assert set(r["components"]) == {"fixed","may_change","no_live","no_reduction","no_reduction_limited","other_now"}
    projected = {}
    for mode, data in r["components"].items():
        choices = list(raw) if mode.startswith("no_reduction") else short
        latest = {"no_live": "?", "other_now": 1-y}.get(mode, y)
        cal = [[read("a"*d + u + "B"*d) for u in choices] for d in (1,2)]
        if mode == "no_reduction_limited":
            cal[1] = ["?", "?"]
        assert cal[0] == [0,0]
        links = [[a,b] for a,b in product((0,1), repeat=2)
                 if (mode == "may_change" or a == b)
                 and (latest == "?" or cal[1][b] in ("?", latest))]
        keep = [choices[a] for a in sorted({a for a,b in links})]
        assert data == dict(calibrated=cal, forms=choices, kept=keep, links=links)
        projected[mode] = ["baa" + w + "BBB" for w in keep]
    fixed = projected["fixed"]
    projected["restore"] = projected["after_copy_change"] = fixed
    projected["switch"] = ["baa"+w+"BBB" for w in short[::-1] if len(fixed)==2 or "baa"+w+"BBB" not in fixed]
    assert r["later"] == projected
    panel = {k2: list(map(read, words)) for k2,words in projected.items()}
    common = {m: ("!" if not z else z[0] if len(set(z))==1 else "?") for m,z in panel.items()}
    assert t["panel"] == panel and t["common"] == common
    assert common["fixed"] == y == common["no_reduction"]
    assert all(len(w)>6 and w not in stream[k] for z in projected.values() for w in z)
    if k == "extended":
        assert fixed == ["baa" + short[j] + "BBB"] and (y == truth) == (i == j)
        assert common["switch"] == 1-y
        assert all(common[m] == "?" for m in ("may_change","no_live","no_reduction_limited"))
    else:
        assert len(fixed)==2 and truth == y == 0 and common["other_now"]=="!"
    if h in (288,291):
        print("witness", h, k, raw, "old/current", i, j, "receipts", x, y, "issued", fixed, "old result", truth)
    first[k,raw,x].add(i)
    views[k,raw,x,y].add((i,truth))
    totals[k, i==j, y==truth] += 1
assert seen == expected
assert all(v == {0,1} for v in first.values())
for (world, raw, x, y), v in views.items():
    assert {i for i,b in v} == {0,1}
    assert len({b for i,b in v}) == (2 if world=="extended" else 1)
print("stock", stock, "crossed rows", sum(seen.values()), "distinct ordered raw pairs", len({r for k,r,i,j in seen}))
print("world, stable, matches historical consequence", sorted(totals.items()))
print("views admitting both old choices before/after second receipt", len(first), len(views))
print("extended views with conflicting old consequences", sum(k=="extended" for k,r,x,y in views))
print("All fixed later bits match the current bit. All file indices expose the old slot.")

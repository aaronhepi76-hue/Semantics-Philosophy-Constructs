"""G3 r1. Python 3.11+, standard library only, archived contacts only."""
import gzip
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import sys

if len(sys.argv) != 2 or not __debug__:
    raise SystemExit("Run python3 -I check.py STUDY_ROOT with assertions enabled")
root = Path(sys.argv[1])
records = root / "records"
assert sha256((root/"plans/12-fresh.txt").read_bytes()).hexdigest() == (root/"plans/12-fresh.sha256").read_text().split()[0]


def load(key):
    with gzip.open(records / (key+".jsonl.gz"), "rt") as f:
        return [json.loads(s) for s in f]


def good(w, mode):
    n = len(w)//2
    return int(w == "pq"*n+"a" and {"prior": True, "one": n != 6, "repeat": n%7 != 6}[mode])


def code(tab, w):
    k = tab["input"][w[0]]
    for c in w[1:]:
        k = tab["join"][k][tab["input"][c]]
    return k


def effect(w, mode):
    # Shortest completion of a nonempty path, or the nowhere-defined path.
    head = "p" if w[0] == "q" else ""
    tail = {"q": "a", "p": "qa", "a": ""}[w[-1]]
    full = head+w+tail
    if not re.fullmatch("(?:pq)*a", full):
        return None
    c = len(full)//2
    return head, tail, {"prior": None, "one": min(c, 7), "repeat": c%7}[mode]


def certify(event, mode):
    reps, tab = event["reps"], event["table"]
    keys = [effect(s, mode) for s in reps]
    size = 7 if mode == "prior" else 43
    assert len(set(keys)) == len(keys) == size and None in keys
    assert all(keys[i] == effect(c, mode) for c, i in tab["input"].items())
    assert set(tab["input"]) == set("pqa") and [code(tab, s) for s in reps] == list(range(size))
    assert tab["out"] == [good(s, mode) for s in reps]
    for i, j in product(range(size), repeat=2):
        assert keys[tab["join"][i][j]] == effect(reps[i]+reps[j], mode)
    same = code(tab, "pq") == code(tab, "pq"*8)
    assert same == (mode != "one")
    if mode == "one":
        # Every element's seventh and eighth powers coincide.
        assert all(code(tab, w*7) == code(tab, w*8) for w in reps)
    if mode == "repeat":
        assert len({code(tab, "pq"*i) for i in range(1,8)}) == 7
    print(mode, "classes", size, "products", size*size)
    return tab


def audit(mode, log, events):
    bits = dict(log)
    assert len(log) == len(bits) and all(b == good(w, mode) for w, b in log)
    seen = {}
    pieces, fields = list("pqa"), [["", ""]]
    for e in events:
        if e["event"] == "contact":
            w = e["word"]
            assert w not in seen and e["admitted"] and e["actual"] == bits[w] != e["derived"]
            assert e["derived"] == table["out"][code(table, w)]
            seen[w] = None
            for length in range(1, len(w)+1):
                for i in range(len(w)-length+1):
                    s = w[i:i+length]
                    if s not in pieces:
                        pieces.append(s)
            continue
        assert fields == e["fields"]
        words = dict.fromkeys([*pieces, *(x+y for x,y in product(pieces, repeat=2))])
        seen.update(dict.fromkeys(l+x+r for x in words for l,r in fields))
        assert len(seen) == e["contacts"]
        row = {w: tuple(bits[l+w+r] for l,r in fields) for w in words}
        classes = {}
        for x in pieces:
            classes.setdefault(row[x], x)
        reps = list(classes.values())
        assert e["reps"] == reps and len(reps) == e["count"]
        def conflicts():
            for u, t in product(pieces, repeat=2):
                v = classes[row[u]]
                for left, right in ((t,""),("",t)):
                    a, b = left+u+right, left+v+right
                    if row[a] != row[b]:
                        yield u, v, a, b, left, right
        clash = next(conflicts(), None)
        if clash:
            u, v, a, b, left, right = clash
            l, r = next((l,r) for l,r in fields if bits[l+a+r] != bits[l+b+r])
            assert e["event"] == "split" and [u,v] == e["equal"] and [a,b] == e["with_partner"]
            assert [l,r] == e["formerly"] and [l+left,right+r] == e["new_field"]
            assert e["receipts"] == [l+a+r,l+b+r] and e["replies"] == [bits[w] for w in e["receipts"]]
            fields.append(e["new_field"])
            continue
        op = {(x,y): classes[row[x+y]] for x,y in product(reps, repeat=2)}
        fail = next(([x,y,z] for x,y,z in product(reps,repeat=3)
                     if op[op[x,y],z] != op[x,op[y,z]]), None)
        if fail:
            assert e["event"] == "association" and fail == e["parts"]
            a,b,c = fail
            pieces = list(dict.fromkeys([*pieces,a+b,b+c]))
        else:
            assert e["event"] == "stable"
            table = e["table"]
            assert table["join"] == [[reps.index(op[x,y]) for y in reps] for x in reps]
            assert table["out"] == [bits[x] for x in reps]
            assert all(bits[x] == table["out"][code(table,x)] for x in seen)
    assert list(seen) == list(bits)
    assert [e["count"] for e in events if e["event"] == "stable"] == [2,7,43]
    assert [e["word"] for e in events if e["event"] == "contact"] == ["pqa","pq"*6+"a"]
    return bits


def transfer(tables, x, y):
    before, after = load("13-before"), load("13-after")
    start = max(map(len, x.keys() | y.keys())) + 1
    assert start == 43
    opposed, moved = [], []
    for (n,bad), rec, (word,actual) in zip(product(range(start,start+21), (False,True)), before, after, strict=True):
        left, right = "q"*bad + "pq"*(n-2), "pqa"
        assert (n,bad) == (rec["n"],rec["bad"])
        assert word == rec["whole"] == left+"pq"+right and word not in x and word not in y
        assert actual == {m: good(word,m) for m in tables}
        for mode, table in tables.items():
            op, out = table["join"], table["out"]
            l, r = code(table,left), code(table,right)
            middle = [code(table,"pq"*j) for j in (1,2,8,1)]
            assert rec["references"][mode] == [l,middle,r]
            vals = []
            for m in middle:
                i = op[op[l][m]][r]
                assert i == op[l][op[m][r]]
                vals.append(out[i])
            assert rec["forecasts"][mode] == vals
            assert vals[0] == vals[2] == vals[3] == actual[mode]
            assert vals == [good(left+"pq"*j+right,mode) for j in (1,2,8,1)]
            if bad or mode != "repeat":
                assert len(set(vals)) == 1
            elif vals[0] != vals[1]:
                moved.append(n)
        if actual["repeat"] != actual["one"]:
            assert not bad
            opposed.append(n)
    assert opposed == [48,55,62] and moved == [47,48,54,55,61,62]
    print("42 fresh wholes, 3 routes, 4 reference settings. Disagree at", opposed, "adjacent moves", moved)


one, repeat = load("11-readings"), load("13-repeat")
old, new = load("11-later"), load("13-formation")
x, y = audit("one", one, old), audit("repeat", repeat, new)
common = next(i for i, (u,v) in enumerate(zip(one,repeat)) if u != v)
acts = next(i for i, (u,v) in enumerate(zip(x,y)) if u != v)
event = next(i for i, (u,v) in enumerate(zip(old,new)) if u != v)
assert (common, acts, event) == (3114,15863,36)
assert one[common] == ["pq"*13+"a",1] and repeat[common] == ["pq"*13+"a",0]
assert {w for w in x.keys()&y.keys() if x[w] != y[w]} == {"pq"*i+"a" for i in (13,20)}
assert old[event]["contacts"] == new[event]["contacts"] == acts
assert one[common][0] in new[event]["receipts"]
print("First differing bit", common+1, "event", event+1, "request", acts+1, "shared words", len(x.keys()&y.keys()))
prior = certify(old[9],"prior")
assert prior == json.loads((records/"11-prior.json").read_text())["table"]
tables = {"prior":prior, "one":certify(old[-1],"one"), "repeat":certify(new[-1],"repeat")}
facts = dict(first_possible="pq"*13+"a",shared_prefix=common,next_each=[one[common],repeat[common]])
for mode, bits in [("one",x),("repeat",y)]:
    facts[mode] = dict(sizes=[43],extra_schedule=[],needed=43,longest=max(map(len,bits)),distinct=len(bits))
    print(mode, len(bits), "distinct readings, longest", max(map(len,bits)))
assert facts == json.loads((records/"13-summary.json").read_text())
transfer(tables, x, y)
print("G3 r1 passed")

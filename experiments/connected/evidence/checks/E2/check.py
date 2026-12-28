"""E2 r1. Standalone audit of saved records 08 and 09, Python 3.11+."""
import gzip
import json
import sys
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("Run python3 check.py STUDY_DIRECTORY without -O")
folder = Path(sys.argv[1]) / "records"
A = "pqa"


def rows(label):
    with gzip.open(folder / (label + ".jsonl.gz"), "rt") as source:
        return [json.loads(line) for line in source]


def obj(label):
    return json.loads((folder / (label + ".json")).read_text())


def words(low, high):
    return ["".join(seq) for n in range(low, high+1) for seq in product(A, repeat=n)]


# Parse one prefix from the front. Failure, extra input and X are distinct here.
arities = {"I": (1, 1, 0), "II": (2, 0, 0)}
ordinary = {"a": "R", "qR": "Q", "pQ": "R", "q": "Q", "pQR": "R"}


def parse(word, ranks, forced=False):
    stream = iter(word)
    def first():
        c = next(stream)
        sons = []
        for _ in range(ranks[A.index(c)]):
            sons.append(first())
        return "R" if c == "p" and forced else ordinary.get(c + "".join(sons), "X")
    try:
        kind = first()
    except StopIteration:
        return None
    return kind if next(stream, None) is None else None


def pair(word):
    return tuple(parse(word, arities[v]) for v in ("I", "II"))


records = rows("08-contacts")
bits = dict(records)
assert len(bits) == len(records) == 9840 and set(bits) == set(words(1, 8))
positives = {"pq"*k + "a" for k in range(4)}
assert {s for s in bits if bits[s]} == positives
for s, bit in bits.items():
    assert tuple(int(v == "R") for v in pair(s)) == (bit, bit)
assert pair("qa") == pair("qpqa") == ("Q", None)
assert pair("pqa") == ("R", "R")
forms = {r for r in product(range(3), repeat=3)
         if parse(A, r) and all(sum(r[A.index(c)] for c in s) == len(s)-1 for s in positives)}
assert forms == set(arities.values())
outside = obj("08-outside")
assert outside["I"]["surveys"] == outside["II"]["surveys"]
assert outside["I"]["binary_recipient"] == outside["II"]["binary_recipient"]
for name, ranks in arities.items():
    item = outside[name]
    survey = item["surveys"]
    assert len(survey) == 23 and all(bits[w] == bit for stage,w,bit in survey)
    seen = {w for stage,w,bit in survey}
    assert A not in seen and {"pa","qa","ppa","q","paa","ppaaa"} <= seen
    assert item["binary_recipient"]["fixed"] == {"a":0}
    assert {tuple(f[c] for c in A) for f in item["binary_recipient"]["forms"]} == forms
    code = {"R":0, "Q":-1, "X":99, None:None}
    assert item["history"] == {s:code[parse(s, ranks)] for s in ("p","q","a","qa","pqa","qpqa")}
    assert item["q_readout"] == {s:{"R":1, "Q":2}.get(parse(s, ranks),0)
                                  for s in ("q","qa","pqa")}
    assert item["force_p"] == {s:int(parse(s, ranks, True) == "R") for s in ("pa","pqq","pqa")}
assert bits["pa"] == bits["qa"] == bits["q"] == bits["paa"] == 0
assert bits["ppa"] == bits["ppaaa"] == 0 != bits[A]
print("Both prefix parses agree with all 9,840 bits, 4 ones. Two 23-contact surveys agree.")
print("qa and qpqa are Q in I, malformed in II. Readout and force controls match.")
print("Counts permit two forms. Including pqa contradicts visible-bit composition in each.")

# Build a closed set of total transformations of four states. 3 is the sink.
delta = {"p":(1,3,3,3), "q":(3,0,3,3), "a":(2,3,3,3)}
def compose(x, y):
    return tuple(y[z] for z in x)


def effect(s):
    x = tuple(range(4))
    for c in s:
        x = compose(x, delta[c])
    return x


pieces = words(1, 2)
effects = {effect(w) for w in pieces}
assert len(effects) == 7 and all(compose(x,y) in effects for x,y in product(effects, repeat=2))
assert all(bits[s] == (effect(s)[0] == 2) for s in bits)
assert effect("q") == effect("qpq") != effect("qqp") == effect("qq")
assert effect("qa") == effect("qpqa")
probes = list(product(["","p"], ["","a","qa"]))
def row(s, contexts):
    return tuple(bits[a+s+b] for a,b in contexts)


assert {row(s, probes) for s in pieces} == {tuple(int(i==j) for i in range(6)) for j in range(7)}
print("Seven closed transformations. The 2 by 3 probe rectangle separates all 21 pairs.")

contexts = list(product(words(0,2), repeat=2))
grouping = obj("08-grouping")
for mode, keep in {
    "alone": lambda x,y: x+y == "", "left": lambda x,y: y == "",
    "right": lambda x,y: x == "", "one_side": lambda x,y: "" in (x,y),
    "both_short": lambda x,y: max(len(x),len(y)) <= 1, "both": lambda x,y: True,
}.items():
    cuts = [xy for xy in contexts if keep(*xy)]
    signatures = {s:row(s,cuts) for s in words(1,4)}
    report = grouping[mode]
    ref = report["pieces"]
    key = {signatures[w]:ref[w] for w in pieces}
    assert set(ref) == set(pieces) and len(key) == report["count"] == len(set(ref.values()))
    assert all(key[signatures[w]] == ref[w] for w in pieces)
    cells = defaultdict(list)
    for x,y in product(pieces, repeat=2):
        cells[ref[x],ref[y]].append((x,y,key[signatures[x+y]]))
    issues = {("conflict",x,y,v[0][2],z) for v in cells.values() for x,y,z in v if z != v[0][2]}
    assert issues == set(map(tuple,report["issues"])) and len(issues) == len(report["issues"])
    ambiguous = sum(len({z for x,y,z in v}) > 1 for v in cells.values())
    assert (report["ready"] is None) == bool(ambiguous) == (mode != "both")
    print(mode, "classes",len(key),"conflicting cells",ambiguous,"recorded conflicts",len(issues))
    if mode == "one_side":
        assert len({signatures[w] for w in ("q","qq","qpq","qqp")}) == 1
    if mode == "both":
        assert signatures["qa"] == signatures["qpqa"]
        assert bits["pqpqa"] == 1 and bits["pqqpa"] == 0
        assert all(report["ready"]["operation"][i][j] == v[0][2] for (i,j),v in cells.items())

packets = obj("08-prepared")
expected = {("".join(p),f) for p in permutations(A) for f in (0,1)}
assert len(packets) == len(expected) and {(r["name"],r["flip"]) for r in packets} == expected
book = {}
for r in packets:
    name,flip,packet = r["name"],r["flip"],r["packet"]
    if (name,flip) == (A,0):
        assert packet == grouping["both"]["ready"]
    table,out = packet["operation"],packet["outlet"]
    assert len(table) == len(out) == 7 and all(len(line)==7 for line in table)
    ids = {delta[c]:packet["inputs"][d] for c,d in zip(A,name)}
    for x,y in product(A, repeat=2):
        ids[effect(x+y)] = table[ids[delta[x]]][ids[delta[y]]]
    assert set(ids) == effects and set(ids.values()) == set(range(7))
    for x,i in ids.items():
        assert out[i] == ((x[0] == 2)^flip)
        for y,j in ids.items():
            assert table[i][j] == ids[compose(x,y)]
            for k in range(7):
                assert table[table[i][j]][k] == table[i][table[j][k]]
    book[name,flip] = (table,out,ids)
print("All 12 packets match the transformations. Checked 588 products and 4,116 triples.")

before,after = rows("09-before"), rows("09-after")
all_trials = {(n,f,s) for n,f in expected for s in words(3,3)}
assert len(before) == len(after) == len(all_trials) == 324
assert {(r["name"],r["flip"],r["middle"]) for r in before} == all_trials
observed = Counter()
for i,(trial,reply) in enumerate(zip(before,after)):
    n,f,m = trial["name"],trial["flip"],trial["middle"]
    whole = "pqpqp" + m + "pqpqa"
    assert trial["word"] == whole.translate(str.maketrans(A,n)) and len(whole) == 13
    t,out,ids = book[n,f]
    L,M,R = [ids[effect(w)] for w in ("pqpqp",m,"pqpqa")]
    assert trial["inputs"] == [L,M,R]
    q,dead = ids[effect("q")],ids[effect("qqp")]
    swap = {"qpq":dead,"qqp":q}.get(m,M)
    global_swap = {q:dead,dead:q}.get(M,M)
    edit = [line.copy() for line in t]
    edit[L][q] = t[L][dead]
    def route(middle,table):
        return out[table[table[L][middle]][R]]
    normal = route(M,t)
    model = {"normal":normal, "switch":route(swap,t), "equal":route(q if m=="qpq" else M,t),
             "changed_entry":route(M,edit), "restored":route(M,t)}
    assert all(trial[k]==v for k,v in model.items())
    assert (model["switch"] != normal) == (m in {"qpq","qqp"})
    assert (model["changed_entry"] != normal) == (m=="qpq")
    assert model["equal"] == model["restored"] == normal
    rival = int(whole != "pq"*6+"a" and parse(whole,arities["I"]) == "R") ^ f
    assert all(int(v=="R")^f == normal for v in pair(whole))
    assert reply == {"index":i,"replies":[normal,normal,rival]}
    assert (rival != normal) == (m=="qpq")
    for k,v in model.items():
        observed[k] += int(v != normal)
    observed["rival"] += int(rival != normal)
    observed["swap_all"] += int(route(global_swap,t) != normal)
    observed["edited_brackets"] += int(out[edit[L][edit[M][R]]] != route(M,edit))

assert observed == Counter(switch=24,changed_entry=12,rival=12,swap_all=300,edited_brackets=12)
print("324 routes agree with I and II. Changed rows across 12 settings",
      {k:observed[k] for k in ("switch","equal","changed_entry","restored","rival")})
print("Independent counterfactuals. Swapping all middle IDs alters 300 rows.")
print("Changing brackets in the edited copy alters 12 rows. All checks passed.")

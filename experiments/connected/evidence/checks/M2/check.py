"""M2 r1. python3 check.py STUDY_ROOT. Read records only, no study imports."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    sys.exit("Run with assertions enabled")
records = Path(sys.argv[1]) / "records"

def data(name):
    return json.loads((records / name).read_text())

def lines(name):
    with gzip.open(records / name, "rt") as stream:
        return [json.loads(line) for line in stream]

def arrays(xs):
    return [list(x) for x in xs]

# Decode the four raw words using only the established short erasures.
supply = data("24-supply.json")
assert sorted(supply["stock"]) == ["aA", "bB"]
def reduced(w):
    while "aA" in w or "bB" in w:
        w = w.replace("aA", "").replace("bB", "")
    return w

pieces = list(map(reduced, supply["raw"]))
assert pieces == ["aaB", "abA", "baB", "bbA"]
codes = [divmod(i, 2) for i in range(4)]
frames = supply["first"] + supply["later"]
assert frames == [["a"*9+"b"+format(i, "05b").translate(str.maketrans("01","ab"))+"b","B"*10]
                  for i in range(18)]
words = [[a+x+b for a,b in frames] for x in pieces]
assert len({w for row in words for w in row if w == reduced(w)}) == 72
prior = data("26-prior.json")
assert set(prior) == {"parts", "register", "records", "contacts"}
assert prior["register"] == arrays(codes) and prior["parts"] == pieces
# Association is by the forward known spellings and assignment, not codes alone.
conditions, prepared, returned = [lines("24-"+k+".jsonl.gz") for k in ("conditions","formed","after")]
assert len(conditions) == len(prepared) == len(returned) == 768
cells = defaultdict(list)
for (cal, i, j), row, aft in zip(conditions, prepared, returned):
    if cal != arrays(codes) or row["known"] != supply["raw"]:
        continue
    assert row["calibration"] == cal and row["members"]["none"] == pieces
    report = i//2, j%2
    assert row["report"] == list(report)
    cells[report].append((i,j))
    if i == j:
        assert row["acts"]["fixed"] == [[w] for w in words[i][2:]]
        assert aft["outlets"]["fixed"] == [(a >> (3-i)) & 1 for a in range(16)]
assert len(cells) == 4 and sorted(sum(cells.values(), [])) == list(product(range(4), repeat=2))

# Rebuild allowed edges and project each with the report fixed.
plans = []
for report in codes:
    cell = sorted(cells[report])
    assert len(cell) == 4
    for mask in range(16):
        links = [pair for bit,pair in enumerate(cell) if mask >> bit & 1]
        allowed = sorted(set(product(range(4),repeat=2)) - set(cell) | set(links))
        assert prior["records"][len(plans)] == dict(
            heard=list(report),mask=mask,rule=arrays(allowed),kept=arrays(links))
        rectangle = sorted({(i,j) for i,_ in links for _,j in links})
        plans.append(dict(full=links, separate=rectangle, first=links[:1]))
assert len(prior["records"]) == len(plans) == 64

# Generate physical histories forward. Accumulate observations, with and
# without each side mark, then use those buckets for the inverse check.
bucket = defaultdict(set)
histories = []
for i,j,u,v in product(range(4),range(4),range(2),range(2)):
    rep = i//2, j%2
    s, t = u ^ (i%2), v ^ (j//2)
    same = int(i%2 == j//2)
    for diff in (u^v, None):
        for a,b in ((s,t),(s,None),(None,t)):
            bucket[rep,a,b,diff].add((i,j))
    histories.append((i,j,u,v,rep,(s,t),same))
for index,(rep,side) in enumerate(product(codes,repeat=2)):
    s,t = side
    pairs = {k:sorted(bucket[rep,s,t,d]) for k,d in
             (("common",0),("crossed",1),("free",None))}
    assert set(pairs["free"]) == set(cells[rep])
    assert len(pairs["common"]) == len(pairs["crossed"]) == 2
    assert not (set(pairs["common"]) & set(pairs["crossed"]))
    assert bucket[rep,None,t,0] == bucket[rep,s,None,0] == set(cells[rep])
    assert prior["contacts"][index] == dict(report=list(rep),side=list(side),
        separate=[arrays(sorted(cells[rep]))]*2, **{k:arrays(x) for k,x in pairs.items()})
    plans.append(pairs)
assert len(prior["contacts"]) == 16
staged = lines("26-acts.jsonl.gz")
assert len(staged) == len(plans) == 80
for plan,row in zip(plans,staged):
    assert row == {k:[arrays(zip(words[i][2:],words[j][2:])) for i,j in pairs]
                   for k,pairs in plan.items()}
print("M2 r1. Standard 24 reports, all 64 rule trials, 16 side trials and every staged spelling agree.")

# Independent bit-set calculation of 256 demands. Index i has weight 8 >> i.
def profiles(edges):
    if not edges:
        return ["!"*256]*2
    out = [[],[]]
    for a,b in product(range(16),repeat=2):
        outcomes = [(bool(a & (8>>i)), bool(b & (8>>j))) for i,j in edges]
        for dest,values in zip(out, ({x and y for x,y in outcomes},
                                     {x == y for x,y in outcomes})):
            dest.append("?" if len(values) > 1 else str(int(values.pop())))
    return ["".join(seq) for seq in out]

used = lines("26-uses.jsonl.gz")
assert len(used) == len(plans)
for row,plan in zip(used,plans):
    assert row == {name:profiles(edges) for name,edges in plan.items()}
summary = []
for h,rep in enumerate(codes):
    block = used[16*h+1:16*h+16]
    for m,row in enumerate(block,1):
        seen = sum(1 << n for n,(i,j) in enumerate(sorted(cells[rep]))
                   if row["full"][0][16*(8>>i)+(8>>j)] != "0")
        assert seen == m
    for op,counts in enumerate(([15,9,4,6,11],[11,9,4,2,11])):
        actual = [len({r[k][op] for r in block}) for k in ("full","separate","first")]
        actual += [sum(r["full"][op] != r[k][op] for r in block) for k in ("separate","first")]
        assert actual == counts
        if op == 0:
            summary.append([list(rep)]+actual)
        else:
            assert [m for m,row in enumerate(block,1)
                    if row["full"][1] == block[-1]["full"][1]] == [7,11,13,14,15]
assert data("26-totals.json") == summary
print("Each report. 15 nonempty masks plus explicit contradiction. All 122880 output symbols agree.")
print("Distinct full/margins/first and changed vs margins/first. AND 15/9/4 and 6/11. Equality 11/9/4 and 2/11.")
print("Equality alone merges masks 7, 11, 13, 14 and 15 on every report.")

origins = data("26-origin.json")
assert len(origins) == len(histories) == 64
counts = Counter()
for recorded,(i,j,u,v,rep,side,truth) in zip(origins,histories):
    trial = used[64 + 4*codes.index(rep) + codes.index(side)]
    answers = [int(x) if x in ("0","1") else x for x in
               (trial[k][1][16*5+3] for k in ("common","crossed","free"))]
    assert recorded == [i,j,u,v,list(rep),list(side),truth,answers]
    assert answers == [int(side[0]==side[1]),int(side[0]!=side[1]),"?"]
    assert answers[u^v] == truth and answers[1-(u^v)] == 1-truth
    counts[u^v] += 1
assert counts == {0:32,1:32}
print("64 physical histories joined to staged uses at equality(5,3). 32 stable, 32 switched.")
print("Valid link correct 64. Wrong link false 64. Unlinked open 64.")

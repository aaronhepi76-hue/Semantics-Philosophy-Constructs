"""Check the sealed property controls and group the observable histories."""
import csv
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from item_cross import batches


def read(name):
    with (ROOT/"pairs"/(name+".csv")).open(encoding="ascii", newline="") as f:
        yield from csv.DictReader(f)


def check():
    if not __debug__:
        raise SystemExit("Keep assertions on.")
    expected = {(int(r["first"]),int(r["second"]),int(r["gap"]),r["source"],int(r["d"])):r
                for r in read("later")}
    assert len(expected) == 5832
    totals, changes = Counter(), Counter()
    grid = set(product(("00","01","10","11"), ("00","01","10","11"),
                       (1,2,3), "EL", (4,5,6)))
    sets = set()
    for entry, (header, rows) in zip(read("items"),batches(),strict=True):
        i,j,digest = header
        assert entry == {"first":str(i),"second":str(j),"sha256":digest}
        assert (i,j) not in sets
        sets.add((i,j))
        assert len(rows)==288 and {row[:5] for row in rows} == grid
        group = defaultdict(Counter)
        for x,y,g,s,d,direct,arrived,sent,links,words in rows:
            exposed = x if s=="E" else y
            t = d if s=="E" else d+g
            assert direct == x[0]+"."*(g-1)+y[0]+"."*(t+4-g)
            assert arrived == "."*t+exposed[1]+"...1"
            assert sent == "."*t+"1...."
            original = expected[i,j,g,s,d]
            assert links == original["links"]
            if (x,y)==("01","10"):
                assert (direct,arrived,sent,words)==tuple(
                    original[z] for z in ("immediate","received","sent","words"))
            group[direct,arrived,sent][s]+=1
            value = arrived[t]
            expected_words = " ".join("eq("+item[0]+","+value+")"
                                      for m,item in zip("EL",(x,y)) if m in links) or "-"
            assert expected_words == words
            outcome = {"EL":"open","-":"empty"}.get(links,"right" if links==s else "wrong")
            totals[outcome]+=1
            if outcome=="wrong":
                changes["wrong_with_right_word"] += words=="eq("+exposed[0]+","+exposed[1]+")"
            changes["shortcut_wrong"] += ("E" if value=="1" else "L")!=s
        assert len(group)==120 and sum(len(c)==2 for c in group.values())==24
        assert all(set(c.values())=={2} for c in group.values())
        changes["minimum_wrong_if_always_one"] += sum(c.total()-max(c.values()) for c in group.values())
    assert sets==set(product(range(18),repeat=2))
    assert totals==dict(right=17856,wrong=6720,open=576,empty=68160)
    assert changes==dict(wrong_with_right_word=3360,shortcut_wrong=46656,minimum_wrong_if_always_one=15552)
    return dict(beginnings=len(sets),tests=sum(totals.values()),outcomes=totals,checks=changes,
                per_beginning=dict(full_histories=120,admit_either=24))


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))

"""Two separate physical histories at size eight. Full sweep with one colouring."""
from collections import Counter
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from network import Ring, link, colour
from census import films
from comparison import possible


def extra():
    t = Ring(8)
    counts = Counter()
    for (A,X),truth in films(t.n).items():
        red = A & (X ^ 0b01101001)
        short = dict(t.run(A,X,red,1))
        long = dict(t.run(A,X,red,2))
        assert all(short[k]==long[k] for k in
                   ("early","time","late","initial","force1","block1"))
        first = t.enabled(short["force1"]) - {"h"}
        second = t.enabled(long["force2"]) - {"h"}
        edges = possible(8,truth)
        assert first <= second == {link("F",e) for e in edges if truth[e[1]].bit_count()==1}
        counts[len(second-first)] += 1
        for place in ("read","pass","receive"):
            assert short[place].pulses == long[place].pulses
        assert short["block1"].pulses == long["block2"].pulses
        assert t.enabled(long["pass"]) == {link("D",e)+colour(e[0],red) for e in edges}
        assert t.enabled(long["receive"]) == {f"Y{j}"+colour(i,red) for i,j in edges}
    assert sum(counts.values())==2116 and sum(counts.values())-counts[0]==672
    return {"films_by_number_of_added_F":counts, "identical_deliveries":sum(counts.values())}


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps(extra(),sort_keys=True,indent=2))

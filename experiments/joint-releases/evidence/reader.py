"""Build an independent truth table for the two-row offline comparison.

Choose any subset of the six earlier sites and one common target (top or
bottom of column one). The activated wires use distinct directions. The
physical solver and short recipient must agree for each fixed set of wires.
"""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from physical import solve
from class_controls import prepare, expected

SOURCES = [(x,y) for y in range(2) for x in range(3)]
BAND = frozenset(SOURCES)


def generate(k, target):
    films = [(6,2,k,BAND,BAND|{(4,j)},()) for j in (0,1)]
    ready = [prepare(f) for f in films]
    assert ready[0][1].routes == ready[1][1].routes
    legal = [solve(*f[:5]) for f in films]
    assert legal[0][0] == legal[1][0]
    letters = []
    for selected in range(64):
        active = tuple((x+6*y, 4+(1-x)+3*(target-y), i)
                       for i,(x,y) in enumerate(SOURCES) if selected >> i & 1)
        assert len(set(v for _,v,_ in active)) == len(active)
        truth = []
        for (dev, record), (_, perms) in zip(ready,legal):
            result = dev.release(record, active)
            assert result == expected(perms, active)
            truth.append(result is not None)
        letters.append(int(truth[0])+2*int(truth[1]))
    return dict(k=k,target=target,single_routes=len(legal[0][0]),
                cases="".join(map(str,letters)),disagreements=letters.count(1)+letters.count(2))


if __name__ == "__main__":
    print(json.dumps([generate(k,t) for k in range(2,7) for t in (0,1)],sort_keys=True))

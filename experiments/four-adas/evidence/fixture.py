"""Prepare deterministic GPU preflight vectors on the independent CPU."""
from local import LocalCases
from series import GROUPS
from reference import reference
import json
import sys


def vectors(check=True):
    cpu = LocalCases()
    tests = [(512+11*i, g, 230237) for i, g in enumerate(GROUPS)]
    tests.extend([((1 << 32)-1,[4,2,1],0), (1 << 32,[8,4,0],0xffffffff),
                  ((1 << 64)-1,[4,16,1],17)])
    result = []
    for k, group, seed in tests:
        x = cpu(k,1,*group,seed)[0]
        if check:
            assert reference(k,*group,seed) == x.tolist()
        for pair in (0, 1, 3):
            y = cpu(k,1,*group,seed,offers=pair)[0]
            for row, old in zip(y,x):
                for j, (v,w) in enumerate(zip(row,old)):
                    mask = 63 if j == 0 else 15
                    assert int(v) == ((int(w) & ~mask) if pair == 0 else
                                      (int(w) ^ mask) if pair == 1 else (int(w) | mask))
        result.append([k,group,seed,x.tolist()])
    return result


if __name__ == "__main__":
    print(json.dumps(vectors("--quick" not in sys.argv),separators=(',',':')))

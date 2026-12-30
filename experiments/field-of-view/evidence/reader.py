"""Reference for the interactive field of view. Get paths from the
physical backtracking examiner without importing the circuit.
"""
from itertools import product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from direct import examine


def case(mode, k, old, new):
    w = 4 if mode == "crop" else 8
    unknown = {(1,4)} if mode == "missing" else set()
    X = {(1, x) for x in (1, 2, 4, 6) if x < w}
    Y = {(1, y) for y in (1, 2, 5) if y < w}
    if old:
        X.add((1,3))
    if new:
        Y.add((1,0))
    if mode == "bright":
        Y.add((1,4))
    all_paths, forced = examine(3, w, X, Y, k, unknown_new=unknown)
    edges = sorted([a[1], b[1], (a, b) in forced]
                   for a, b in all_paths if a == (1,1) or b == (1,2))
    return dict(mode=mode, k=k, old=old, new=new, edges=edges)


if __name__ == "__main__":
    settings = product(("dark","bright","missing","crop"), (2,3),
                       (False,True), (False,True))
    print(json.dumps([case(*s) for s in settings], sort_keys=True))

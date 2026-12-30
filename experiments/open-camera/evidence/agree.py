"""Reconcile the receiver with direct histories at an open boundary.

Every stored ordinary and edge row has two pair projections and the same
independent mark. A conflict must agree too. Further lengths and symmetry
checks are internal to the two trials. Depth and row checks in extent.py.
"""
import json
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from crossing import A, ALL, P, R, S, U, Z, camera, receiver


def verify(result, expected, which):
    letter = {R: "R", S: "S", U: "U"}
    assert bool(result.surviving) == bool(expected["counts"])
    assert sorted(letter[v]+letter[w] for v, w in result.pairs) == expected[which]
    assert sorted(result.send(51, 1)) == sorted(tuple(p) for p in expected["q4"])


def main():
    ref = json.loads((HERE / "crossing_reference.json").read_text())
    counter = 0
    for start, data in ref["ordinary"].items():
        inputs = camera(start[0])
        if start == "B-Yp":
            inputs[0][2, P] = False
        for pos, which in ((A, "aq"), (P, "pq")):
            rec = receiver(inputs, other=pos)
            for key, values in data.items():
                args = {} if key == "before" else {"light" if key == "bright" else "dark": {Z}}
                verify(rec.contact(**args), values, which)
                counter += 1
    ordinary = counter
    for key, values in ref["crossing"].items():
        control = {"enter": 1, "leave": 2, "enter+leave": 3}.get(key, 0)
        inputs = camera("B", edge=not control, control=control, measured=key.startswith("zero_"))
        laws = ((S, R, U),) if key.startswith("relaxed") else ALL
        light, dark = set(), set()
        if key.endswith("bright"):
            light.add(Z)
        elif not key.endswith("before"):
            dark.add(Z)
        if key.endswith("b1"):
            light.add((-5, -2))
        if key.endswith("b0"):
            dark.add((-5, -2))
        for pos, which in ((A, "aq"), (P, "pq")):
            rec = receiver(inputs, other=pos, laws=laws)
            verify(rec.contact(light, dark), values, which)
            counter += 1
    print(json.dumps(dict(ordinary_pair_and_route_checks=ordinary,
                          crossing_pair_and_route_checks=counter-ordinary), sort_keys=True))


if __name__ == "__main__":
    main()

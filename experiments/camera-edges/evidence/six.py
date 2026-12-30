"""Which contacts can first remove one route on the two by three camera?

Predictions before the tests at 5f1c327 and ed5689c. Only the fixed marked
site, possible movements, open camera and permitted sets are supplied to the
receiver, besides measured images. Check all ternary patterns at time zero.
Count even named outside destinations. Compare the full history reference
and check whether the same movement difference survives when both ordinary
new pictures are exactly the same. The examiner searches for differences.
"""
import json
from itertools import combinations
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from camera import S, R, J, V, advance, frame, prepare, rectangle

Q = (1, 0)
K = (-1, 1)
FIELD = rectangle(0, 1, 0, 2)
A = {(0, 0), (1, 0), (1, 1), (1, 2)}
B = A | {(0, 2)}
LATER = {(0, 0), (1, 1), (0, 2), (1, 2)}
GRANTS = [((S, R), (S, J), (K, R), (K, J)),
          tuple(combinations((S, R, J, K), 2)), tuple(combinations(V, 2))]


def index(v):
    return 3*(v[1]+1)+v[0]+1


def patterns():
    for i in range(729):
        sensor = {p: (i // 3**(2*p[1]+p[0])) % 3 for p in FIELD}
        yield i, {p for p in sensor if sensor[p] == 2}, {p for p in sensor if sensor[p] == 1}


def trial(grant, ref):
    stored = [prepare(frame(-1, FIELD, past), FIELD, 0, (-1, Q), grant) for past in (A, B)]
    assert all(len(m.cases) == len(grant) for m in stored)
    comparisons, cases, examples = [], [], []
    nearest = [0]*7
    for c in stored:
        cases.append(sum(len(g.allowed) for g in c.cases
                         if (S, Q) in g.mark_paths))
    for i, light, dark in patterns():
        answers = []
        for label, machine in zip("AB", stored):
            decision = machine.contact(light, dark)
            assert decision.surviving
            out = decision.send(157)
            assert all(value == 157 for value in out.values())
            assert set(out) == {advance(Q, v, 1) for v, _ in decision.routes}
            mask = sum(1 << index(v) for v, _ in decision.routes)
            assert mask == ref[f"{len(grant)}-{label}"][i]
            answers.append(mask)
        different = answers[0] != answers[1]
        assert different == (LATER <= dark and Q not in dark)
        if different:
            assert answers[0] == answers[1] | (1 << index(S))
            comparisons.append(i)
            nearest[len(dark)] += 1
        if not light and (dark == LATER or (dark < LATER and len(dark) == 3)):
            examples.append(dict(dark=sorted(dark), masks=answers,
                                 visible=[sorted(d.send(157).keys() & FIELD) for d in
                                          (c.contact(light, dark) for c in stored)]))
    assert len(comparisons) == 6
    return dict(allowed_pairs=len(grant), bound_for_rest=cases,
                differing_indices=comparisons, different_by_number_dark=nearest,
                tested=729, examples=examples)


if __name__ == "__main__":
    ref = json.loads((HERE / "six_reference.json").read_text())["maps"]
    print(json.dumps([trial(g, ref) for g in GRANTS], sort_keys=True, indent=2))

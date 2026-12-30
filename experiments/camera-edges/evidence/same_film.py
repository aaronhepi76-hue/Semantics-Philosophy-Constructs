"""Identical measured pictures, changed motion or persistence law.

Follow-up at ce0edac after six.py. Remove the two-motion limit only for
the first rival witness. The extra entry is legal in both open models.
Check separately what follows on withholding exterior suppliers, and a
control with one visible light permitted to vanish.
"""
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from six import A, B, FIELD, GRANTS, K, LATER, Q, R, S, V, patterns
from camera import advance, frame, prepare, rectangle


def picture(paths):
    past = {p for p, v in paths if p in FIELD}
    new = {advance(p, v, 1) for p, v in paths if v is not None}
    return past, new & FIELD


def check():
    fixed = [(Q, S), ((0, 0), R), ((1, 1), R), ((1, 2), R), ((-1, 1), R)]
    variants = {"A": fixed, "three": fixed+[((0, 2), K)], "lost": fixed+[((0, 2), None)]}
    for label, paths in variants.items():
        assert picture(paths) == (A if label == "A" else B, FIELD - LATER)
        assert len({v for p, v in paths if v is not None}) == (3 if label == "three" else 2)
    rows = {}
    for label, past in zip("AB", (A, B)):
        raw = frame(-1, FIELD, past)
        evidence = {}
        for rule in ("open", "one more velocity", "no entry", "no exit", "contained"):
            observed = raw.copy()
            area = None
            granted = GRANTS[-1]
            if rule == "one more velocity":
                granted = tuple(combinations(V, 3))
            if rule == "no entry":
                # One extra ring covers every immediate predecessor.
                observed = frame(-1, rectangle(-1, 2, -1, 3), past)
            if rule == "no exit":
                area = (FIELD, 0, 0)
            if rule == "contained":
                area = (FIELD, -1, 0)
            rec = prepare(observed, FIELD, 0, (-1, Q), granted, contained=area)
            result = rec.contact(FIELD-LATER, LATER)
            evidence[rule] = {"compatible": bool(result.surviving),
                              "can_stay": Q in result.send(13),
                              "in_frame": sorted(FIELD & result.send(13).keys())}
        assert evidence["open"]["can_stay"] == (label == "A")
        assert evidence["one more velocity"]["can_stay"]
        rows[label] = evidence
    machines = [prepare(frame(-1, FIELD, X), FIELD, 0, (-1, Q), tuple(combinations(V, 3)))
                for X in (A, B)]
    different = []
    for index, light, dark in patterns():
        a, b = [m.contact(light, dark).send(3) for m in machines]
        if a != b:
            different.append(index)
    return dict(paths=variants, measured=sorted(FIELD-LATER),
                controls=rows, changes_at_three=different)


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))

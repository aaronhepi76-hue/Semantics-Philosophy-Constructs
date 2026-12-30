"""Retest the three fresh predictions with independent loops and ring boundary handling."""
import json
import hashlib

import numpy as np

from counts import check_records
from local import LocalCases


def inspect(cpu):
    small, control, usual, rotated = [cpu(256, 256, n, 2, f)
                                      for n,f in ((4,0), (8,2), (8,0), (8,3))]
    for z in (small, control, usual, rotated):
        check_records(z)
        assert np.array_equal(z[:, :2], control[:, :2])
    assert np.array_equal(small, control)
    def split(z):
        w = z[:, 3, 4]
        return ((w ^ (w >> 3)) & 1).astype(bool)
    merged = (control[:, 3, 3] & 192) == 192
    assert not (merged & split(control)).any()
    out = dict(control_merged=int(merged.sum()))
    for name, arr in (("usual", usual), ("rotated", rotated)):
        which = split(control) * 1 + 2 * split(arr)
        cases = (np.flatnonzero(merged & split(arr)) + 256).tolist()
        out[name] = dict(matched=np.bincount(which, minlength=4).tolist(), following_merger=cases)
    lines = np.column_stack([np.arange(256,512)] +
                            [x[:,3,3:] for x in [small, control, usual, rotated]]).tolist()
    out["words_sha256"] = digest(lines)
    return out, lines


def digest(lines):
    return hashlib.sha256(json.dumps(lines, separators=(',', ':')).encode()).hexdigest()


if __name__=="__main__":
    import sys
    description, words = inspect(LocalCases())
    if "--verify" in sys.argv:
        assert words == json.load(open("fresh.json"))["words"]
    print(json.dumps(description,indent=2))

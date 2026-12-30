"""Rebuild the small CPU panels. Only NumPy and a C++17 compiler are required."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
from counts import (AGES, HIGHLIGHTS, OBS_FIELDS, PARENT_FIELDS, TREATMENTS, WIDTH,
                    highlights, summary_of, unpack, validate_counts)
from local import LocalCases
import numpy as np


def panel(first, parallel=False):
    cpu = LocalCases(parallel)
    data = {}
    total = np.zeros(WIDTH, dtype=np.int64)
    controls, records = {}, []
    samples = {}
    for n, d, family in itertools.product((4, 8, 16, 32, 64), (2, 4, 8, 16), (0, 1)):
        group = [n, d, family]
        z = cpu(first, 256, n, d, family)
        a, found = summary_of(z, group, first, len(records)*256)
        validate_counts(a, len(z))
        for key, item in found.items():
            samples.setdefault(key, item)
        total += a
        if family == 0 and n == 1 << d:
            controls[d] = z
        match = None
        if family == 0 and n > 1 << d:
            u = controls[d]
            assert np.array_equal(u[:, :2], z[:, :2])
            match = []
            for mode in (2, 3):
                def separate(t):
                    return (t ^ (t >> 3)) & 1
                cat = separate(u[:, mode, 1:]) + 2*separate(z[:, mode, 1:])
                age16 = (u[:, mode, 3] & 192) == 192
                match.append(dict(mode=mode,
                                  splits=[np.bincount(x, minlength=4).tolist() for x in cat.T],
                                  reference_coalesced=int(age16.sum()),
                                  larger_only_reference_coalesced=int((age16 & (cat[:, -1]==2)).sum())))
        h, parents, patterns, combos, obs = unpack(a)
        records.append(dict(group=group, sha256=hashlib.sha256(z.astype('<u4').tobytes()).hexdigest(),
                            highlights=highlights(a), founding=h.tolist(), meta=parents.tolist(),
                            patterns=patterns.tolist(), conditions=combos.tolist(),
                            observations=obs.tolist(), copies=match))
    validate_counts(total, 256*40)
    data.update(first=first, end_exclusive=first+256, treatment_order=TREATMENTS, generations=AGES,
                group_order=["members", "ordinary_bits", "family"],
                fields=dict(meta=PARENT_FIELDS, observations=OBS_FIELDS, highlights=HIGHLIGHTS),
                highlights=dict(zip(HIGHLIGHTS, highlights(total))), samples=samples, groups=records)
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("set", choices=("discovery", "reserved"))
    parser.add_argument("--parallel", action="store_true")
    args = parser.parse_args()
    print(json.dumps(panel(0 if args.set=="discovery" else 256, args.parallel), separators=(',', ':')))

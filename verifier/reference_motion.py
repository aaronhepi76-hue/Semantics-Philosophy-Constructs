"""Reconstruct the motion archive from pairs of single-emitter walks.

The examiner can follow each emitter. Only the four pairs of displays
identify a group. No receiver state or saved local alternatives enter here.
"""

from collections import defaultdict
import gzip
from itertools import combinations, pairwise, product
import json
from pathlib import Path


ARCHIVE = (Path(__file__).resolve().parents[1] / "experiments" / "what-changed"
           / "evidence" / "records" / "motion.jsonl.gz")

# The emitter starting at the smaller site gets the first series. The two
# levels coincide after the first display, even when the emitters cross.
LEVELS = ((1, 2, 2, 2), (3, 2, 2, 2))


def _display(positions, levels):
    bins = [[0] * 3 for _ in range(2)]
    for site, level in zip(positions, levels, strict=True):
        bins[0][site // 2] += level
        bins[1][((site + 1) % 6) // 2] += level
    return tuple(map(tuple, bins))


def _item(walk, levels):
    earlier = levels[:-1]
    mean = sum(earlier) / len(earlier)
    sign = "above" if levels[-1] > mean else "below" if levels[-1] < mean else "equal"
    visit = "again" if walk[-1] in walk[:-1] else "new"
    return walk[-1], len(earlier), sign, visit


def _groups():
    # Enumerate site strings for one emitter, then pair whole strings.
    # Lexicographic order fixes the starting order once ties are excluded.
    walks = [w for w in product(range(6), repeat=4)
             if all(abs(a - b) in (0, 1, 5) for a, b in pairwise(w))]
    groups = defaultdict(dict)
    for left, right in combinations(walks, 2):
        route = tuple(zip(left, right))
        if any(a == b for a, b in route):
            continue
        views = tuple(_display(pair, levels)
                      for pair, levels in zip(route, zip(*LEVELS), strict=True))
        groups[views][route] = tuple(sorted((_item(left, LEVELS[0]), _item(right, LEVELS[1]))))
    return groups


def _additional(reports):
    """Mix two complete lists and retain one source pair per absent report."""
    extra = {}
    for strengths, visits in product(reports, repeat=2):
        pairs = tuple(zip(strengths, visits, strict=True))
        if any(a[:2] != b[:2] for a, b in pairs):
            raise ValueError("Final positions or counts vary within a group")
        mixed = tuple((*a[:3], b[3]) for a, b in pairs)
        if mixed not in reports:
            extra.setdefault(mixed, (strengths, visits))
    return extra


def _unique(pairs):
    row = dict(pairs)
    if len(row) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return row


def _freeze(value):
    if isinstance(value, list):
        return tuple(map(_freeze, value))
    if type(value) in (int, str):
        return value
    raise ValueError("Expected arrays of integer or string values")


def check(path):
    """Check every archived group in view order and count within-group reports."""
    groups = _groups()
    totals = dict(groups=len(groups), routes=0, original=0, extra=0, affected=0)
    with gzip.open(path, "rt", encoding="utf-8") as archive:
        for number, views in enumerate(sorted(groups), 1):
            line = next(archive, None)
            if line is None:
                raise ValueError(f"Missing motion group at line {number}")
            row = json.loads(line, object_pairs_hook=_unique)
            if not isinstance(row, dict) or _freeze(row.get("views")) != views:
                raise ValueError(f"Unexpected displays at line {number}")
            routes = groups[views]
            reports = sorted(set(routes.values()))
            for field, expected in (("possible", routes), ("observations", reports)):
                saved = _freeze(row.get(field))
                if (not isinstance(saved, tuple) or len(saved) != len(expected)
                        or set(saved) != set(expected)):
                    raise ValueError(f"Physical journeys disagree with {field} at line {number}")

            extra = _additional(reports)
            totals["routes"] += len(routes)
            totals["original"] += len(reports)
            totals["extra"] += len(extra)
            totals["affected"] += bool(extra)
            if number == 6441:
                totals["line_6441"] = dict(
                    views=views, observations=reports,
                    absent=[dict(report=r, strengths=s, visits=v)
                            for r, (s, v) in extra.items()])
        if next(archive, None) is not None:
            raise ValueError("Unexpected trailing motion group")
    return totals


if __name__ == "__main__":
    print(json.dumps(check(ARCHIVE)))

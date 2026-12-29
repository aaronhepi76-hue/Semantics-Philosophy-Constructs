"""Rebuild the two-list comparison directly from walks, without archive input.

Run with python3 -ISB verifier/walk_relations.py. Witness numbers index the
sorted four-display sequences from 1. They never enter a reader's view.
"""
from collections import Counter, namedtuple
from itertools import combinations, product
import json
from pathlib import Path
import sys

if __package__:
    from .reference_motion import _groups
else:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from reference_motion import _groups


Row = namedtuple("Row", "frames lists relation harmless")


def _row(frames, reports):
    # Each pair of complete lists still identifies one whole report. Keep
    # the intrinsic site order inside a list, but no order among lists.
    relation = frozenset(
        (tuple((site, count, sign) for site, count, sign, visit in report),
         tuple((site, count, visit) for site, count, sign, visit in report))
        for report in reports
    )
    comparisons = frozenset(left for left, right in relation)
    visits = frozenset(right for left, right in relation)
    harmless = all(pair in relation for pair in product(comparisons, visits))
    return Row(frames, (comparisons, visits), relation, harmless)


def _measure(rows, supplement, target=lambda row: row.relation):
    """Keep just the first input for each distinct exact answer per view."""
    answers = {}
    for number, row in enumerate(rows, 1):
        view = row.lists, supplement(row)
        answers.setdefault(view, {}).setdefault(target(row), number)

    sizes = Counter(map(len, answers.values()))
    largest = max(answers.values(), key=len)
    summary = dict(groups=len(answers), conflicting=len(answers) - sizes[1],
                   width=len(largest),
                   histogram={str(n): sizes[n] for n in sorted(sizes)})
    return summary, list(largest.values())


def check():
    groups = _groups()
    rows = [_row(frames, groups[frames].values()) for frames in sorted(groups)]
    witnesses = {"frames": {}}
    result = {"frames": {}, "witnesses": witnesses}
    for size in range(5):
        for indices in combinations(range(4), size):
            key = "".join(str(i + 1) for i in indices)
            stats, lines = _measure(rows, lambda row: tuple(row.frames[i] for i in indices))
            result["frames"][key] = stats
            witnesses["frames"][key] = lines

    result["count"], witnesses["count"] = _measure(rows, lambda row: len(row.relation))
    result["flag"], witnesses["flag"] = _measure(rows, lambda row: row.harmless)
    result["harmless"], witnesses["harmless"] = _measure(
        rows, lambda row: (), target=lambda row: row.harmless)
    return result


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True))

"""Replay the 30 December plans. Output is an examiner's record."""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from world import partitions, prepare
from trials import selected, staged, sweep
from returning import uninterrupted, pairings


def run():
    assert __debug__
    report = {'fixed_positions': selected()}
    for n in (6, 8):
        counts = Counter()
        examples = {}
        for index, groups in enumerate(partitions(n)):
            counts['partitions'] += 1
            for d in (1, 0, -1):
                counts['preparations'] += 1
                models, detail = prepare(n, groups, d, detailed=(index == 0))
                detail['fresh'] = sweep(n, groups, d, models, counts)
                if n == 6:
                    detail['staged'] = staged(groups, d, models, counts)
                detail['continuation'] = uninterrupted(models['share'], n, groups, d, counts)
                if n == 8 and d == 1:
                    detail['pairing'] = pairings(models['share'], groups, counts)
                if index == 0:
                    examples[str(d)] = detail
        assert counts['partitions'] == (10 if n == 6 else 35)
        report[str(n)] = dict(checked=dict(counts), first_partition=examples)
    return report


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable checks')
    print(json.dumps(run(), indent=2))

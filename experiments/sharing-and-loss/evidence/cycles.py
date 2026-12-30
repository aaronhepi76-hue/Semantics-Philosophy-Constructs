"""All three-frame words with a fully forced beginning on three sites."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from study import blank, check_repeat, emit, series


def choices(levels):
    for values in product(levels, repeat=3):
        yield tuple(''.join(s for s, x in zip('123', values) if x == k) for k in (1, 0))


def run():
    by_start = {}
    for start in ((), ('12',), ('12',)*7+('23',)*2):
        counts = Counter()
        s = series(blank(3), *start)
        for (h, _), b, c in product(choices((-1, 1)), choices((-1, 0, 1)), choices((-1, 0, 1))):
            p = check_repeat(s, (h, b, c), 20)
            fail = p['first_failure']
            assert fail is None or fail[0] <= 20
            counts['forever' if fail is None else '%02d/%d' % fail] += 1
        assert sum(counts.values()) == 5832
        by_start[','.join(start) or 'blank'] = dict(counts)
    emit({'predictions_by_first_failed_round_and_frame': by_start,
          'direct_rounds_checked_up_to_first_failure_or': 20})


if __name__ == '__main__':
    run()

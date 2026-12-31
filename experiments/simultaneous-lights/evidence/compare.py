"""Compare each picture separately, including multiplicities and all crossing options."""
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import cover
from histories import bits, verdicts, relation


def compare():
    totals = Counter()
    for n in range(7, 12):
        for k in range(n + 1):
            table = verdicts(n, k)
            masks = [bits(p) for p in combinations(range(n), k)]
            totals['unequal_counts'] += len(masks) * ((1 << n) - len(masks))
            for a in masks:
                for b in masks:
                    actual = table.pop((a, b), [0, 0])
                    ways, xs = cover(n, a, b)
                    assert [ways, bits(xs)] == actual, (n, a, b, ways, xs, actual)
                    totals['equal_counts'] += 1
                    totals['legal' if ways else 'impossible'] += 1
                    totals['histories'] += ways
                    if xs:
                        totals[['none', 'oppose', 'agree', 'undetermined'][relation(bits(xs))]] += 1
            assert not table
    assert totals['unequal_counts'] + totals['equal_counts'] == sum(4**n for n in range(7, 12))
    return totals


if __name__ == '__main__':
    print(json.dumps(compare(), indent=2, sort_keys=True))

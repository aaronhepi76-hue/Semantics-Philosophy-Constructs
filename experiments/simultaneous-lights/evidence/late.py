"""Observer's rival. Retain two full pictures and do the comparison only on receipt."""
from collections import Counter
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from route_checks import expected, tested_pairs
from histories import films


def late(n, cap, a, b, s):
    if s is None or not b >> s & 1:
        return 0
    out = 0
    for sign in (-1, 1):
        other = (s + sign) % n
        if not b >> other & 1:
            continue
        # Reading across the path from the sender, excluding this gap.
        if cap is None:
            crossing = a.bit_count() - sum(
                (p >> ((s - sign * j) % n)) & 1
                for j in range(1, n, 2) for p in (a, b))
        else:
            value = 0
            for dist in range(cap-1):
                first, last = (s - sign*dist) % n, (other + sign*dist) % n
                value += (cap - 1 - dist) * (-1)**dist * sum(
                    (p >> pos) & 1 for pos in (first, last) for p in (a, b))
            crossing = (value > cap) + (value > 3 * cap - 3)
        if crossing == 1:
            out |= 1 << other
    return out


if __name__ == '__main__':
    totals = Counter()
    for n, cap, k in tested_pairs():
        for a, b, arrivals in films(n, k):
            goal = expected(n, arrivals)
            for source in (None, *range(n)):
                result = late(n, cap, a, b, source)
                assert result == (0 if source is None else goal[source])
                totals['outputs_'+str(result.bit_count())] += 1
                totals['probes'] += 1
    print(json.dumps(totals, indent=2, sort_keys=True))

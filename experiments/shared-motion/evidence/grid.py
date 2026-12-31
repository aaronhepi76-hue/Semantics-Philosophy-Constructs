"""Complete 4 x 4 receivings. Run python3 -ISB grid.py to replay."""
from collections import Counter
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import rectangles
from views import run


def census():
    totals = [Counter(), Counter()]
    for points in rectangles(4, 4):
        for prior, counts in enumerate(totals):
            counts['connected'] += 1
            if sum(sum(p) % 2 == prior for p in points)*2 != len(points):
                continue
            counts['balanced'] += 1
            verdict = run(points, prior, 8, shuffle=False)
            if not verdict:
                continue
            sites, links, choices, named, relative = verdict
            counts['legal'] += 1
            counts['unique'] += len(choices) == 1
            counts['movements'] += len(choices)
            counts['uniform'] += named['whole'][0]
            counts['contacts'] += len(links)
            counts['forced_somewhere'] += any(named['required'])
            counts['no_fixed_difference_nonuniform'] += (
                not named['whole'][0] and not any(named['required']))
            counts['required'] += sum(named['required'])
            counts.update(named['cases'])
            compulsory = choices[0]
            for m in choices:
                compulsory &= m
            counts['compulsory'] += compulsory.bit_count()
            counts['permissions_still_to_filter_after_leaves'] += (
                named['timing']['after_singles'] != named['timing']['permitted'])
            counts['last_full_gate_change_bound'] = max(counts['last_full_gate_change_bound'],
                                                        named['timing']['settled'])
    return dict(
        scope='Positioned connected subsets of the four-by-four board. Separate role assignments '
              'with even earlier then odd earlier. K=8. No shuffles in this census. '
              'One calculation using axes and one using only straight/bent meetings for each legal film. '
              'Every calculation starts with the original contacts. The fixed suffix is omitted. '
              'Last full gate change bound is the latest unchanged integer visit actually seen.',
        even=totals[0], odd=totals[1])


if __name__ == '__main__':
    print(json.dumps(census(), indent=2, sort_keys=True))

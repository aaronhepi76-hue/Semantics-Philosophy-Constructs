"""Conditional check of the source comparison across small films and all marks.

Permission masks in this table check are prepared independently by the examiner.
No actual movement list is passed to the source comparison. See source_trials.py
for separate complete local executions.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import basis, rectangles, ordered, moves, types
from recipient import compare


def support(n, links, omit=-1):
    """Examiner. Pair greedily with alternating repairs. Follow cycles."""
    adjacent = [[] for _ in range(n)]
    for j, (u, v) in enumerate(links):
        if j != omit:
            adjacent[u].append(v-n)
    assigned = [-1]*n

    def match(u, tried):
        for d in adjacent[u]:
            if d not in tried:
                tried.add(d)
                if assigned[d] == -1 or match(assigned[d], tried):
                    assigned[d] = u
                    return True
        return False

    if any(not match(u, set()) for u in range(n)):
        return None
    reach = [1 << i for i in range(n)]
    for u in range(n):
        for b in adjacent[u]:
            reach[u] |= 1 << assigned[b]
    for j in range(n):
        for i in range(n):
            if reach[i] >> j & 1:
                reach[i] |= reach[j]
    return sum(1 << j for j, (u, v) in enumerate(links) if j != omit and
               reach[assigned[v-n]] >> u & 1)


def check(points, prior, records, laws):
    n, sites, links = ordered(points, prior)
    records['shapes'] += 1
    if n*2 != len(sites):
        return
    actual = moves(2*n, links)
    opened = support(n, links)
    if not actual:
        assert opened is None
        return
    assert opened is not None
    remaining = [support(n, links, i) for i in range(len(links))]
    records['legal'] += 1
    records['movements'] += len(actual)
    records['omission_checks'] += len(links)+1
    for drop, possible in enumerate([opened]+remaining):
        feasible = [word for word in actual if drop == 0 or not word >> (drop-1) & 1]
        if not feasible:
            assert possible is None
            continue
        allowed = 0
        for word in feasible:
            allowed |= word
        assert allowed == possible

    kinds = {k: types(sites, links, k) for k in laws}
    for ids in combinations(range(len(links)), 2):
        mask = sum(1 << j for j in ids)
        uses = {(word & mask).bit_count() for word in actual}
        both_neither = 2 in uses and 0 in uses
        records['pairs'] += 1
        records['mixed'] += int(1 in uses)
        records['both_and_neither'] += int(both_neither)
        records['both_and_neither_and_mixed'] += int(len(uses) == 3)
        for law, row in laws.items():
            sense = kinds[law]
            initial_agree = sense[ids[0]] == sense[ids[1]]
            answer, case, info = compare(2*n, links, sense, ids, opened, 14, literal=False)
            if answer is None:
                a, b = case
                assert remaining[a] is not None and remaining[b] is not None
                independent = (remaining[a] >> b & 1, remaining[b] >> a & 1)
                answer = any(independent)
                case = 'different reports'
                if initial_agree:
                    row['started_equal_then_differed'] += 1
                    row['latest_first_difference'] = max(row['latest_first_difference'],
                                                        info['first_difference'])
                    row['later_difference_with_no_mixed_use'] += int(not answer)
            row[case] += 1
            if both_neither:
                row['initially_equal_both_neither'] += int(initial_agree)
                row['finally_equal_both_neither'] += int(case == 'equal reports')
            assert answer == (1 in uses), (law, points, prior, ids, case, info, uses)


def batch(family):
    records = Counter()
    laws = {k: Counter() for k in ('diagonal', 'vertical')}
    for points, prior in family:
        check(points, prior, records, laws)
    return dict(counts=records, projections=laws)


def main():
    free = list(basis())
    return dict(
        units='One graph per input. All unordered pairs of distinct contacts. '
              'Tally counts include only legal films after the initial shape count. '
              'Largest first difference among pairs initially equal at two variable '
              'sources which differ later. Reversal uses the other time role on each point.',
        operations='K=7. Full records ranked centrally between visits. Individual and '
                   'conditional masks from independent cycle calculation. '
                   'All references checked by direct enumeration.',
        representatives=batch((ps, 0) for ps, _ in free),
        reversed_representatives=batch((ps, 1) for ps, _ in free),
        all_orientations=batch((ps, 0) for _, placements in free for ps in placements),
        subsets=batch((ps, 0) for ps in rectangles()))


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

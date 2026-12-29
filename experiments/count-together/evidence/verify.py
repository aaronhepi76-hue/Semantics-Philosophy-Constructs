"""After the results, check exclusions by counting destinations of subsets.

No receiver, matching, or previous simulation is imported. Read only summaries.
Each bit in a row stands for one candidate destination. A subset that needs as
many distinct places as it has members blocks all links into them from outside.
The direct test deliberately tries every subset on these small instances.
"""
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import json

ROOT = Path(__file__).resolve().parent


def independent(rows):
    full = (1 << len(rows)) - 1
    destinations = [0]
    for row in rows:
        destinations += [choices | row for choices in destinations]
    remaining = list(rows)
    for mask, available in enumerate(destinations):
        if available.bit_count() < mask.bit_count():
            return None
        if available.bit_count() == mask.bit_count():
            others = mask ^ full
            while others:
                bit = others & -others
                remaining[bit.bit_length() - 1] &= ~available
                others ^= bit
    return tuple(remaining)


def once(rows):
    # Remove alternative links at either end of each forced pair.
    free = list(rows)
    for i, row in enumerate(rows):
        if row.bit_count() == 1:
            for j in range(len(rows)):
                if i != j:
                    free[j] &= ~row
    for bit in (1 << i for i in range(len(rows))):
        owners = [i for i, row in enumerate(rows) if row & bit]
        if len(owners) == 1:
            free[owners[0]] &= bit
    return tuple(free)


def check(n, positions):
    counts = Counter()
    for old, new in product(positions, repeat=2):
        rows = tuple(sum(1 << j for j, y in enumerate(new) if (x - y) % n in (0, 1, n-1))
                     for x in old)
        allowed = independent(rows)
        if allowed is None:
            counts['infeasible'] += 1
            continue
        counts['feasible'] += 1
        counts['possible_links'] += sum(item.bit_count() for item in allowed)
        reduced = first = once(rows)
        for _ in rows:
            next_rows = once(reduced)
            if next_rows == reduced:
                break
            reduced = next_rows
        assert all((a & r) == a for a, r in zip(allowed, reduced))
        for name, links in [('local', rows), ('once', first), ('repeated', reduced)]:
            counts[name + '_extra_pairs'] += links != allowed
    return counts


def main():
    # All the uniform-2 comparisons. Vacant even and odd sites are both required.
    summary = json.loads((ROOT / 'links.json').read_text())
    for ring in summary['rings']:
        n = ring['n']
        total = Counter()
        for saved in ring['by_k']:
            k = saved['k']
            supports = [s for s in combinations(range(n), k)
                        if all(any(i not in s for i in range(r,n,2)) for r in (0,1))]
            assert len(supports) == saved['supports']
            c = check(n, supports)
            for key in ('feasible', 'infeasible', 'possible_links', 'local_extra_pairs',
                        'once_extra_pairs', 'repeated_extra_pairs'):
                assert c[key] == saved[key], (n, k, key, c[key], saved[key])
            total += c
        print(n, 'sites at level 2.', total['feasible'], 'feasible steps.',
              total['repeated_extra_pairs'], 'with surplus after repetition.')

    # The wider one-step survey. Check each support set, using the actual old
    # procedure's counts only after calculating the independent answer.
    data = json.loads((ROOT / 'fields.json').read_text())
    totals = Counter()
    for block in data['one_step_by_occupancy'].values():
        c = check(6, [tuple(map(int, key)) for key in block['representatives']])
        expected = block['tested']
        assert c['feasible'] == expected['feasible']
        assert c['infeasible'] == expected['infeasible']
        assert c['possible_links'] == expected['distinct_links']
        assert c['repeated_extra_pairs'] == 0
        totals += c
    print('Six sites with representative levels.', totals['feasible'], 'feasible steps.',
          totals['possible_links'], 'possible individual links. No surplus after repetition.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Leave checks enabled.')
    main()

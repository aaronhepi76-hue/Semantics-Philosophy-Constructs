"""Post-result cross-check. No code imported from the other calculations."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import factorial, comb
from pathlib import Path
import json

here = Path(__file__).resolve().parent


def record(stem):
    return json.loads((here / (stem + '.json')).read_text())


def physical_count(wires):
    # Count schedules by the set of preceding events and by which receipt came first.
    needed = {c: set() for c in 'LMR'}
    for u, v in wires:
        needed['!' + u + v] = {u}
        needed['>' + u + v] = {'!' + u + v}
        needed[v].add('>' + u + v)
        needed['@' + u + v] = {'>' + u + v}
    def count(a, b):
        @cache
        def finish(seen):
            if len(seen) == len(needed):
                return 1
            return sum(finish(seen | {e}) for e, deps in needed.items()
                       if e not in seen and deps <= seen and
                       (e != '>' + b or '>' + a in seen) and
                       (e != '@' + a or '@' + b in seen))
        return finish(frozenset())
    @cache
    def unrestricted(seen):
        if len(seen) == len(needed):
            return 1
        return sum(unrestricted(seen | {e}) for e, deps in needed.items()
                   if e not in seen and deps <= seen)
    a, b = wires
    return unrestricted(frozenset()), count(a, b) + count(b, a)


def directed_graphs(n):
    # A bit for each possible destination. Close the table via each place in turn.
    pairs = list(combinations(range(n), 2))
    counts = Counter()
    layouts = defaultdict(lambda: [[], []])
    no_touch = sum(1 << i for i, (u, v) in enumerate(pairs) if u >= 2)
    for states in product(range(3), repeat=len(pairs)):
        reach = [0] * n
        mask = direction = 0
        for i, ((u, v), state) in enumerate(zip(pairs, states)):
            if not state:
                continue
            mask |= 1 << i
            if state == 2:
                u, v = v, u
                direction |= 1 << i
            reach[u] |= 1 << v
        for k in range(n):
            for u in range(n):
                if reach[u] >> k & 1:
                    reach[u] |= reach[k]
        bad = any(reach[i] >> i & 1 for i in range(n))
        left, right = bool(reach[0] & 2), bool(reach[1] & 1)
        answer = ('waiting', 'above', 'below', 'inhibited')[int(left) + 2 * int(right)]
        counts['impossible' if bad else 'legal'] += 1
        counts[('injected_' if bad else '') + answer] += 1
        if not bad:
            lr = layouts[mask]
            if left != right:
                lr[int(right)].append(direction)
    minima, cost, local = Counter(), Counter(), 0
    for plus, minus in layouts.values():
        best = 100
        for x, y in product(plus, minus):
            changed = x ^ y
            k = changed.bit_count()
            best = min(best, k)
            cost[str(k)] += 1
            local += not (changed & ~no_touch)
        minima['disconnected' if best == 100 else str(best)] += 1
    return counts, minima, cost, local


def main():
    out = record('outside')['ordinary_one_pulse_per_wire']
    for wires, case in out.items():
        actual = physical_count(wires.split())
        assert actual == (case['legal'], case['receipts_opposite_passages'])
        print('Passage and reverse receipt', wires, *actual)

    sw = record('sweep')
    orders = record('orders')
    reset = record('resets')
    for case, controls in zip(sw['all_small'], reset['small'], strict=True):
        n = case['places']
        table = orders['labelled_layouts_by_switch_count'][str(n)]
        counts, minima, costs, same = directed_graphs(n)
        assert counts == case['counts']
        assert minima == table['layouts_by_minimum']
        assert costs == table['pairs_by_changes']
        assert same == table['pairs_preserving_radius_1'] == 0
        assert sum(controls['forced_either_direction_by_least_resets'].values()) == (
            counts['above'] + counts['below'])
        assert controls['report_and_reset_sets'] == (
            (4 if n < 5 else 3)**comb(n, 2) * (2**(n-2)))
        for k, num in controls['change_orders_by_reset_count'].items():
            k = int(k)
            assert num == comb(n-2, k) * factorial(n + 2*k) // (6**k)
        print('Sites, legal, impossible, opposite pairs', n, counts['legal'],
              counts['impossible'], sum(costs.values()))
    for key, key2 in (('square', 'parallel'), ('ten_wire_line', 'ten_wire_line'),
                      ('shared_switch_4', 'shared_middle')):
        a, b = orders[key], reset['examples'][key2]
        row = a['minimum_report_loss'], a['minimum_reversals_over_pairs'], a['minimum_internal_cut']
        assert row == tuple(b[x]['count'] for x in ('losses', 'opposite_pair', 'resets'))
        print(key2, 'loss, reversal, drop', *row)
    for row in sw['schedules'].values():
        assert sum(row['outcomes_over_reorders'].values()) == factorial(8)
    print('Checks agree. No claim about who inferred the order.')


if __name__ == '__main__':
    main()

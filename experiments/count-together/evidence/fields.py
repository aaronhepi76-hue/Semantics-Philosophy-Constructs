"""Six sites. Give the original Circle only the two triples of adjacent sums.

Enumerate complete movements independently. Check the final comparison and
update arguments (with multiplicity), joint reports and retained effects.
Only the examiner reconstructs opening sites from masks or distinct amounts.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, pairwise, permutations, product
import json
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'what-changed' / 'evidence'))
from circle import Circle, add, compare, separate


def views(field):
    a, b, c, d, e, f = field
    return (a+b, c+d, e+f), (f+a, b+c, d+e)


def occupied(field):
    return tuple(i for i, x in enumerate(field) if x)


def display(sites, amounts):
    field = [0] * 6
    for i, x in zip(sites, amounts, strict=True):
        field[i] = x
    return tuple(field)


def digits(values):
    return ''.join(map(str, values))


def catalogue():
    # Separation is among ALL possible fields, without revealing a light count.
    compatible = defaultdict(list)
    for field in product(range(4), repeat=6):
        compatible[views(field)].append(field)
    unique = set()
    for reading, fields in compatible.items():
        if sorted(separate(reading)) != fields:
            raise AssertionError(('separation', reading, fields))
        if len(fields) == 1:
            unique.add(fields[0])
    return unique


@cache
def suppliers(old, new):
    """Each permutation lists the previous positions in new-site order."""
    return tuple(p for p in permutations(old)
                 if all(abs(i-j) in (0, 1, 5) for i, j in zip(p, new)))


def journeys(sites):
    """One tuple of paths per complete legal movement history."""
    steps = [suppliers(old, new) for old, new in pairwise(sites)]
    for orders in product(*steps):
        paths = {i: (i,) for i in sites[0]}
        for order, new in zip(orders, sites[1:]):
            paths = {j: paths[i] + (j,) for i, j in zip(order, new)}
        yield tuple(paths.values())


def receive(fields):
    recipient = Circle()
    for field in fields[:-1]:
        recipient.step(views(field))
        if recipient.stopped:
            raise AssertionError(('prefix rejected', fields))

    # Observe actual calls without replacing either operation.
    calls = {compare.__code__: Counter(), add.__code__: Counter()}

    def observe(frame, event, arg):
        if event == 'call' and frame.f_code in calls:
            args = frame.f_locals
            calls[frame.f_code][args['payload'], args['here']] += 1

    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        report = recipient.step(views(fields[-1]))
    finally:
        sys.setprofile(previous)
    return calls[compare.__code__], calls[add.__code__], report, recipient.state()


def checked_links(fields):
    sites = tuple(map(occupied, fields))
    calls = Counter()
    reports, effects, mappings = set(), set(), set()
    n = len(fields) - 1
    for movement in journeys(sites):
        row, after = [], []
        mappings.add(tuple(path[0] for path in movement))
        for path in movement:
            prior, j = path[:-1], path[-1]
            x = fields[-1][j]
            total = sum(field[i] for field, i in zip(fields, prior))
            seen = sum(1 << i for i in set(prior))
            calls[(n, total, seen), (j, x)] += 1
            sign = 'above' if n*x > total else 'below' if n*x < total else 'equal'
            row.append((j, n, sign, 'again' if j in prior else 'new'))
            after.append((j, n+1, total+x, seen | (1 << j)))
        reports.add(tuple(row))
        effects.add(tuple(after))

    compared, updated, report, state = receive(fields)
    now = tuple((j, fields[-1][j]) for j in sites[-1])
    expected = (calls, calls, (now, tuple(sorted(reports))), (not effects, tuple(sorted(effects))))
    actual = (compared, updated, report, state)
    if expected != actual:
        raise AssertionError(('Circle disagrees with paths', fields, expected, actual))

    # On the first transition a singleton visit mask identifies the source.
    # On the second, every middle strength was 2 and openings were distinct.
    if n == 1:
        origin = {1 << i: i for i in sites[0]}
    else:
        origin = {fields[0][i] + 2: i for i in sites[0]}
    links = {(origin[seen if n == 1 else total], j)
             for (_, total, seen), (j, _) in compared}
    predicted = {(i, j) for p in mappings for i, j in zip(p, sites[-1])}
    if links != predicted:
        raise AssertionError(('opening links', fields, predicted, links))
    return links, mappings, compared.total()


def one_step(unique, k):
    candidates = list(combinations(range(6), k))
    uniform = {s: display(s, (2,) * k) for s in candidates}
    examples = {}
    for s in candidates:
        if uniform[s] in unique:
            examples[s] = uniform[s]
        else:
            for levels in product((1, 2, 3), repeat=k):
                field = display(s, levels)
                if field in unique:
                    examples[s] = field
                    break
    counts = Counter(ordered_pairs=0, feasible=0, infeasible=0,
                     distinct_links=0, comparisons=0, complete_assignments=0)
    uniform_counts = counts.copy()
    for old, new in product(examples, repeat=2):
        links, mappings, calls = checked_links((examples[old], examples[new]))
        row = dict(ordered_pairs=1, feasible=int(bool(mappings)), infeasible=int(not mappings),
                   distinct_links=len(links), comparisons=calls, complete_assignments=len(mappings))
        counts.update(row)
        if examples[old] == uniform[old] and examples[new] == uniform[new]:
            uniform_counts.update(row)
    return {
        'subsets': comb(6, k),
        'without_separable_field': [digits(s) for s in candidates if s not in examples],
        'representatives': {digits(s): digits(field) for s, field in examples.items()},
        'tested': counts,
        'uniform_2_subsets': sum(f in unique for f in uniform.values()),
        'uniform_2_pairs': uniform_counts,
    }


def classify(left, right):
    if not left or not right:
        raise AssertionError(('missing origin in legal history', left, right))
    if left == right:
        return 'unchanged'
    if left & right:
        return 'changed_with_overlap'
    if len(left) == len(right) == 1:
        return 'forced_switch'
    return 'disjoint_other'


def three_displays(unique, levels):
    k = len(levels)
    subsets = list(combinations(range(6), k))
    openings = {s: display(s, levels) for s in subsets}
    later = {s: display(s, (2,) * k) for s in subsets}
    histories = Counter(position_triples=len(subsets)**3, separation_failed=0,
                        first_step_impossible=0, second_step_impossible=0, legal=0)
    groups = defaultdict(list)
    for start, finish, mid in product(subsets, repeat=3):
        fields = openings[start], later[mid], later[finish]
        if any(f not in unique for f in fields):
            histories['separation_failed'] += 1
        elif not suppliers(start, mid):
            histories['first_step_impossible'] += 1
        elif not suppliers(mid, finish):
            histories['second_step_impossible'] += 1
        else:
            links, mappings, _ = checked_links(fields)
            origins = {j: {i for i, dest in links if dest == j} for j in finish}
            key = start, finish, views(later[mid])[0]
            groups[key].append((mid, origins, mappings))
            histories['legal'] += 1

    targets = Counter(unchanged=0, changed_with_overlap=0, disjoint_other=0, forced_switch=0)
    pairs = Counter(unordered=0, no_common_complete_mapping=0, any_changed=0,
                    any_disjoint=0, any_forced_switch=0)
    first = {}
    for (start, finish, shared), choices in groups.items():
        for (a, left, p), (b, right, q) in combinations(choices, 2):
            if views(later[a])[1] == views(later[b])[1]:
                raise AssertionError(('indistinguishable middles', a, b))
            pairs['unordered'] += 1
            pairs['no_common_complete_mapping'] += p.isdisjoint(q)
            outcomes = set()
            for j in finish:
                kind = classify(left[j], right[j])
                outcomes.add(kind)
                targets[kind] += 1
                if kind not in first:
                    first[kind] = {
                        'opening': digits(start), 'middles': [digits(a), digits(b)],
                        'finish': digits(finish), 'target': j,
                        'middle_first_view': shared,
                        'middle_second_views': [views(later[x])[1] for x in (a, b)],
                        'opening_origins': [sorted(left[j]), sorted(right[j])],
                    }
            pairs['any_changed'] += bool(outcomes - {'unchanged'})
            pairs['any_disjoint'] += bool(outcomes & {'forced_switch', 'disjoint_other'})
            pairs['any_forced_switch'] += 'forced_switch' in outcomes
    if targets.total() != k * pairs['unordered']:
        raise AssertionError(('target coverage', k, pairs, targets))
    if k == 2 and pairs['no_common_complete_mapping']:
        raise AssertionError(('one changed display despite a common gap', first))
    if k == 3 and not targets['forced_switch']:
        raise AssertionError(('missing predicted switch', first))
    return {
        'opening_strengths_in_site_order': levels,
        'histories_by_first_exclusion': histories,
        'pairs': pairs,
        'target_partition': targets,
        'targets_changed': targets.total() - targets['unchanged'],
        'targets_disjoint': targets['forced_switch'] + targets['disjoint_other'],
        'first_examples': first,
    }


def main():
    unique = catalogue()
    steps = {k: one_step(unique, k) for k in range(1, 7)}
    all_pairs, uniform_pairs = Counter(), Counter()
    for row in steps.values():
        all_pairs.update(row['tested'])
        uniform_pairs.update(row['uniform_2_pairs'])
    result = {
        'uniquely_separable_fields_including_empty': len(unique),
        'one_step_by_occupancy': steps,
        'one_step_totals': {
            'positive_subsets': sum(row['subsets'] for row in steps.values()),
            'represented_subsets': sum(len(row['representatives']) for row in steps.values()),
            'uniform_2_subsets': sum(row['uniform_2_subsets'] for row in steps.values()),
            'tested': all_pairs,
            'uniform_2_pairs': uniform_pairs,
        },
        'three_displays_by_occupancy': {len(a): three_displays(unique, a)
                                        for a in ((1, 3), (1, 2, 3))},
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

"""Exhaustive small comparisons in the plan."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from films import enumerate_moves, fixed_graphs, grid, labelled_graphs, union
from gates import Supply, sample


def bucket(k, d):
    return dict(K=k, D=d, graphs=0, legal=0, representatives=0, legal_representatives=0,
                possible=0, impossible=0, possible_on_one_movement=0, rules={})


def inspect(out, name, pairs, n, multiplicity, moves):
    out['graphs'] += multiplicity
    out['representatives'] += 1
    if not moves:
        return
    allowed = union(moves)
    out['legal'] += multiplicity
    out['legal_representatives'] += 1
    out['possible'] += allowed.bit_count()
    out['impossible'] += len(pairs) - allowed.bit_count()
    out['possible_on_one_movement'] += sum(
        sum((v >> j) & 1 for v in moves) == 1 for j in range(len(pairs)))
    for permanent in [False, True]:
        grant = Supply(out['K'], out['D'], permanent)
        records = out['rules'].setdefault('permanent' if permanent else 'first', {
            'allotted': grant.constants()[-1], 'calls': 0, 'reopens': 0,
            'total_changing_rounds': 0, 'longest': -1, 'last_gate_change': -1,
            'negative_but_possible': 0, 'zero_but_possible': 0})
        result = sample(n, pairs, grant)
        assert result['live'] == result['kept_throughout'] == allowed, (
            grant, name, n, pairs, allowed, result)
        records['calls'] += 1
        records['total_changing_rounds'] += result['settled']
        for j, y in enumerate(result['differences']):
            if (allowed >> j) & 1:
                records['negative_but_possible'] += int(y < 0)
                records['zero_but_possible'] += int(y == 0)
                if y < 0:
                    records.setdefault('negative_case', [name, pairs[j], y])
        for t, _, reopened in result['changes']:
            if reopened:
                records.setdefault('first_return', [name, t, reopened])
                records['reopens'] += reopened.bit_count()
            if t > records['last_gate_change']:
                records['last_gate_change'] = t
                records['latest_gate_case'] = name
        if result['settled'] > records['longest']:
            records['longest'] = result['settled']
            records['longest_case'] = name


def census():
    graphs = {}
    for n in range(5):
        bucket_n = graphs[n] = bucket(max(n, 1), max(n, 1))
        for word, pairs, moves, count in labelled_graphs(n, n == 4):
            inspect(bucket_n, word, pairs, n, count, moves)
    grid_shapes = {n: bucket(7, 4) for n in range(2, 8)}
    for points, count in fixed_graphs(7):
        early, _, pairs = grid(points)
        n = len(early)
        moves = enumerate_moves(n, pairs)
        inspect(grid_shapes[n], points, pairs, n, count, moves)
    assert sum(g['representatives'] for g in grid_shapes.values()) == 634
    assert sum(g['legal_representatives'] for g in grid_shapes.values()) == 633
    return dict(
        meaning='Graphs and legal count labelled graphs or shapes up to translation. '
                'All other totals count the executed representatives only. '
                'Possible on one movement counts steps used by exactly one complete movement.',
        indexing='Integer identifier uses bit n*u+v. Grids use coordinates with even sum early. '
                 'No relabelling reduction below 4 per side on abstract graphs. '
                 'At 4 reduce by independent permutations. Square grid reduces rotations and reflections.',
        timing='Ticks count completed changing updates. A globally unchanged update extends to the '
               'common duration by proof. Negative one for last gate change means none.',
        abstract=graphs, grid=grid_shapes)


if __name__ == '__main__':
    print(json.dumps(census(), indent=2))

"""Altered rules, contact counts and individual possible differences."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from films import enumerate_moves, fixtures, grid, union
from gates import Supply, sample, update


def deprived(n, pairs, grant):
    """Remove repeated values at the sum. Only the value, with neither
    its multiplicity nor a separate degree, may affect a point.
    """
    p = [0] * (2*n)
    k = (1 << len(pairs)) - 1
    for t in range(grant.constants()[-1]):
        passing, _, outputs, _, _ = update(p, pairs, k, n, grant)
        assert passing == k
        reports = [set() for _ in p]
        for (u, v), x in zip(pairs, outputs):
            reports[u].add(x)
            reports[n+v].add(x)
        assert len({tuple(row) for row in reports}) == 1
        _, q, r, _ = grant.constants()
        delta = []
        for i, row in enumerate(reports):
            need = r*q-sum(row)
            sign = (1 if need >= 0 else -1) * (1 if i < n else -1)
            delta.append(sign * (abs(need) // (2*grant.D*r)))
        if not any(delta):
            return dict(gates=passing, settled=t, report=outputs[0])
        p = [x+h for x, h in zip(p, delta)]
    raise AssertionError('deprived calculation still changing')


def extras():
    path = ((0, 0), (1, 0), (1, 1))
    square = path + ((0, 1),)
    out = {}
    for permanent in (False, True):
        grant = Supply(2, 2, permanent)
        p = deprived(2, path, grant)
        c = deprived(2, square, grant)
        assert p['gates'] == 7 and c['gates'] == 15
        assert (c['report'], c['settled']) == (p['report'], p['settled'])
        assert sample(2, path, grant)['live'] == union(enumerate_moves(2, path)) == 5
        assert sample(2, square, grant)['live'] == union(enumerate_moves(2, square)) == 15
        block = []
        for pairs in (path, square):
            _, _, outputs, _, _ = update([0]*4, pairs, 15, 2, grant)
            assert outputs[0] > 0 and len(set(outputs)) == 1
            # If a point has duplicate equal readings at the beginning, close
            # every step at that point. Calculate the union of those removals.
            row = [[] for _ in range(4)]
            for (u, v), x in zip(pairs, outputs):
                row[u].append(x)
                row[2+v].append(x)
            repeated = {i for i, xs in enumerate(row) if len(xs) > len(set(xs))}
            keep = sum(1 << j for j, (u, v) in enumerate(pairs)
                       if u not in repeated and 2+v not in repeated)
            assert keep == 0
            block.append(keep)
        out['permanent' if permanent else 'first'] = dict(
            path_set=p, square_set=c, path_proper=5, square_proper=15,
            path_and_square_close_at_duplicates=block)
    return out


def main():
    fan = tuple([(0, 0)]+[e for i in range(1, 5) for e in ((0, i), (i, 0), (i, i))])
    examples = {}
    for case in ('A', 'B', 'A_prime', 'C', 'single', 'far', 'squares', 'circle', 'fan'):
        if case == 'fan':
            n, pairs = 5, fan
        else:
            early, late, pairs = grid(fixtures()[case])
            n = len(early)
        d = max(sum(e[j] == i for e in pairs) for j in [0, 1] for i in range(n))
        moves = enumerate_moves(n, pairs)
        possible = union(moves)
        result = examples[case] = dict(early=n, degree=d, pairs=pairs, movements=len(moves),
                                       possible=possible, frozen=(1 << len(pairs))-1, trials=[])
        if case != 'fan':
            result.update(early_points=early, late_points=late)
        for k, bound in ([(n, d), (n+1, d)] if case in ('squares', 'fan') else [(n, d)]):
            for permanent in (False, True):
                grant = Supply(k, bound, permanent)
                actual = sample(n, pairs, grant)
                assert actual['live'] == actual['kept_throughout'] == possible
                reverse = tuple((v, u) for u, v in pairs)
                opposite = sample(n, reverse, grant)
                back = actual['p'][n:] + actual['p'][:n]
                assert opposite == {**actual, 'p': [-p for p in back]}
                positive = sum(1 << j for j, y in enumerate(actual['differences'])
                               if y > 0)
                assert positive & ~actual['live'] == 0
                row = dict(rule='permanent' if permanent else 'first', K=k, D=bound,
                           changes=actual['changes'], settled=actual['settled'],
                           positive_at_read=positive, final_y=actual['differences'])
                if case in ('A', 'squares'):
                    altered = sample(n, pairs, grant, weak=False)
                    row.update(no_weak=altered['live'], altered_settled=altered['settled'],
                               altered_changes=altered['changes'])
                    assert row['no_weak'] == result['frozen'] != possible
                if case == 'fan':
                    assert len(moves) == 5 and possible == 8191 and not positive & 1
                    assert row['final_y'][0] < 0
                result['trials'].append(row)
    return dict(indexing='Bit j denotes step j in pairs, least significant first. '
                         'Frozen uses no updates. Positive uses the original dynamics until the read. '
                         'Also checked reversal of roles. No weak retains the usual gate threshold.',
                examples=examples, duplicate_reports=extras())


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))

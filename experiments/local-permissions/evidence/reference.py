"""Literal check of levels.md and close.md on three films.

The laws, contacts, roles and bounds are given. Test safety at every read
and exact gates at rest against the predicted movements in physical.md
and difference.md, rederived by permutation. An early loss, wrong gate,
excess discrepancy, missed deadline or difference in any visit refutes
the corresponding prediction or implementation check. Only the examiner
knows the permutations or uses repetition to cover the constant suffix.
"""
from itertools import permutations, product
import json
from pathlib import Path
from runpy import run_path


def cases():
    # The indices are for the examiner. Each side starts at zero.
    def grid(*boxes):
        points = sorted(xy for box in boxes for xy in product(*box))
        early, late = ([xy for xy in points if sum(xy) % 2 == r] for r in (0, 1))
        edges = tuple((i, j) for i, (x, y) in enumerate(early)
                      for j, (u, v) in enumerate(late) if abs(x-u) + abs(y-v) == 1)
        return (len(early), 3, edges)

    yield 'A', grid((range(2), range(3)), (range(2, 4), range(2, 5)))
    yield 'squares', grid(((-1, 0), (0, 1)), ((1, 2), (-1, 0)))
    yield 'fan', (5, 5, tuple((i, j) for i, j in product(range(5), repeat=2)
                              if not i or not j or i == j))


def trunc(n, d):
    q, r = divmod(n, d)
    return q + int(n < 0 and r != 0)


def visits(K, D, edges, rule):
    """Yield the pre-update numbers, permissions and reports on each visit."""
    M = K * D
    permanent = rule == 'close'
    Q = (8 if permanent else 16) * M**2
    R = 1 if permanent else 8 * K * M
    T = (2 * K * Q**2) // D
    ends = [(a, K+b) for a, b in edges]
    ports = [[j for j, pair in enumerate(ends) if i in pair] for i in range(2*K)]
    assert max(map(len, ports)) <= D
    p = (0,) * (2*K)
    live = (True,) * len(edges)
    for t in range(T):
        y = tuple(p[a] - p[b] for a, b in ends)
        if permanent:
            live = tuple(on and d > -K*Q for on, d in zip(live, y))
            X = tuple(max(4*M, d) if on else 0 for on, d in zip(live, y))
        else:
            live = tuple(2*d > -3*K*Q for d in y)
            X = tuple(max(0, R*d, d + 4*K*Q) for d in y)
        totals = tuple(sum(X[j] for j in ids) for ids in ports)
        w = tuple((R*Q - x) * (1 if i < K else -1) for i, x in enumerate(totals))
        inc = tuple(trunc(a, 2*D*R) for a in w)
        assert max(map(abs, p)) < T
        assert max(X) <= (max(4*M, 2*T) if permanent else max(2*R*T, 2*T+4*K*Q))
        yield t, p, y, live, X, totals, inc
        if not any(inc):
            assert max(map(abs, w)) < 2*D*R
            assert sum(map(abs, w)) * (2 if permanent else 4) * M < R*Q
            return T
        p = tuple(a+b for a, b in zip(p, inc))
    raise AssertionError("No fixed point by T")


def examine(K, D, edges, rule):
    movements = [set(enumerate(perm)) for perm in permutations(range(K))
                 if all(pair in edges for pair in enumerate(perm))]
    assert movements
    possible = set.union(*movements)
    # The two grids have one impossible crossing. On the fan inspect (0, 0).
    focus, = (set(edges) - possible) or {(0, 0)}
    i = edges.index(focus)
    cutoff = -(8 if rule == 'close' else 24) * K * (K*D)**2
    first_above_after_loss = None
    records = visits(K, D, edges, rule)
    changes = []
    previous = (True,) * len(edges)
    while True:
        try:
            visit = next(records)
        except StopIteration as end:
            T = end.value
            break
        t, p, y, live, X, _, _ = visit
        if live != previous:
            changes.extend(dict(t=t, edge=edge, open=new, y=d, X=x)
                           for edge, old, new, d, x in zip(edges, previous, live, y, X)
                           if old != new)
        if not live[i] and y[i] > cutoff and first_above_after_loss is None:
            first_above_after_loss = dict(t=t, y=y[i], X=X[i])
        previous = live
        allowed = {edge for edge, on in zip(edges, live) if on}
        assert possible <= allowed
        yield visit
    assert possible == allowed
    return dict(K=K, D=D, T=T, visits=t+1, changes=changes, final_p=p, focus=focus,
                cutoff=cutoff, first_above_while_closed=first_above_after_loss,
                final_y=y[i], final_X=X[i], final_open=live[i],
                movements=len(movements), possible=len(possible))


# Only the comparison below has access to gates.py.
def compare(gates, K, D, edges, rule):
    expected = examine(K, D, edges, rule)

    def check(t, p, data):
        mask, y, X, totals, inc = data
        assert 0 <= mask < (1 << len(edges))
        live = tuple(bool(mask & (1 << i)) for i in range(len(edges)))
        got = (t, tuple(p), tuple(y), live, tuple(X), tuple(totals), tuple(inc))
        want = next(expected, None)
        assert got == want, (rule, got, want)

    supply = gates['Supply'](K, D, rule == 'close')
    run = gates['sample'](K, edges, supply, record=check)
    try:
        next(expected)
    except StopIteration as end:
        summary = end.value
    else:
        raise AssertionError("Recipient stopped before reference")
    assert (summary['T'], summary['visits']) == (run['allotted'], run['settled']+1)
    return summary


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    gates = run_path(str(here / 'gates.py'))
    result = {name: {law: compare(gates, *args, law) for law in ('levels', 'close')}
              for name, args in cases()}
    count = sum(row['visits'] for case in result.values() for row in case.values())
    report = dict(compared_visits=count, cases=result,
                  fields=['tick', 'p', 'y', 'open', 'X', 'totals', 'delta'])
    print(json.dumps(report, indent=2))

"""Test the actual contact sequences used to encode the recorder argument."""
import sys
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from literal import actors, emit, history, prepare


def run(m, fixed, steps, omit=()):
    letters = actors(prepare(m))[1:-1]
    counts = [0] * m
    opportunities, receipts = [], []
    singles = [0] * m
    for t, row in enumerate(steps):
        assert len(row) == m
        if not fixed:
            receipts.append(''.join(i for j, i in enumerate(letters) if (t, j) not in omit))
            opportunities.append(tuple(1-x for x in row))
        for j, (letter, x) in enumerate(zip(letters, row, strict=True)):
            drop = (t, j) in omit
            if fixed:
                assert not drop or x >= 0
                first = letter if x == 1 else ''
                last = letter if x != -1 and not drop else ''
                receipts.extend([first, last])
                opportunities.extend([(0,)*m, tuple(int(j == i) for i in range(m))])
                singles[j] += len(first) + len(last)
            counts[j] = max(0, counts[j] + x - drop)
    if fixed:
        assert all(len(u) <= 1 for u in receipts)
        assert all(sum(j in u for u in receipts) == n
                   for j, n in zip(letters, singles, strict=True))
    elif not omit:
        assert set(receipts) == {letters}
    state, _, seen = history(m, receipts, opportunities)
    assert seen == tuple(counts)
    return state, seen, tuple(singles), tuple(opportunities)


def exhaustive(fixed):
    tests = 0
    groups = {}
    agendas = set()
    pairs = tuple(product((-1, 0, 1), repeat=2))
    for steps in product(pairs, repeat=3):
        state, result, totals, offers = run(2, fixed, steps)
        assert groups.setdefault((result, totals), state) == state
        agendas.add(offers)
        actual = [(t, i) for t, pair in enumerate(steps) for i, x in enumerate(pair)
                  if not fixed or x >= 0]
        for n in range(3):
            for take in combinations(actual, n):
                altered, counts, _, again = run(2, fixed, steps, take)
                assert again == offers
                for i in range(2):
                    if not any(site == i for _, site in take):
                        assert counts[i] == result[i]
                tests += 1
        if not fixed:
            assert len(offers) == 3
        else:
            assert len(offers) == 12
    assert len(agendas) == (1 if fixed else 729)
    return dict(intact=729, schedules=len(agendas), keys=len(groups),
                distinct_full_states=len(set(groups.values())),
                histories_with_changes_including_none=tests)


def separate(m, p, fixed):
    n = 2*p + 1

    def make(r, late_list=False, late_time=False, offset=0, old=0, lower=False):
        prior = [(int(t < offset), int(t == old)) + (0,)*(m-2) for t in range(2)]
        chosen = set(range(p-1)) | {p-1+int(late_list)}
        larger = 2*p if lower else r
        rises = chosen | set(range(2*n-(r-p), 2*n))
        path = [int(t in rises) for t in range(2*n)]
        path += [-int(t < larger-p) for t in range(n)]
        path += [int(t == (n-1 if late_time else 0)) for t in range(n)]
        return prior + [(x,) + (0,)*(m-1) for x in path]

    def pair(left, right, query, expected):
        status, actual = [], []
        for line in (left, right):
            assert all(line[t][j] >= 0 for t, j in query)
            state, result, _, ordinary = run(m, fixed, line)
            _, changed, _, copied = run(m, fixed, line, query)
            assert ordinary == copied
            status.append((state, result))
            actual.append(changed[:2])
        assert status[0] == status[1]
        assert actual == expected
        return dict(remaining=status[0][1][:2], named=len(query), altered=actual)

    return dict(sites=m, budget=p, fixed_schedule=fixed,
                high_lists=pair(make(2*p), make(2*p, late_list=True),
                                [(2+j, 0) for j in range(p)], [(1, 1), (2, 1)]),
                low_times=pair(make(p, lower=True), make(p, late_time=True, lower=True),
                               [(2+3*n, 0)], [(0, 1), (1, 1)]),
                previous_separation=pair(make(2*p, offset=2), make(p, True, True, 2, 1),
                                         [(0, 1)], [(p+3, 0), (p+3, 1)]))


if __name__ == '__main__':
    emit(dict(fully_received=exhaustive(False), fixed_schedule=exhaustive(True),
              common_table_tests=[separate(m, p, fixed)
                                  for m, p, fixed in product((2, 3), (1, 2), (True, False))]))

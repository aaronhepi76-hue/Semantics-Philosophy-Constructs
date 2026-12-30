"""Mathematical checks of reports/sensing-reorganised/order.md, 50d9188.
No field update or proposed moving machine runs in this calculation.
"""
from itertools import combinations
from collections import Counter
import json


POSITIONS = '1234'
FRAMES = tuple(map(''.join, combinations(POSITIONS, 2)))
NEIGHBOURS = {a: [b for b in FRAMES if len(set(a) & set(b)) == 1] for a in FRAMES}
STILL = {(a, b): next(iter(set(a) & set(b))) for a in FRAMES for b in NEIGHBOURS[a]}


def shared(a, b):
    return STILL[a, b]


def first_follows(a, b, position):
    assert position in a and b in NEIGHBOURS[a]
    return position if position in b else (b[0] if b[1] in a else b[1])


def local_counts(path):
    # Last frame repeats the first. Count the triple across the join once.
    assert path[0] == path[-1]
    triples = zip(path, path[1:], path[2:] + path[1:2])
    counts = [0]*len(POSITIONS)
    for a, b, c in triples:
        for j, site in enumerate(POSITIONS):
            counts[j] += site in a and site in b and site in c
    return counts


def check_paths():
    records = [Counter(moves=i, paths=0, closed=0, exchanges=0) for i in range(10)]

    def visit(path, pos, rank):
        n = len(path) - 1
        last = path[-1]
        if n:
            row = records[n]
            row['paths'] += 1
            assert pos == last[rank]
            first_still = shared(path[0], path[1])
            last_still = shared(path[-2], last)
            # Use only local overlapping triples, no closing window here.
            agreements = sum((i in a and i in b and i in c)
                             for a, b, c in zip(path, path[1:], path[2:]) for i in POSITIONS)
            did_switch = (n - 1 - agreements) % 2
            assert (pos == last_still) == ((first_still == '1') ^ bool(did_switch))
            if last == '12':
                row['closed'] += 1
                row['exchanges'] += pos == '2'
                assert (pos == '2') == ((n - sum(local_counts(path))) % 2)
        if n == 9:
            return
        for new in NEIGHBOURS[last]:
            s = shared(last, new)
            out = last[0] if last[1] == s else last[1]
            into = new[0] if new[1] == s else new[1]
            crosses = min(into, out) < s < max(into, out)
            visit(path+[new], first_follows(last, new, pos), rank ^ int(crosses))

    visit(['12'], '1', 0)
    assert [r['paths'] for r in records[1:]] == [4**n for n in range(1, 10)]
    assert sum(r['closed'] for r in records) == 58140
    return [dict(row) for row in records[1:]]


def tables(path):
    return [[Counter((i in a, j in b) for a, b in zip(path, path[1:]))
             for j in POSITIONS] for i in POSITIONS]


def example(s, t, match):
    a, b = s.split(), t.split()
    assert Counter(a) == Counter(b)
    ta, tb = tables(a), tables(b)
    assert (ta == tb) == match
    common = [[tt[True, True] for tt in row] for row in ta] if match else None
    results = []
    for path, end in [(a, '2'), (b, '1')]:
        trajectory = '1'
        for p, q in zip(path, path[1:]):
            trajectory += first_follows(p, q, trajectory[-1])
        assert trajectory[-1] == end
        counts = local_counts(path)
        assert (len(path) - 1 - sum(counts)) % 2 == (end == '2')
        flags = sum(any(i in x and i in y and i in z for x, y, z in
                        zip(path, path[1:], path[2:])) for i in POSITIONS)
        results.append(dict(path=path, from_1=trajectory, cyclic_counts=counts,
                            sites_ever_in_three_noncyclic=flags))
    return dict(traces=results, consecutive_11=common,
                same_single_site_transition_tables=all(ta[i][i] == tb[i][i] for i in range(4)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable checks')
    x, y = '12 13 23 12 14 12', '12 13 14 12 23 12'
    results = dict(
        through_nine_moves=check_paths(),
        first=example(x, y, False),
        appended=example(x+' 23 12', y+' 23 12', False),
        repeated=example('12 13 23 12 14 12 13 14 34 13 12 13 14 12 24 14 13 14 12',
                         '12 13 14 12 23 12 13 14 12 13 34 13 14 12 13 14 24 14 12', False),
        stronger=example('12 24 14 34 13 23 12 13 14 12',
                         '12 24 12 14 34 14 13 23 13 12', True))
    assert results['repeated']['same_single_site_transition_tables']
    print(json.dumps(results, indent=2))

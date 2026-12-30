"""Two recipients. Run with python3 -ISB joint.py.

Exhaust positive complete cycles using the count recurrence, not a field
simulation. At a given length the last pulse set is fixed (blank or SC).
Masks have cycle 1 in the low bit. Duplicated histories are merged only
after evaluating actual counts on every subset and grouping by full table.
"""

from collections import defaultdict
from itertools import combinations, product
import json
from math import comb
from typing import NamedTuple


class Record(NamedTuple):
    receipts: int
    answers: tuple  # final counts from replay on all omission masks
    rises: tuple    # for the proposed promised labels only


def replay(k, receipts, offers):
    answers, successes, path = [], [], []
    for omitted in range(1 << k):
        r = 0
        for t, a in enumerate(offers):
            r += ((receipts & ~omitted) >> t) & 1
            used = min(a, r)
            r -= used
            if not omitted:
                successes.append(used)
                path.append(r)
        answers.append(r)
    rises = tuple(t + 1 for t in range(k)
                  if min(path[t:]) > (path[t - 1] if t else 0))
    assert len(rises) == answers[0]
    return Record(receipts, tuple(answers), rises), tuple(successes)


def full_table(k, a, b):
    """Add twice the pair gains from each cycle, including all successes."""
    (left, sa), (right, sb) = a, b
    AS, BS, SC, AB, AC, BC = 1, 1, 0, 5, 0, 0
    for t in range(k):
        x, y = (left.receipts >> t) & 1, (right.receipts >> t) & 1
        if x and y:
            AB += 1
            AC += 1
            BC += 1
        else:
            AC += 2 * x
            BC += 2 * y
        AS += 2 + 2 * sa[t]
        BS += 2 + 2 * sb[t]
        AC += 2 * sa[t]
        BC += 2 * sb[t]
        AB += 4
        SC += 2
    return AS, BS, SC, AB, AC, BC


def groups(k):
    local, fixed = [], {}
    for offers in product(range(k + 1), repeat=k):
        for receipts in range(1 << k):
            record, successes = replay(k, receipts, offers)
            local.append((record, successes))
            single = tuple(record.answers[1 << t] for t in range(k))
            key = offers, record.answers[0], single
            assert fixed.setdefault(key, record.answers) == record.answers
    # Every pair of lists is present, including independent orderings.
    by_table = defaultdict(set)
    for a, b in product(local, repeat=2):
        by_table[full_table(k, a, b)].add((a[0], b[0]))
    assert len(local) ** 2 == (2 * (k + 1)) ** (2 * k)
    return by_table, len(local) ** 2


def decode(k, table):
    """Recover (receipt totals, joint receipts, final counts) at m=2."""
    AS, BS, SC, AB, AC, BC = table
    assert SC == 2 * k
    s, t = (AS - 1) // 2 - k, (BS - 1) // 2 - k
    joint = AB - 5 - 4 * k
    n, m = (AC + joint) // 2 - s, (BC + joint) // 2 - t
    assert (AS, BS) == (1 + 2 * (k + s), 1 + 2 * (k + t))
    assert (AC, BC) == (2 * (n + s) - joint, 2 * (m + t) - joint)
    return n, m, joint, n - s, m - t


def candidates(k, n, r):
    """Choose W, then try every possible completion before its start."""
    for w in (range(r, n + 1) if r else (0,)):
        for W in combinations(range(k), w):
            for prefix in combinations(range(W[0] if W else k), n - w):
                yield W, set(prefix + W)


def completions(k, n, m, joint, r, s):
    # n, m and the size of the intersection specify the whole G here.
    a, b = candidates(k, n, r), candidates(k, m, s)
    return {(W, V) for (W, X), (V, Y) in product(a, b)
            if len(X & Y) == joint}


def factor(W, r, p):
    if not r:
        return 1
    q = min(p, r)
    return comb(len(W) - r + q - 1, q - 1)


def effective(record, k):
    intact = record.answers[0]
    return tuple(t for t in range(k) if record.answers[1 << t] != intact)


def conflict(left, right):
    return any(x is not None and y is not None and x != y
               for x, y in zip(left, right))


def graph(records, queries, p):
    """Compare full answers, partial functions and rise labels separately."""
    unrestricted, promised, labels = {}, {}, defaultdict(set)
    keys = []
    for a, b in records:
        answers = tuple((a.answers[x], b.answers[y]) for x, y in queries)
        legal = tuple(None if x & ~a.receipts or y & ~b.receipts else z
                      for (x, y), z in zip(queries, answers))
        u = unrestricted.setdefault(answers, len(unrestricted))
        v = promised.setdefault(legal, len(promised))
        labels[a.rises[:p], b.rises[:p]].add(v)
        keys.append((u, v))
    edges = [set() for _ in promised]
    for (left, i), (right, j) in combinations(promised.items(), 2):
        if conflict(left, right):
            edges[i].add(j)
            edges[j].add(i)
    for group in labels.values():
        assert all(not (edges[i] & group) for i in group)
    return keys, edges, len(labels)


def exact_labels(edges):
    """Find a clique, then exhaust colorings up from its size.

    A clique uses distinct labels, whose names can be fixed. When extending
    a coloring, all unused labels are interchangeable. Saturation determines
    only the order of the search.
    """
    best = ()

    def clique(chosen, possible):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen
        while len(chosen) + len(possible) > len(best):
            i = min(possible)
            possible.remove(i)
            clique(chosen + (i,), possible & edges[i])

    vertices = set(range(len(edges)))
    clique((), vertices.copy())
    color = {v: i for i, v in enumerate(best)}

    def extend(limit):
        if len(color) == len(edges):
            return True
        unused = vertices.difference(color)
        forbidden = {v: {color[w] for w in edges[v] if w in color}
                     for v in unused}
        i = max(unused, key=lambda v: (len(forbidden[v]), len(edges[v]), -v))
        for c in range(min(limit, max(color.values()) + 2)):
            if c not in forbidden[i]:
                color[i] = c
                if extend(limit):
                    return True
                del color[i]
        return False

    for count in range(len(best), len(edges) + 1):
        if extend(count):
            assert all(j in edges[i] for i, j in combinations(best, 2))
            assert all(color[i] != color[j] for i in vertices for j in edges[i])
            assert len(set(color.values())) == count
            return count, best, color
    raise AssertionError('no coloring found')


def nontransitive():
    """B is silent. Actual common queries give just one incompatible pair."""
    b = replay(3, 0, (0, 0, 0))
    inputs = [('110', '100'), ('110', '010'), ('011', '001')]
    triples = [replay(3, int(receipts[::-1], 2), tuple(map(int, offers)))
               for receipts, offers in inputs]
    tables = {full_table(3, a, b) for a in triples}
    assert len(tables) == 1
    records = [(a[0], b[0]) for a in triples]
    for p in range(1, 4):
        queries = [(x, 0) for x in range(8) if x.bit_count() <= p]
        _, edges, _ = graph(records, queries, p)
        assert edges == [{1}, {0}, set()]
        assert exact_labels(edges)[0] == 2
    answers = [a.answers[1] if a.receipts & 1 else None for a, _ in records]
    assert answers == [1, 0, None]
    return dict(receipts_and_offers_A=inputs, doubled_table=next(iter(tables)),
                omit_first=answers,
                incompatible_pairs=[[1, 2]], labels=2)


def certificate(records, keys, clique, color):
    """Name vertices by support and the two losses on its earlier receipt."""
    names = {}
    for (a, b), (_, v) in zip(records, keys):
        assert a.receipts == b.receipts
        support = [t for t in range(3) if a.receipts >> t & 1]
        first = 1 << support[0]
        name = ''.join(str(t + 1) for t in support) + '/' + ''.join(
            str(1 - site.answers[first]) for site in (a, b))
        assert names.setdefault(v, name) == name
    assert len(set(names.values())) == 12
    return dict(clique=sorted(names[i] for i in clique),
                label_groups=sorted(sorted(names[i] for i in color if color[i] == c)
                                    for c in set(color.values())))


def check(k):
    by_table, histories = groups(k)
    tables = {decode(k, table): sorted(rows) for table, rows in by_table.items()}
    possible = {(n, m, j, r, s) for n, m in product(range(k + 1), repeat=2)
                for j in range(max(0, n + m - k), min(n, m) + 1)
                for r in range(n + 1) for s in range(m + 1)}
    assert set(tables) == possible and len(tables) == len(by_table)
    W = {}
    for key, rows in tables.items():
        n, m, j, r, s = key
        assert all((a.receipts.bit_count(), b.receipts.bit_count(),
                    (a.receipts & b.receipts).bit_count(), a.answers[0], b.answers[0])
                   == key for a, b in rows)
        W[key] = completions(k, *key)
        assert W[key] == {(effective(a, k), effective(b, k)) for a, b in rows}
    ordered = sum(len({(a.receipts, b.receipts) for a, b in rows}) > 1
                  for rows in tables.values())
    result = dict(k=k, histories=histories, tables=len(tables),
                  tables_with_multiple_receipt_orders=ordered, budgets=[])
    for p in range(2 * k + 1):
        separate = [(x, y) for x, y in product(range(1 << k), repeat=2)
                    if max(x.bit_count(), y.bit_count()) <= p]
        common = [(x, y) for x, y in separate if x.bit_count() + y.bit_count() <= p]
        actual, promised = {}, []
        for key, rows in tables.items():
            n, m, j, r, s = key
            keys, edges, labels = graph(rows, common, p)
            assert (keys, edges, labels) == graph(rows, separate, p)
            size = len({u for u, _ in keys})
            if p:
                classes = defaultdict(set)
                for (a, b), (u, _) in zip(rows, keys):
                    classes[effective(a, k), effective(b, k)].add(u)
                expected = {w: factor(w[0], r, p) * factor(w[1], s, p) for w in W[key]}
                assert {w: len(ids) for w, ids in classes.items()} == expected
                assert size == sum(expected.values())
            else:
                assert size == 1
            minimum, clique, color = exact_labels(edges)
            assert len(clique) == minimum <= labels <= comb(k, min(p, k // 2)) ** 2
            actual[key] = size
            promised.append(minimum)
            if k == 2 and p and (n, m, r, s) == (1, 1, 1, 1):
                assert size == 2
            if k == 3 and p and key in ((2, 0, 0, 1, 0), (2, 2, 2, 1, 1), (2, 2, 1, 1, 1)):
                selected = result.setdefault('selected_tables_positive_p', {})
                counts = dict(arbitrary=size, partial_functions=len(edges),
                              rise_pairs=labels, promised_labels=minimum)
                assert selected.setdefault(str(key), counts) == counts
            if k == 3 and p and key == (2, 2, 2, 1, 1):
                assert (len(edges), labels, minimum) == (12, 9, 7)
                witness = certificate(rows, keys, clique, color)
                assert result.setdefault('joint_twice', witness) == witness
            if (n, m, r, s) == (k, k, min(p, k // 2), min(p, k // 2)):
                assert len(clique) == minimum == comb(k, min(p, k // 2)) ** 2
        assert max(promised) == comb(k, min(p, k // 2)) ** 2
        if k == 3 and p:
            largest = [key for key in actual if actual[key] == max(actual.values())]
            assert result.setdefault('arbitrary_max_tables_positive_p', largest) == largest
        result['budgets'].append([p, len(common), len(separate),
                                  sum(actual.values()), max(actual.values()),
                                  sum(promised), max(promised)])
    return result


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('run with assertions enabled')
    print(json.dumps({
        'table_order': '2 times (AS, BS, SC, AB, AC, BC)',
        'nontransitive': nontransitive(),
        'budget_columns': ['p', 'common_queries', 'separate_queries',
                           'arbitrary_sum', 'arbitrary_max', 'promised_sum', 'promised_max'],
        'table_key': '(A receipts, B receipts, joint receipts, final A, final B)',
        'joint_twice_key': 'common receipt positions / earlier omission losses at A and B',
        'cases': [check(k) for k in range(4)],
    }, indent=2))

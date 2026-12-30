"""One varying recipient, using the complete-cycle count recurrence only.

Cycle 1 is the low bit of a mask. A query names a set of cycles. The examiner
receives no receipt log at decoding. Only the test selects the promised queries.
Run with python3 -ISB single.py.
"""
from bisect import bisect_right
from collections import defaultdict
from functools import cache
from itertools import combinations, product
import json
from math import comb


def direct(receipts, offers, omit):
    """Start again at zero on the altered receipt history."""
    bits = receipts & ~omit
    count = 0
    for a in offers:
        count = max(0, count + (bits & 1) - a)
        bits >>= 1
    return count


def ordinary(receipts, offers):
    """Count each actual success separately, including idle offers in the loop."""
    count = successes = 0
    path = [0]
    for t, a in enumerate(offers):
        count += (receipts >> t) & 1
        for _ in range(a):
            if count:
                count -= 1
                successes += 1
        path.append(count)
    assert count + successes == receipts.bit_count()
    return path, successes


@cache
def advance(state, p, t, received, offered):
    """Only the old record, budget, current position and new contacts enter.

    W=None means a promise of actual receipts. For arbitrary names, the
    first rise is implicit in W. The zero budget never stores positions.
    """
    r, rises, W = state
    new = max(0, r + received - offered)
    implicit = int(W is not None)
    if implicit:
        if not new or not p:
            W = ()
        elif received:
            W += (t,)
    rises = rises[:max(0, new - implicit)]
    if implicit < new <= p and new > r:
        rises += (t,)
    return new, rises, W


def online(bits, offers, p):
    arbitrary = (0, (), ())
    promised = (0, (), None)
    for t, a in enumerate(offers, 1):
        u = bits & 1
        bits >>= 1
        arbitrary = advance(arbitrary, p, t, u, a)
        promised = advance(promised, p, t, u, a)
    return arbitrary, promised


def decode(state, query):
    r, rises, W = state
    if W is not None:
        rises = W[:1] + rises
    lost = 0
    for t in query:
        if W is None or t in W:
            lost = min(lost + 1, bisect_right(rises, t))
    return r - lost


def table_size(k, p, n, r):
    if not p or not r:
        return 1
    q = min(p, r)
    return sum(comb(k - n + w, w) * comb(w - r + q - 1, q - 1)
               for w in range(r, n + 1))


def check_counts(k, p, offered_lists, tested, eligible, labels, by_table,
                 promised, simple, full):
    """Lower families came from direct runs with at most one offer per receipt."""
    tables = [(n, r) for n in range(k + 1) for r in range(n + 1)]
    assert set(tables) == by_table.keys() == promised.keys()
    assert tested == offered_lists * 2**k * sum(comb(k, j) for j in range(p + 1))
    assert eligible == offered_lists * sum(comb(k, j) * 2**(k - j) for j in range(p + 1))

    N = k + 1 if not p else 1 + sum(
        comb(k, w) * sum(comb(w - 1, j) for j in range(p + 1))
        for w in range(1, k + 1))
    assert len(labels) == len(set(labels.values())) == N
    assert simple == labels.keys()
    assert all(len(by_table[n, r]) == table_size(k, p, n, r) for n, r in tables)
    largest = max(map(len, by_table.values()))
    if p == 1:
        assert N == 1 + k * 2**(k - 1)
        for n in range(1, k + 1):
            assert len(by_table[n, 1]) == comb(k + 1, n) - 1
            assert max(len(by_table[n, r]) for r in range(n + 1)) == len(by_table[n, 1])
        assert largest == comb(k + 1, (k + 1) // 2) - 1
    if p == k:
        assert N == (3**k + 1) // 2

    P = sum(comb(k, r) for r in range(p)) + comb(k + 1, p + 1)
    M = comb(k, min(p, k // 2))
    all_received = sum(map(len, full.values()))
    hardest_received = max(map(len, full.values()))
    assert len(set.union(*promised.values())) == all_received == P
    assert max(map(len, promised.values())) == hardest_received == M
    for n, r in tables:
        q = min(p, r)
        assert len(promised[n, r]) <= len(full[r]) == comb(k - r + q, q)
        if n == k:
            assert len(promised[n, r]) == len(full[r])
            assert by_table[n, r] == full[r]
    if p == 1:
        assert P == 1 + k * (k + 1) // 2
    if p == k:
        assert P == 2**k
    return dict(p=p, arbitrary_queries=tested, promised_queries=eligible,
                arbitrary_answers=len(labels), all_received_answers=all_received,
                largest_at_one_table=largest, promised_worst_table=hardest_received)


def exhaustive(k):
    masks = range(1 << k)
    budgets = range(k + 1)
    # At indices 0 through k are the intact query and the singletons
    # in cycle order. The rest also run in order of increasing size.
    omissions = sorted(masks, key=int.bit_count)
    positions = [tuple(t + 1 for t in range(k) if D & (1 << t)) for D in omissions]
    lengths = [sum(D.bit_count() <= p for D in omissions) for p in budgets]
    legal = [[tuple(i for i, D in enumerate(omissions[:length]) if not D & ~u)
              for u in masks] for length in lengths]

    @cache
    def predicted(state, indices):
        return tuple(decode(state, positions[i]) for i in indices)

    labels = [dict() for p in budgets]            # Direct answers -> online record
    by_table = [defaultdict(set) for p in budgets]
    promised = [defaultdict(set) for p in budgets]
    simple = [set() for p in budgets]            # Direct answers on simpler histories
    full = [defaultdict(set) for p in budgets]   # Direct answers, all receipt bits set
    tested = [0] * (k + 1)
    eligible = [0] * (k + 1)
    pairs = [0] * (k + 1)
    compatible = lists = histories = same_single = 0
    for offers in product(budgets, repeat=k):
        lists += 1
        answers = []
        singles = {}
        for u in masks:
            histories += 1
            actual = tuple(direct(u, offers, D) for D in omissions)
            answers.append(actual)
            path, successes = ordinary(u, offers)
            r = path[-1]
            assert r == actual[0]
            table = (r + successes, r)  # Other recipients never receive.
            floors = [min(path[t:]) for t in budgets]
            rises = tuple(t for t in range(1, k + 1) if floors[t] > floors[t - 1])
            W = tuple(t for t in range(1, k + 1) if (u >> (t - 1)) & 1 and 0 not in path[t:])
            assert W == tuple(t for t in range(1, k + 1) if actual[t] != r)
            assert all(actual[t] == r - 1 for t in W)
            assert (not W) == (r == 0) == (len(set(actual)) == 1)

            # Compare the entire response to each fixed list of offers,
            # even across different receipt supports.
            key = actual[:k + 1]
            if key in singles:
                assert singles[key] == actual
            singles[key] = actual
            one_per_receipt = all(a <= ((u >> t) & 1) for t, a in enumerate(offers))
            for p in budgets:
                A, B = online(u, offers, p)
                assert A == (r, rises[1:p], W if p else ())
                assert B == (r, rises[:p], None)
                signature = actual[:lengths[p]]
                allowed = legal[p][u]
                assert predicted(A, legal[p][-1]) == signature, (k, p, u, offers, A)
                assert predicted(B, allowed) == tuple(actual[i] for i in allowed), (k, p, u, offers, B)
                tested[p] += len(signature)
                eligible[p] += len(allowed)
                assert labels[p].setdefault(signature, A) == A
                by_table[p][table].add(signature)
                promised[p][table].add(B)
                if one_per_receipt:
                    simple[p].add(signature)
                    if u == (1 << k) - 1:
                        full[p][r].add(signature)
        if not any(offers):
            assert len(singles) == 2**k
        for u, v in combinations(masks, 2):
            left, right = answers[u], answers[v]
            if left[:k + 1] == right[:k + 1]:
                same_single += 1
                assert left == right
            for i in legal[k][u & v]:
                if left[i] != right[i]:
                    d = len(positions[i])
                    assert d == 0 or k >= d + 2, (offers, u, v, d)
                    pairs[d] += 1
                    break
            else:
                compatible += 1
    assert lists == (k + 1)**k and histories == lists * 2**k
    assert sum(pairs) + compatible == lists * comb(2**k, 2)
    rows = [check_counts(k, p, lists, tested[p], eligible[p], labels[p],
                         by_table[p], promised[p], simple[p], full[p]) for p in budgets]
    return dict(k=k, histories=histories, tables=len(by_table[0]), fixed_lists=lists,
                pairs_equal_intact_and_singles=same_single,
                pairs_first_common_difference_by_size=pairs, pairs_compatible=compatible,
                budgets=rows)


def hand_checks():
    # Nontransitivity of agreement on common legal queries. Only the
    # second triple also coincides on its full terminal table.
    conflicts = {}
    for triple in ((('11', '01'), ('11', '10'), ('01', '00')),
                   (('110', '100'), ('110', '010'), ('011', '001'))):
        histories = [(int(u[::-1], 2), tuple(map(int, a))) for u, a in triple]
        assert all(direct(u, a, 0) == 1 for u, a in histories)
        if len(triple[0][0]) == 3:
            assert all(ordinary(u, a)[1] == 1 for u, a in histories)
        incompatible = []
        for i, j in combinations(range(3), 2):
            u, a = histories[i]
            v, b = histories[j]
            differences = [D for D in range(1 << len(a)) if not D & ~(u & v)
                           and direct(u, a, D) != direct(v, b, D)]
            if differences:
                incompatible.append([i + 1, j + 1])
                assert differences == [1]
        assert incompatible == [[1, 2]]
        conflicts[len(triple[0][0])] = incompatible

    remaining = [direct(3, (0, 0), D) for D in range(4)]
    assert remaining == [2, 1, 1, 0]
    orders = []
    for d in range(1, 5):
        common = (1 << (d - 1)) - 1
        earlier = (0,) * (d - 1) + (1, 0)
        later = (0,) * d + (1,)
        all_bits = (1 << (d + 1)) - 1
        first_d = (1 << d) - 1
        for D in range(all_bits + 1):
            x, y = (direct(all_bits, a, D) for a in (earlier, later))
            if D.bit_count() < d:
                assert x == y == d - D.bit_count()
            if D == first_d:
                assert (x, y) == (1, 0)
            else:
                assert x == y

        # Prefix of d-1 common receipts, then 110 versus 011.
        u, v = (common | (suffix << (d - 1)) for suffix in (0b011, 0b110))
        fixed = later + (0,)
        for D in range(1 << len(fixed)):
            x, y = direct(u, fixed, D), direct(v, fixed, D)
            if not D & ~(u & v):
                if D == u & v:
                    assert D.bit_count() == d and (x, y) == (0, 1)
                else:
                    assert x == y == d - D.bit_count()
            if D == 1 << (d - 1):
                assert (x, y) == (d - 1, d)
        orders.append(dict(d=d, varying_first_d=[direct(all_bits, a, first_d)
                                                 for a in (earlier, later)],
                           fixed_all_common=[direct(bits, fixed, u & v) for bits in (u, v)],
                           fixed_position_d=[direct(bits, fixed, 1 << (d - 1)) for bits in (u, v)]))
    return dict(orders=orders, two_receipts_remaining=remaining,
                incompatible_pairs_of_three_by_k=conflicts)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    print(json.dumps(dict(exhaustive=[exhaustive(k) for k in range(6)],
                          witnesses=hand_checks()), indent=2))

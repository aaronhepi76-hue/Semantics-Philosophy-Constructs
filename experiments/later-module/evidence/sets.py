"""Compare the retention table with private witnesses in the finite families.

The examiner tests the original conditions with sets of label numbers.
Only the Table interface and the numerical record use masks.
"""
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from relations import Table


def subsets(items):
    return tuple(frozenset(s) for k in range(len(items) + 1)
                 for s in combinations(items, k))


def mask(labels):
    return sum(1 << (i - 1) for i in labels)


def families(n):
    """Value 0 has one unrestricted witness. Each member witnesses value 1."""
    withdrawals = sorted(subsets(range(1, n + 1)), key=mask)
    options = [w for w in withdrawals if n == 3 or len(w) == 2]
    cases = {}
    for family in subsets(options):
        entries = [((0,), 0)] + [((1,), mask(s)) for s in family]
        table = Table.make(("b",), entries)
        successful = []
        for w in withdrawals:
            present = any(s <= w for s in family)
            if n == 4 and len(w) == 2:
                assert present == (w in family)
            expected = ((0,), (1,)) if present else ((0,),)
            assert table.possible(mask(w)) == expected, (family, w)
            if present:
                successful.append(w)

        # Recover the minimal withdrawals from all successful queries.
        first = tuple(mask(w) for w in successful if not any(v < w for v in successful))
        rows = (((0,), (0,)),) + ((((1,), first),) if first else ())
        assert table.rows == rows, (family, rows, table.rows)
        cases[tuple(sorted(map(mask, family)))] = (first, tuple(map(mask, successful)))

    ties = 0
    for (a, answers_a), (b, answers_b) in combinations(cases.values(), 2):
        assert (a == b) == (answers_a == answers_b)
        ties += a == b
    states = len({first for first, _ in cases.values()})
    assert (len(cases), states) == ((256, 20) if n == 3 else (64, 64))
    result = dict(families=len(cases), states=states, equal_pairs=ties,
                  withdrawal_cases=len(cases) * len(withdrawals))
    if n == 3:
        # Requiring both 1 and 2 is incomparable with requiring 3 alone.
        tied = ((3, 4), (3, 4, 7))
        assert cases[tied[0]] == cases[tied[1]] == ((3, 4), (3, 4, 5, 6, 7))
        result.update(tied_families=tied, retained=cases[tied[0]][0],
                      successful_withdrawals=cases[tied[0]][1])
    else:
        assert len(options) == 6 and ties == 0
        result.update(pair_masks=list(map(mask, options)), bits=(states - 1).bit_length())
    return result


def modules(columns, labels, withdrawals):
    """Four binary assignments, each excluded forever or violating any local subset."""
    rows = tuple(product((0, 1), repeat=2))
    for conditions in product((None,) + subsets(labels), repeat=4):
        allowed = [(row, s) for row, s in zip(rows, conditions) if s is not None]
        table = Table.make(columns, ((row, mask(s)) for row, s in allowed))
        direct = [tuple(row for row, s in allowed if s <= w) for w in withdrawals]
        yield table, table.project(("i",)), direct


def composition():
    withdrawals = sorted(subsets((1, 2, 3)), key=mask)
    left = list(modules(("i", "x"), (1, 2), withdrawals))
    right = list(modules(("y", "i"), (2, 3), withdrawals))
    assert len(left) == len(right) == 625
    counts = [0] * 8
    cases = 0
    for a, hide_x, xs in left:
        for b, hide_y, ys in right:
            full = a.join(b)
            one = hide_x.join(b)
            both = hide_x.join(hide_y)
            assert one.rows == full.project(("i", "y")).rows, (a, b)
            assert both.rows == full.project(("i",)).rows, (a, b)
            for m, (p, q) in enumerate(zip(xs, ys)):
                # Assemble whole witnesses with the same withdrawals on both
                # sides. Match each surviving x and y on their shared value.
                triples = tuple((i, x, y) for i, x in p for y, j in q if i == j)
                pairs = tuple(sorted({(i, y) for i, x, y in triples}))
                shared = tuple(sorted({(i,) for i, x, y in triples}))
                assert full.possible(m) == triples, (a, b, m, triples)
                assert one.possible(m) == pairs, (a, b, m, pairs)
                assert both.possible(m) == shared, (a, b, m, shared)
                counts[m] += len(triples)
                cases += 1

    # For each triple, six other entries are free. Suspending label 2
    # doubles the options at each of the two matched entries.
    assert counts == [8 * 5**6 * k for k in (1, 2, 4, 8, 2, 4, 8, 16)]
    assert cases == 625**2 * 8
    return dict(modules_per_side=len(left), module_pairs=len(left) * len(right),
                withdrawal_cases=cases, joint_witnesses_by_mask=counts)


def lost_link():
    """The earlier relations i=x and i!=x tie until a new contact reaches x."""
    contact = Table.make(("x",), [((0,), 0)])
    exposed, erased = [], []
    for flip in (0, 1):
        old = Table.make(("i", "x"), [((x ^ flip, x), 0) for x in (0, 1)])
        hidden = old.project(("i",))
        assert hidden.possible(0) == ((0,), (1,))
        for results, before in ((exposed, old), (erased, hidden)):
            after = before.join(contact).project(("i",))
            results.append([i for i, in after.possible(0)])
    assert exposed == [[0], [1]] and erased == [[0, 1], [0, 1]]
    return dict(contact_x=0, kept_x=exposed, hid_x=erased)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    results = dict(three_labels=families(3), four_labels=families(4),
                   composition=composition(), new_access=lost_link())
    print(json.dumps(results, sort_keys=True, separators=(",", ":")))

"""One commitment. Replay with python3 -ISB local.py > local.json.

The examiner supplies finite alphabets, access, and simultaneous obligations.
All tables are free on their records unless a restriction is stated. A
'possible' target has no failing restriction. Counts concern the examiner's
finite comparison, never anything supplied to or sought by a recipient.
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
import json


BIT = (0, 1)


def subsets(values):
    for n in range(len(values) + 1):
        yield from combinations(values, n)


def project(row, indices):
    return tuple(row[i] for i in indices)


# Direct side. Each complete local table contributes one vector on the rows.
# Combining distinct partial sums is exact since the next table is independent.
def contributions(rows, access, settings):
    records = [project(row, access) for row in rows]
    keys = sorted(set(records))
    for values in product(settings, repeat=len(keys)):
        table = dict(zip(keys, values))
        yield tuple(table[record] for record in records)


def sums(rows, parts, modulus):
    reached = {(0,) * len(rows)}
    for access, settings in parts:
        local = tuple(contributions(rows, access, settings))
        reached = {tuple((x + y) % modulus for x, y in zip(old, new))
                   for old in reached for new in local}
    return reached


def first_failure(reached, width):
    """Test restrictions of actual sums, in order of increasing row count."""
    restrictions = list(subsets(range(width)))[1:]
    projections = {}

    def search(target):
        if target in reached:
            return None
        for rows in restrictions:
            if rows not in projections:
                projections[rows] = {project(s, rows) for s in reached}
            if project(target, rows) not in projections[rows]:
                return len(rows)
        raise AssertionError(target)

    return search


# Prediction on full products only. Use 0 as baseline in each alphabet.
def coefficients(rows, target, modulus):
    values = dict(zip(rows, target))
    for point in rows:
        support = tuple(i for i, x in enumerate(point) if x)
        total = 0
        for keep in subsets(support):
            corner = tuple(x if i in keep else 0 for i, x in enumerate(point))
            total += (-1) ** (len(support) - len(keep)) * values[corner]
        yield support, total % modulus


def prediction(width, parts, modulus):
    # H(J) uses only processes that see every coordinate of J.
    groups = {}
    for j in subsets(range(width)):
        allowed = [u for k, u in parts if set(j) <= set(k)]
        groups[j] = {sum(choices) % modulus for choices in product(*allowed)}

    def predict(terms):
        return min((2 ** len(j) for s, c in terms for j in subsets(s)
                    if c not in groups[j]), default=None)

    return predict


def compare(targets, reached, predict, case):
    results = Counter()
    search = first_failure(reached, len(next(iter(reached))))
    for target in targets:
        actual = search(target)
        expected = predict(target)
        assert actual == expected, (case, target, actual, expected)
        results['possible' if actual is None else str(actual)] += 1
    assert results['possible'] == len(reached)
    return results


def full_products(alphabets, modulus, families):
    rows = tuple(product(*map(range, alphabets)))
    targets = {t: tuple(coefficients(rows, t, modulus))
               for t in product(range(modulus), repeat=len(rows))}
    results = Counter()
    for parts in families:
        predict = prediction(len(alphabets), parts, modulus)
        reached = sums(rows, parts, modulus)
        results.update(compare(targets, reached, lambda t: predict(targets[t]),
                               (alphabets, modulus, parts)))
    assert sum(results.values()) == len(families) * modulus ** len(rows)
    return dict(alphabets=alphabets, modulus=modulus, families=len(families),
                targets_per_family=len(targets), outcomes=results)


def binary_products():
    cases = []
    for n in (1, 2, 3):
        switches = [(k, BIT) for k in subsets(range(n))]
        families = [parts for parts in subsets(switches) if parts]
        assert len(set(families)) == 2 ** (2 ** n) - 1
        cases.append(full_products((2,) * n, 2, families))
    return cases


def three_way_product():
    """Follow the same target while access grows. Only 111 requires 1."""
    rows = tuple(product(BIT, repeat=3))
    target = tuple(x * y * z for x, y, z in rows)
    examples = []
    for access in ([(0, 1), (1,)], [(0, 1), (1, 2)],
                   [(0, 1), (1, 2), (0, 2)], [(0, 1, 2)]):
        parts = [(k, BIT) for k in access]
        actual = first_failure(sums(rows, parts, 2), len(rows))(target)
        assert actual == prediction(3, parts, 2)(tuple(coefficients(rows, target, 2)))
        examples.append(dict(access=access, outcome=actual or 'possible'))
    return examples


def other_products():
    cases = []
    for alphabets, m, u, v in (
            ((3, 3), 3, (0, 1, 2), (0, 1, 2)),
            ((3, 2), 4, (0, 2), (0, 2)),
            ((2, 2), 6, (0, 3), (0, 2, 4))):
        parts = (((0,), u), ((1,), v))
        result = full_products(alphabets, m, [parts])
        result['settings_first_and_second_contact'] = [u, v]
        if m == 4:
            rows = tuple(product(range(3), BIT))
            target = (1,) * len(rows)
            size = first_failure(sums(rows, parts, m), len(rows))(target)
            assert size == 1
            result['constant_one_first_failure'] = size
        cases.append(result)
    return cases


# Parity test for arbitrary rows. A name denotes one independent entry. Its
# multiplicity counts even when two occurrences are in a single row.
def parity(entries, fixed):
    cancelling = []
    for group in subsets(range(len(entries))):
        counts = Counter(key for i in group for key in entries[i])
        if group and all(n % 2 == 0 for n in counts.values()):
            cancelling.append(group)

    def predict(target):
        return next((len(g) for g in cancelling
                     if sum(target[i] ^ fixed[i] for i in g) % 2), None)

    return predict


def parity_case(rows, access):
    reached = sums(rows, [(k, BIT) for k in access], 2)
    entries = [[(part, project(r, k)) for part, k in enumerate(access)] for r in rows]
    predict = parity(entries, [0] * len(rows))
    return compare(product(BIT, repeat=len(rows)), reached, predict, (rows, access))


def correlated():
    # Three separate readers. Recheck all targets on every nonempty domain.
    cube = tuple(product(BIT, repeat=3))
    total = Counter()
    even = tuple(r for r in cube if sum(r) % 2 == 0)
    for rows in subsets(cube):
        if rows:
            result = parity_case(rows, [(0,), (1,), (2,)])
            total.update(result)
            if rows == even:
                even_result = result
    assert sum(total.values()) == 3 ** 8 - 1
    return dict(domains=255, outcomes=total, even_rows=even, even_outcomes=even_result)


def switches():
    rows = tuple(product(BIT, repeat=2))
    different = tuple(x ^ y for x, y in rows)
    both = tuple(x * y for x, y in rows)
    cases = {}
    # The late delivery is outside the tested commitment. Its value cannot
    # enter any table argument here. Access tuples name coordinates x=0, y=1.
    for name, access in (
            ('separate', [(0,), (1,)]),
            ('x_to_second', [(0,), (0, 1)]),
            ('third_blind', [(0,), (1,), ()]),
            ('x_to_third', [(0,), (1,), (0,)]),
            ('x_after_commitment', [(0,), (1,)]),
            ('joint', [(0, 1)])):
        outcomes = parity_case(rows, access)
        search = first_failure(sums(rows, [(k, BIT) for k in access], 2), 4)
        assert search(different) is None
        cases[name] = dict(access=access, outcomes=outcomes,
                           different='possible', both=search(both) or 'possible')
    return cases


def restrictions():
    # One tied entry, twice. Contrast two independently selectable entries.
    tied = {(a ^ a,) for a in BIT}
    free = {(a ^ b,) for a, b in product(BIT, repeat=2)}
    result = {}
    for name, actual, keys in [('tied', tied, ['a', 'a']), ('free', free, ['a', 'b'])]:
        result[name] = compare(product(BIT, repeat=1), actual, parity([keys], [0]), name)
    rows = tuple(product(BIT, repeat=2))
    fixed = {tuple(x ^ b[y] for x, y in rows) for b in product(BIT, repeat=2)}
    predict = parity([[y] for x, y in rows], [x for x, y in rows])
    result['first_fixed_to_x'] = compare(product(BIT, repeat=4), fixed, predict, 'fixed')
    # A separate joint constraint on the four table entries. The independent
    # parity test alone would allow x XOR y, which needs two high entries.
    constrained = {tuple(a[x] ^ b[y] for x, y in rows)
                   for a in product(BIT, repeat=2) for b in product(BIT, repeat=2)
                   if sum(a) + sum(b) <= 1}
    size = first_failure(constrained, 4)(tuple(x ^ y for x, y in rows))
    assert size == 2
    result['at_most_one_high_entry_different_first_failure'] = size
    return result


def partitions(n):
    """Unlabelled encoders. Add each record to an old class or start a new one."""
    if not n:
        yield ()
        return
    for blocks in partitions(n - 1):
        yield blocks + ((n - 1,),)
        for i, block in enumerate(blocks):
            yield blocks[:i] + (block + (n - 1,),) + blocks[i + 1:]


@cache
def block_tables(n):
    # For one q and one message, enumerate A's n settings and B's two.
    return {tuple((a ^ b[0], a ^ b[1]) for a in word)
            for word in product(BIT, repeat=n) for b in product(BIT, repeat=2)}


@cache
def encoders(n):
    return tuple(partitions(n))


@cache
def one_index(table):
    # Entries are pairs of target values at y = 0 and y = 1.
    direct = set()
    normalized = tuple((0, y1 ^ y0) for y0, y1 in table)
    for blocks in encoders(len(table)):
        works = all(project(table, block) in block_tables(len(block)) for block in blocks)
        predicted = all(len(set(project(normalized, block))) == 1 for block in blocks)
        assert works == predicted, (table, blocks, works, predicted)
        if works:
            direct.add(blocks)
    return direct, min(map(len, direct)), normalized


def required_messages(tables):
    # With q late the SAME encoder must work for each q. With q early its
    # partition may change, reusing the same message alphabet across indices.
    working, sizes, responses = zip(*(one_index(t) for t in tables))
    common = set.intersection(*working)
    early = max(sizes)
    late = min(map(len, common))
    assert early == max(len(set(r)) for r in responses), tables
    assert late == len(set(zip(*responses))), tables
    return early, late


def messages():
    # All binary functions of q, a two-bit x and a one-bit y.
    tables = tuple(product(tuple(product(BIT, repeat=2)), repeat=4))
    counts = Counter(required_messages(pair) for pair in product(tables, repeat=2))
    assert sum(counts.values()) == 2 ** 16
    cases = []
    for k, qs in ((2, (0, 1)), (3, (0, 1, 2)), (3, (0, 1))):
        records = tuple(product(BIT, repeat=k))
        assert len(set(encoders(len(records)))) == {2: 15, 3: 4140}[k]
        for use, f in [('different', int.__xor__), ('both', int.__mul__)]:
            queries = [tuple(tuple(f(x[q], y) for y in BIT) for x in records) for q in qs]
            early, late = required_messages(queries)
            assert (early, late) == ((1, 1) if use == 'different' else (2, 2 ** len(qs)))
            cases.append(dict(bits=k, indices=qs, use=use, partitions=len(encoders(len(records))),
                              index_before_signal=early, index_after_signal=late))
    distribution = [dict(index_before_signal=e, index_after_signal=l, targets=n)
                    for (e, l), n in sorted(counts.items())]
    return dict(all_two_bit_two_index_targets=distribution, examples=cases)


if __name__ == '__main__':
    print(json.dumps(dict(
        key=('Access lists start at contact 0. Outcomes count targets by smallest '
             'failing number of rows or possible. Message counts are alphabet sizes.'),
        binary_all_nonempty_access_families=binary_products(),
        product_of_three_bits=three_way_product(),
        cyclic_groups_one_switch_per_contact=other_products(),
        correlated_three_individual_switches=correlated(),
        commitments=switches(), table_constraints=restrictions(),
        messages=messages()), indent=2, sort_keys=True))

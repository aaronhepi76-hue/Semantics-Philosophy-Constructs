"""Exact preparations before any return, using only physical examiner outcomes.

Compare every pair of divisions on all records. Separately check that the short
trials in the paper supply a witness at the first separating budget in each
case. Check a single response table per proposed class on all its histories.
"""
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from worlds import arrangements, records, signals, table


PLACES = "ABCDEFGH"
PAIRS = ("AB", "CD", "EF", "GH")
SIZE = {r: sum(map(len, r)) for r in records()}
BUDGETS = range(9)
ORIGINS, VALUES = 0, 1


def divisions():
    """Check that exchanging both signal names never changes a response."""
    tables = {}
    names = set(signals())
    assert len(SIZE) == 7**4 and len(names) == 70
    for s in sorted(names):
        if s[0] == "1":
            continue
        other = s.translate(str.maketrans("01", "10"))
        assert other in names
        assert len(set(arrangements(s))) == 36
        rows = table(s)
        assert rows == table(other) and rows.keys() <= SIZE.keys()
        for record, (origins, values) in rows.items():
            assert len(origins) == SIZE[record] and all(origins)
            assert len(values) == 8 and set(values) <= {1, 2, 3}
            if not origins:
                assert values == (3,) * 8
                continue
            # Dropping the latest receipt must leave a feasible prefix and
            # cannot remove possibilities for the remaining observations.
            p = max(j for j, word in enumerate(record) if word)
            prefix = list(record)
            prefix[p] = prefix[p][:-1]
            earlier, hidden = rows[tuple(prefix)]
            assert all(a & b == a for a, b in zip(origins[:-1], earlier, strict=True))
            assert all(a & b == a for a, b in zip(values, hidden, strict=True))
        tables[s] = rows
    assert len(tables) == 35
    return tables


def trial(p, q=None):
    """Two zeros in pair p, optionally a lone zero in a different pair q."""
    return tuple("00" if j == p else "0" if j == q else "" for j in range(4))


DOUBLES = [trial(p) for p in range(4)]
DOUBLE_SINGLE = [trial(p, q) for p, q in permutations(range(4), 2)]


def predicted(s, field, conflict, budget):
    if budget < (2 if field == VALUES else 3):
        return "all"
    uniform = sum(s[i] == s[i+1] for i in range(0, 8, 2))
    assert uniform in (0, 2, 4)
    if uniform == 0 or (uniform == 4 and field == ORIGINS and not conflict):
        return "merged"
    return s


def first_difference(a, b, inputs):
    # Absence means there is no obligation. For a conflict job an impossible
    # input instead has an explicit, comparable answer of None. The default
    # is beyond every budget in this study.
    return min((SIZE[r] for r in inputs if r in a and r in b and a[r] != b[r]),
               default=BUDGETS.stop)


def check_job(tables, field, conflict, partitions):
    replies = {s: {r: row[field] for r, row in data.items()} for s, data in tables.items()}
    if conflict:
        for answers in replies.values():
            for r in SIZE:
                answers.setdefault(r, None)
    short = DOUBLES if field == VALUES else DOUBLE_SINGLE
    earliest = {}
    for a, b in combinations(replies, 2):
        cost = first_difference(replies[a], replies[b], SIZE)
        assert cost == first_difference(replies[a], replies[b], short), (a, b, cost)
        earliest[a, b] = cost
    assert len(earliest) == 595

    required, separated = [], []
    for budget in BUDGETS:
        labels = {s: predicted(s, field, conflict, budget) for s in replies}
        # Test the entire relation, without assuming that agreement on common
        # inputs is transitive. Every two distinct classes need a separation
        # between every pair of members, one taken from each.
        for (a, b), cost in earliest.items():
            assert (labels[a] != labels[b]) == (cost <= budget), (budget, a, b, cost)
        classes = {}
        for s, label in labels.items():
            classes.setdefault(label, []).append(s)
        for group in classes.values():
            shared = {}
            for s in group:
                for r, answer in replies[s].items():
                    if SIZE[r] <= budget:
                        assert shared.setdefault(r, answer) == answer, (group, r)
        n = len(classes)
        groups = [" ".join(group) for group in classes.values()]
        assert partitions.setdefault(n, groups) == groups
        required.append(n)
        separated.append(sum(cost <= budget for cost in earliest.values()))
    threshold = 2 if field == VALUES else 3
    count = 25 if field == ORIGINS and not conflict else 28
    assert required == [1 if b < threshold else count for b in BUDGETS]
    return dict(preparations=required, pairs_separated=separated)


def adjacent(tables):
    """Second physical enumeration. Derive all adjacent pairs from the clock.

    Try every four-place zero set and both true orders of delivery of two
    zeros. Only the delay, hidden totals and true deliveries filter worlds.
    """
    ticks = range(0, 16, 2)
    slots = {}
    for t in range(15, 33):
        eligible = tuple(i for i, early in enumerate(ticks) if 15 <= t - early <= 18)
        if len(eligible) == 2:
            slots.setdefault(eligible, []).append(t)
    assert slots == {(i, i+1): [17+2*i, 18+2*i] for i in range(7)}
    responses = {}
    deliveries = 0
    for s, rows in tables.items():
        zeros = [z for z in combinations(range(8), 4) if sum(s[i] == "0" for i in z) == 2]
        assert len(zeros) == 36
        responses[s] = []
        for pair in slots:
            worlds = [(z, a, b) for z in zeros for a, b in product(pair, repeat=2)
                      if a != b and a in z and b in z]
            deliveries += len(worlds)
            assert {(a, b) for _, a, b in worlds} == {pair, pair[::-1]}
            values = tuple(sum({1 << (i not in z) for z, _, _ in worlds}) for i in range(8))
            responses[s].append(values)
            i, j = pair
            if i % 2 == 0:
                both = (1 << i) | (1 << j)
                assert rows[trial(i//2)] == ((both, both), values)
    for a, b in combinations(responses, 2):
        assert responses[a] != responses[b], (a, b)
    return responses, dict(ticks={PLACES[i:i+2]: t for (i, _), t in slots.items()},
                           divisions=len(tables), true_deliveries=deliveries, pairs_separated=595,
                           preparations=35, both_orders_in_every_trial=True)


def spell(values):
    return "".join("-01?"[v] for v in values)


def single(row, p, q):
    if row is None:
        return "!"
    origins = list(row[ORIGINS])
    lone = origins.pop(0 if q < p else 2)
    assert origins == [3 << (2*p)] * 2
    assert lone and lone & (3 << (2*q)) == lone
    return "".join(c for i, c in enumerate(PLACES) if lone & (1 << i))


def witnesses(tables, expanded):
    """Each column is one common input. Each row is one division."""
    orders = list(permutations(range(4), 2))
    rows = {}
    for s, data in tables.items():
        rows[s] = dict(
            values=" ".join(spell(data[r][VALUES]) for r in DOUBLES),
            lone_origin=" ".join(single(data.get(trial(p, q)), p, q) for p, q in orders),
            adjacent_values=" ".join(map(spell, expanded[s])))
    return dict(
        key=["The signal at A is named 0. Each column uses only the indicated pairs.",
             "? permits either bit. ! is conflict and is ignored on compatible jobs.",
             "For values and adjacent_values the named pair gives 00. Read values from A to H.",
             "For lone_origin the first named pair gives 00 and the second gives 0.",
             "Where feasible, either order of the two senders of 00 is possible."],
        values=" ".join(PAIRS),
        lone_origin=" ".join(f"{PAIRS[p]}+{PAIRS[q]}" for p, q in orders),
        adjacent_values=" ".join(PLACES[i:i+2] for i in range(7)),
        by_division=rows)


def run():
    tables = divisions()
    partitions, jobs = {}, {}
    for field, title in ((VALUES, "values"), (ORIGINS, "origins")):
        for conflict in (False, True):
            name = title + ("_with_conflict" if conflict else "_compatible")
            jobs[name] = check_job(tables, field, conflict, partitions)
    expanded, clock = adjacent(tables)
    inputs = 2 * len(tables) * len(SIZE)
    feasible = 2 * sum(map(len, tables.values()))
    return dict(
        signal_names_checked=2*len(tables), divisions=len(tables),
        physical_histories=2*len(tables)*36*5**4,
        input_records=inputs, feasible_records=feasible, impossible_records=inputs-feasible,
        division_pairs=595,
        budgets=list(BUDGETS), jobs=jobs, classes_by_number=partitions,
        adjacent_pairs=clock, witnesses=witnesses(tables, expanded))


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(run(), indent=2))

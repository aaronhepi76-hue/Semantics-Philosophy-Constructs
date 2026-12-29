"""Independent finite checks against recipient.py. Run python3 -ISB forward.py.

States are masks, including 0. The reference procedure pushes states through
the supplied tables. It uses neither the compiler's regions nor its wiring to
decide which states belong together, which are reachable, or when to stop.
"""
from collections import Counter
from functools import cache, reduce
from itertools import product
import json
from operator import or_
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipient import compile_wires, maps


def check(condition, *case):
    if not condition:
        raise AssertionError(case)


@cache
def members(mask):
    return tuple(i for i in range(mask.bit_length()) if mask >> i & 1)


@cache
def forward(row, relation):
    """Union of successors. In a total map the entries are site numbers."""
    destinations = row if relation else tuple(1 << x for x in row)
    return tuple(reduce(or_, (destinations[i] for i in members(s)), 0)
                 for s in range(1 << len(row)))


@cache
def terminal(labels):
    def answer(s):
        outcomes = {labels[i] for i in members(s)}
        if not outcomes:
            return ("conflict",)
        if len(outcomes) == 1:
            return ("fixed", outcomes.pop())
        return ("open",)

    return tuple(answer(s) for s in range(1 << len(labels)))


def partition(values):
    """Number blocks by first member, so equality compares every membership."""
    numbers = {}
    return tuple(numbers.setdefault(x, len(numbers)) for x in values)


def refine(answers, steps):
    """Partition the whole domain at each depth, including the first repeat."""
    current = partition(answers)
    yield current
    while True:
        columns = [tuple(current[t] for t in step) for step in steps]
        finer = partition(zip(current, *columns))
        yield finer
        if finer == current:
            return
        current = finer


def compare(names, rows, labels=None, relation=False, through=0, check_from=None):
    """Check transfer, reporting and each actual update on every subset."""
    answers = terminal(names if labels is None else labels)
    steps = tuple(forward(row, relation) for row in rows)
    stages = list(refine(answers, steps))
    compile_tables = compile_wires if relation else maps
    wires = compile_tables(names, rows, labels)
    states = range(len(answers))
    readers = [wires.receive(wires.transmit(s)) for s in states]
    for s, reader in enumerate(readers):
        check(reader.answer() == answers[s], "terminal", rows, labels, s)
        for a, step in enumerate(steps):
            check(reader.advance(a) == readers[step[s]], "update", rows, labels, s, a)

    # The fixed partition repeats forever. Check even a later, redundant test.
    while len(stages) <= max(through, max(wires.lengths)):
        stages.append(stages[-1])
    for h, expected in enumerate(stages):
        got = partition(wires.signature(s, h) for s in states)
        check(got == expected, "bound", rows, labels, h, expected, got)
    got = partition(reader.bits for reader in readers)
    check(got == stages[-1], "unbounded", rows, labels, stages[-1], got)
    if check_from is not None:
        # Close the actual packets under commands separately from the masks.
        live = reachable(check_from, steps)
        todo = [readers[s] for s in check_from]
        seen = {r.bits for r in todo}
        while todo:
            reader = todo.pop()
            for a in range(len(steps)):
                target = reader.advance(a)
                if target.bits not in seen:
                    seen.add(target.bits)
                    todo.append(target)
        check(seen == {readers[s].bits for s in live}
              and len(seen) == count(stages[-1], live), "reachability", rows)
    return stages, steps


def count(blocks, states):
    return len({blocks[s] for s in states})


def reachable(starts, steps):
    seen = set(starts)
    todo = list(seen)
    while todo:
        s = todo.pop()
        for step in steps:
            t = step[s]
            if t not in seen:
                seen.add(t)
                todo.append(t)
    return seen


def one_formula(row):
    """Count distinct nonsingleton blocks until a *transformation* repeats."""
    n = len(row)
    positions = tuple(range(n))
    seen, large, counts = set(), set(), []
    while positions not in seen:
        seen.add(positions)
        groups = {}
        for i, v in enumerate(positions):
            groups[v] = groups.get(v, 0) | (1 << i)
        large.update(s for s in groups.values() if s.bit_count() >= 2)
        counts.append(n + len(large) + (len(groups) > 1))
        positions = tuple(row[x] for x in positions)
    return counts


def one_maps(names, tables):
    n = len(names)
    starts = range(1, 1 << n)
    maxima = [0] * 6
    half = tuple(i // 2 for i in range(n))
    for row in tables:
        stages, _ = compare(names, (row,), through=4)
        actual = [count(blocks, starts) for blocks in stages]
        formula = one_formula(row)
        for h in range(max(len(actual), len(formula))):
            check(actual[min(h, len(actual)-1)] == formula[min(h, len(formula)-1)],
                  "one map", row, h, actual, formula)
        sample = actual[:5] + [actual[-1]]
        maxima = list(map(max, maxima, sample))
        if row == half:
            witness = sample
    expected = [2*n - (n+d-1)//d + (n > d) for d in (1, 2, 4, 8, 16)] + [2*n-1]
    check(maxima == witness == expected, "maxima", n, maxima, witness, expected)
    return {"tables": len(tables), "maxima_0_to_4_then_unbounded": maxima}


def pairs(names, tables):
    n = len(names)
    starts = range(1, 1 << n)
    three = range(1, 8)
    first = Counter()
    continuing = Counter()
    for rows in product(tables, repeat=2):
        stages, steps = compare(names, rows, check_from=three if n == 4 else None)
        for h, blocks in enumerate(stages):
            if count(blocks, starts) == len(starts):
                first[h] += 1
                break
        if n == 4 and count(stages[min(2, len(stages)-1)], three) == 7:
            live = reachable(three, steps)
            size = count(stages[-1], live)
            check(size >= 9, "continuing", rows, live, stages[-1])
            if not continuing or size < min(continuing):
                witness = rows
            continuing[size] += 1

    check(first and min(first) == (0 if n <= 2 else 3), "binary minimum", n, first)
    result = {"ordered_pairs": len(tables)**2, "first_full_depth": first,
              "never_full": len(tables)**2 - first.total()}
    if n == 4:
        check(continuing, "no qualifying pairs")
        result["continuing_classes_for_012_full_by_2"] = continuing
        result["minimum_continuing_witness"] = witness
    return result


def total_tables():
    result = {}
    for n in range(1, 5):
        names = tuple(map(str, range(n)))
        tables = tuple(product(range(n), repeat=n))
        result[n] = {**one_maps(names, tables), **pairs(names, tables)}
    return result


def restricted_controls():
    # A repeated restriction is not a fixed point on the whole domain.
    stages, _ = compare(("0", "1", "2", "q"), ((0, 3, 2, 0),))
    initial = range(1, 8)
    delayed = [count(c, initial) for c in stages[:3]]
    check(delayed == [4, 4, 5] and stages[1][3] == stages[1][7]
          and stages[2][3] != stages[2][7], "late split", stages)

    # One command allowed. State 3 means open in the four-state machine.
    names = ("0", "1", "q")
    stages, steps = compare(names, ((0, 1, 2), (2, 2, 0)))
    before = {1, 2, 3}
    after = {step[s] for s in before for step in steps}
    counts = [count(stages[1], before), count(stages[0], after)]

    def enlarge(s, h):
        return reduce(or_, (t for t, c in enumerate(stages[h]) if c == stages[h][s]))

    pooled = {enlarge(s, 1) for s in before} | {enlarge(s, 0) for s in after}
    check(enlarge(3, 1) == 3 and enlarge(steps[0][3], 0) == 7,
          "open state changes enlargement", stages)
    check(counts == [3, 4] and pooled == {1, 2, 3, 4, 7}, "depths", counts, pooled)
    machine = {1: (1, 4), 2: (2, 4), 3: (3, 4), 4: (4, 1)}
    answers = terminal(names)
    for s in before:
        for command, step in enumerate(steps):
            check(answers[machine[s][command]] == answers[step[s]], "reuse", s, command)
    return {"delayed_start_counts": delayed, "bounded_counts_by_depth": counts,
            "pooled_enlargements": len(pooled), "shared_states": len(machine)}


def relation_controls():
    two = tuple(product(range(4), repeat=2))
    for rows in product(two, repeat=2):
        stages, _ = compare(("0", "1"), rows, relation=True)
        check(len(set(stages[0])) == 4, "two sites", rows)
    names = ("0", "1", "2")
    identity = (1, 2, 4)
    # Every single three-site relation paired with identity, including the
    # two controls below. These are not every *pair* of three-site relations.
    for row in product(range(8), repeat=3):
        compare(names, (row, identity), relation=True)
    stages, steps = compare(names, ((1, 0, 3), identity), relation=True)
    replies = [terminal(names)[steps[0][s]] for s in (3, 5, 2)]
    check(replies == [("fixed", "0"), ("open",), ("conflict",)], "branch", replies)
    check(stages[0][3] == stages[0][5] and stages[1][3] != stages[1][5],
          "branch did not split", stages)
    other, _ = compare(names, ((0, 0, 6), identity), relation=True)
    check(other[-1][5] == other[-1][7], "false split", other)
    return {"ordered_pairs_two_sites": len(two)**2, "three_site_rows_with_identity": 8**3,
            "after_branch_on_01_02_1": replies, "alternative_02_and_012_equal": True}


def report_controls():
    cycle = []
    for n in range(1, 9):
        names = tuple(map(str, range(n)))
        rows = (tuple((i + 1) % n for i in range(n)),)
        starts = range(1, 1 << n)
        sites, _ = compare(names, rows)
        target, _ = compare(names, rows, ("yes",) + ("no",)*(n-1))
        counts = [count(blocks[-1], starts) for blocks in (sites, target)]
        check(counts == [n + (n >= 2), len(starts)], "rotation", n, counts)
        cycle.append(counts)

    joint = ("00", "01", "10", "11")
    labels = ("yes", "no", "no", "yes")
    identity = ((0, 1, 2, 3),)
    equal, _ = compare(joint, identity, labels)
    for coordinate in range(2):
        projection = tuple(site[coordinate] for site in joint)
        blocks, _ = compare(joint, identity, projection)
        lists = [{projection[i] for i in members(s)} for s in (9, 6)]
        check(lists[0] == lists[1] == {"0", "1"} and blocks[-1][9] == blocks[-1][6],
              "projection", coordinate, lists)
    answers = [terminal(labels)[s] for s in (9, 6)]
    check(equal[0][9] != equal[0][6] and answers == [("fixed", "yes"), ("fixed", "no")],
          "joint equality", answers)
    return {"cyclic_site_vs_target_counts_n1_to_8": cycle, "joint_equality": answers}


if __name__ == "__main__":
    results = {"total": total_tables(), "restricted": restricted_controls(),
               "relations": relation_controls(), "reports": report_controls()}
    print(json.dumps(results, sort_keys=True, separators=(",", ":")))

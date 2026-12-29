"""What earlier histories differ for a specified future demand? No optimisation."""
from collections import Counter
import csv
from itertools import product, combinations
from math import comb
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from activity import Shared, Continuing
from prepare import read, further
from apparatus import History


def alphabet():
    pairs = set()
    with (ROOT / "starts.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            h = History("01", "11", int(row["gap"]), "EL".index(row["source"]),
                        int(row["d"]), 4, 0)
            r, signals = read(h)
            assert signals == tuple(row[k] for k in ("immediate", "received", "sent"))
            ages = frozenset(e.age for e in r.entries)
            pairs.add(ages)
    return tuple(sorted(pairs, key=sorted))


def table_for(history, memory):
    table = Shared(memory)
    for row in history:
        table.add(4, row)
    return table


def holding(rows):
    return frozenset.intersection(*rows[-3:])


def count_records():
    pairs = alphabet()
    ages = sorted(frozenset.union(*pairs))
    print("Single-example sets", len(pairs), "ages", ages)
    assert (len(pairs), len(ages)) == (15, 9)
    current, summary, gate, must_add, mapped, reverse = {}, {}, set(), set(), {}, {}
    free_omissions = set()
    transitions = 0
    for triple in product(pairs, repeat=3):
        expected = holding(triple)
        current.setdefault(expected, set())
        table = table_for(triple, "runs")
        assert table.current(4) == table_for(triple, "three").current(4) == expected
        # Recovered from actual machine state. An absent item has run length zero.
        total, record = table.state[4]
        assert total == 3 and set(record) == triple[-1]
        state = tuple(record.get(a, 0) for a in ages)
        current[expected].add(state)
        summary.setdefault(state, triple)
        # Direct three-example computations only. Both zero and one further
        # example, and every possible two-example continuation, are allowed.
        one = tuple(triple[1] & triple[2] & a for a in pairs)
        two = tuple(triple[2] & a & b for a, b in product(pairs, repeat=2))
        pattern = (expected,) + one + two
        # Ensure exact correspondence in both directions, independently of counts.
        assert mapped.setdefault(state, pattern) == pattern
        assert reverse.setdefault(pattern, state) == state
        five = tuple(5 in admitted for admitted in pattern)
        gate.add(five)
        must_add.add(five[1:])
        free_omissions.add((expected, *(a & b for a, b in combinations(triple, 2))))
        # Check the whole next transition, including the internal run state,
        # against recomputation from the last three inputs. This checks closure.
        for row, answer in zip(pairs, one, strict=True):
            nxt = Shared("runs")
            nxt.state[4] = table.state[4]
            nxt.add(4, row)
            shifted = (*triple[1:], row)
            assert nxt.state == table_for(shifted, "runs").state
            assert nxt.current(4) == table_for(shifted, "three").current(4) == answer
            transitions += 1
    print("Warm triples", len(pairs)**3, "complete one-step transitions", transitions)
    print("Full current intersections", len(current))
    print("Current sets with more than one future pattern",
          sum(len(value) > 1 for value in current.values()))
    print("All ages, future and current", len(mapped))
    print("All ages, current and any one named omission", len(free_omissions))
    print("Five alone, current and future", len(gate))
    print("Five alone, only after another example", len(must_add))
    assert len(gate) == 4 and len(must_add) == 3
    assert len(summary) < 15*9 and len(current) == 23 and len(free_omissions) == 303
    # Actual shortest ordinary separations for every pair of summary records.
    distances = Counter()
    for left, right in combinations(summary, 2):
        different = next(i for i, (a, b) in enumerate(zip(mapped[left], mapped[right]))
                         if a != b)
        distance = 0 if not different else 1 if different <= len(pairs) else 2
        distances[distance] += 1
    print("Pairs first separated now, after one, after two",
          [distances[d] for d in range(3)])
    assert sum(distances.values()) == comb(len(summary), 2)
    print("Unreachable run combinations")
    for pair in pairs:
        lo, hi = sorted(pair)
        missing = []
        for x, y in product((1, 2, 3), repeat=2):
            state = tuple({lo: x, hi: y}.get(age, 0) for age in ages)
            if state not in summary:
                missing.append((x, y))
        if missing:
            print(lo, hi, missing)
    # Already used after A,B. All four lengths can be reached from that cut.
    a, b, c = (frozenset(values) for values in ((4, 5), (5, 6), (4, 6)))
    assert {a, b, c}.issubset(pairs)
    assert not holding((a, b, c))
    print("Drop A, B, C respectively", [sorted(x) for x in (b & c, a & c, a & b)])
    prefixes = [(a, b, c) + (a,)*i for i in range(4)]
    assert [table_for(h, "runs").state[4][1].get(5, 0) for h in prefixes] == [0, 1, 2, 3]
    print("From A,B,C and zero through three more A, now and next two A")
    for prefix in prefixes:
        print("".join("1" if 5 in holding(prefix + (a,)*d) else "-" for d in range(3)))
    # Same warm size, last pair and current intersection, same first use.
    # Both continuations use only A, B and C, reachable within the main gaps.
    for s, t in combinations(product((a, b, c), repeat=3), 2):
        if s[-1] != t[-1] or holding(s) != holding(t):
            continue
        if (5 in holding(s + (b,))) == (5 in holding(t + (b,))):
            continue
        print("Same last pair and intersection, add B")
        for triple in (s, t):
            print("AB+" + "".join({a:"A", b:"B", c:"C"}[x] for x in triple),
                  sorted(holding(triple)), "then", sorted(holding(triple + (b,))))
        break
    else:
        raise AssertionError("No such case")
    # Outside the warm count, verify the behaviour on short prefixes too.
    for n in (1, 2):
        for rows in product(pairs, repeat=n):
            assert table_for(rows, "three").current(4) == table_for(rows, "runs").current(4)
    print("Checked startup on", len(pairs) + len(pairs)**2, "nonempty short histories")


def assignments():
    print("Classes, destinations, assignments, addressed patterns, totals patterns")
    # Pulse duration can be 4, 5 or 6. A and B form the same singleton for each.
    for k, n in product((2, 3), range(1, 5)):
        pulses = tuple(range(4, 4 + k))
        addressed, amounts = set(), set()
        for order in product(pulses, repeat=n):
            rows = []
            for changed in pulses:
                rec = Continuing()
                for p in pulses:
                    for letter in "AB":
                        rec.example(read(further(p, letter))[0])
                for p in order:
                    target = History("00", "11", 1, 1, 5, p, 0)
                    assert rec.start(read(target)[0]) == ((1,), (1,), 5)
                rec.example(read(further(changed, "C"))[0])
                acts = rec.cycle()
                assert all(a.tick == 5 for a in acts)
                visible = tuple(int(bool(a.deposits)) for a in acts)
                assert visible == tuple(int(p != changed) for p in order)
                rows.append(visible)
            addressed.add(tuple(rows))
            amounts.add(tuple(map(sum, rows)))
        assert len(addressed) == k**n and len(amounts) == comb(k+n-1, n)
        print(k, n, k**n, len(addressed), len(amounts))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave checks on.")
    count_records()
    assignments()

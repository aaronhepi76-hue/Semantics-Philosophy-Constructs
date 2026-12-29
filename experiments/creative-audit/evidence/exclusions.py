"""K2. One named omission in a static family. No operation is attributed to Ada."""
import csv
from itertools import product, combinations
from pathlib import Path
import sys


def calculate(pairs):
    with (pairs / "starts.csv").open(encoding="utf8", newline="") as f:
        examples = set()
        for r in csv.DictReader(f):
            # Compute both ages using the outside schedule rather than the receiver's pulse.
            early = int(r["d"]) + (r["source"] == "L") * int(r["gap"])
            examples.add((early, early - int(r["gap"])))
    probes = sorted(examples)
    sets = [frozenset(s) for s in probes]
    ages = sorted(set().union(*sets))
    assert len(sets) == 15 and ages == list(range(1, 10))
    # Seeing the complete allowed links for each probe recovers exactly an allowed age set.
    read = {}
    for subset in product((False, True), repeat=9):
        allowed = frozenset(age for age, ok in zip(ages, subset) if ok)
        value = tuple((a in allowed, b in allowed) for a, b in probes)
        assert read.setdefault(value, allowed) == allowed
    demands = [set(), set(), set()]
    table, inverse = {}, {}
    for h in product(sets, repeat=3):
        notes = tuple(tuple(i for i, s in enumerate(h) if age not in s) for age in ages)
        short = tuple(x if len(x) < 2 else None for x in notes)
        answer = []
        for m in range(3):
            for omitted in combinations(range(3), m):
                left = [s for i, s in enumerate(h) if i not in omitted]
                allowed = frozenset.intersection(*left)
                answer.append(allowed)
                if m <= 1:
                    decoded = frozenset(a for a, x in zip(ages, short)
                                        if x == () or x == omitted)
                    assert decoded == allowed
            demand = tuple(answer)
            demands[m].add(demand)
            if m == 1:
                assert table.setdefault(short, demand) == demand
                assert inverse.setdefault(demand, short) == short
    sizes = [len(d) for d in demands]
    assert sizes[0] < sizes[1] == len(table) < sizes[2] == 15**3
    print("Whole sets of links identify all 512 candidate subsets of these nine ages.")
    print("Static triples from 15 different sets:", 15**3)
    print("Distinct answer patterns with up to zero, one, two specified omissions:", sizes)
    x = tuple(frozenset((a, a+3)) for a in (1, 2, 3))
    assert all(s in sets for s in x)
    for h in (x, x[::-1]):
        assert all(not (a & b) for a, b in combinations(h, 2))
        print("No link after any single omission. After omitting positions 1 and 2:", sorted(h[2]))
    print("One-exception record and exact recomputation have identical distinctions.")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run with assertions enabled and the path to the pairs directory.")
    calculate(Path(sys.argv[1]))

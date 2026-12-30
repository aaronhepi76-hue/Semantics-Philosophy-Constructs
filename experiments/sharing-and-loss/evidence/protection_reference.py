"""Compare fixed reports on all preparations through two forced frames.

The examiner supplies the preparations, common prefixes and fixed tests in
agenda/coexisting-uses/scope-prediction.md.  A signature lists the report
after each prefix.  Only the pulses during the test enter its report.
Different signatures exhibit an actual separating prefix.  Equal signatures
over a finite list alone could miss a later separation.

Compare the partitions from those reports with independently calculated
keys.  A split within one predicted class refutes sufficiency.  Classes
still merged when the search ends leave separation unverified.  No witness
walks, stored results or other implementations enter this calculation.
"""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
import json
from math import comb


class Field:
    """A state holds the upper triangle in sixths and the last pulse group."""

    def __init__(self, sites):
        assert sites in ("123", "1234")
        self.sites = sites
        self.edges = tuple(combinations(sites, 2))
        self.groups = tuple("".join(g) for n in range(len(sites) + 1)
                            for g in combinations(sites, n))
        self.add = {
            g: tuple(6 // (len(g) - 1) if i in g and j in g else 0
                     for i, j in self.edges)
            for g in self.groups
        }
        self.blank = (self.add[""], "")
        self.rows = {i: [(k, b if a == i else a) for k, (a, b) in enumerate(self.edges)
                         if i in (a, b)] for i in sites}

    def drive(self, table, cue, i):
        """Return 6 times (n - 1) times the drive, excluding self from cue."""
        row = self.rows[i]
        total = sum(table[k] for k, _ in row)
        return sum(total - len(row) * table[k] for k, j in row if j in cue)

    @cache
    def frame(self, state, high, middle=""):
        table, cue = state
        pulses = high + "".join(i for i in middle if self.drive(table, cue, i) > 0)
        group = "".join(sorted(pulses))
        return tuple(a + b for a, b in zip(table, self.add[group])), group

    def force(self, state, prefix):
        for group in prefix:
            state = self.frame(state, group)
        return state

    def histories(self):
        return [p for length in range(3) for p in product(self.groups, repeat=length)]

    @cache
    def transmit(self, state):
        cue = self.frame(state, "1")
        senders = self.frame(cue, "", self.sites[1:-1])
        return bool(self.frame(senders, "", self.sites[-1])[1])

    @cache
    def three_tests(self, state):
        # A transmission, an immediate response, and a comparison of two
        # responses at 1 under the two different singleton cues 2 and 3.
        immediate = bool(self.frame(state, "", "1")[1])
        first = self.frame(self.frame(state, "2"), "", "1")
        second = self.frame(self.frame(first, "3"), "", "1")
        return self.transmit(state), immediate, first[1] != second[1]


def same_partition(keys, signatures):
    return len(set(keys)) == len(set(zip(keys, signatures))) == len(set(signatures))


def equal_pairs(keys):
    return sum(comb(n, 2) for n in Counter(keys).values())


def three():
    field = Field("123")
    starts = tuple(field.force(field.blank, p) for p in field.histories())
    names = ("1_to_2_to_3", "immediate_1", "change_at_1_on_2_then_3")
    ordinary = []
    forced = [[] for _ in names]
    for table, cue in starts:
        normal = tuple(q - min(table) for q in table)
        positive = tuple(field.drive(table, cue, i) > 0 for i in field.sites)
        ordinary.append((normal, positive))

        # For transmission the two singleton drives determine all three
        # edges up to a common offset.  For each test at 1 only Q13 - Q12
        # matters after a nonempty forced prefix.  The immediate test also
        # needs the present bit for the empty prefix.  Thus matching keys
        # suffice at arbitrary forced lengths by common addition.
        q12, q13, _ = table
        forced[0].append(normal)
        forced[1].append((q13 - q12, positive[0]))
        forced[2].append(q13 - q12)

    reps = [ordinary.index(key) for key in dict.fromkeys(ordinary)]
    assert (len(starts), len(reps)) == (73, 13)
    # Checking nonconstancy on the starts alone failed for transmission.
    # It requires Q12 < Q23 < Q13, beyond two forced frames.
    assert not any(map(field.transmit, starts))
    # The same test gives silence on both starts before this prefix.
    contrast = (field.blank, field.frame(field.blank, "12"))
    assert not any(map(field.transmit, contrast))
    later = [field.force(s, ("23", "13", "13")) for s in contrast]
    assert list(map(field.transmit, later)) == [True, False]
    for column in zip(*(field.three_tests(s) for s in (*starts, *later))):
        assert set(column) == {False, True}

    # On 12,2 versus 12,3 the tables agree, hence no forced prefix can
    # distinguish transmission.  Give 3 high and 2 intermediate first.
    # The respective tables after the suffix have (Q12,Q23,Q13) equal
    # to (1,1,3) and (1,2,3), giving silence and a pulse.
    same_table = [field.force(field.blank, ("12", last)) for last in "23"]
    assert same_table[0][0] == same_table[1][0]
    probe = [field.frame(s, "3", "2") for s in same_table]
    suffix = ("23", "13", "13", "13")
    assert [field.transmit(field.force(s, suffix)) for s in probe] == [False, True]

    # Evaluate a common prefix on the entire list of preparations at once.
    # Equal vectors of exact states with equal remaining permission have
    # identical continuations.  Keep just their shortest occurrence.
    frontier = seen = {(False, starts)}
    force_only = [[0] * len(starts) for _ in names]
    at_most_one = [[0] * len(starts) for _ in names]
    counts = {name: {"forced": [], "at_most_one": []} for name in names}
    for depth in range(6):
        for used, states in frontier:
            columns = zip(*(field.three_tests(s) for s in states))
            for k, bits in enumerate(columns):
                records = (at_most_one[k],) if used else (at_most_one[k], force_only[k])
                for sig in records:
                    for j, bit in enumerate(bits):
                        sig[j] = 2 * sig[j] + bit
        for k, name in enumerate(names):
            for key, sigs in (("forced", force_only[k]), ("at_most_one", at_most_one[k])):
                counts[name][key].append(equal_pairs([sigs[j] for j in reps]))
        if depth == 5:
            break
        following = set()
        for used, states in frontier:
            for g in field.groups:
                following.add((used, tuple(field.frame(s, g) for s in states)))
            if not used:
                for high, middle in permutations(field.sites, 2):
                    following.add((True, tuple(field.frame(s, high, middle) for s in states)))
        frontier = following - seen
        seen = seen | frontier
    for keys, sigs in zip(forced, force_only):
        assert same_partition(keys, sigs)
    for sigs in at_most_one:
        assert same_partition(ordinary, sigs)

    return {"histories": len(starts), "ordinary_classes": len(reps),
            "class_pairs": comb(len(reps), 2), "prefix_lengths": list(range(depth + 1)),
            "unseparated_class_pairs_through_length": counts}


def four():
    field = Field("1234")
    histories = field.histories()
    starts = [field.force(field.blank, p) for p in histories]

    def coordinates(state):
        table, _ = state
        return tuple(field.drive(table, cue, site)
                     for site, cue in (("2", "1"), ("4", "2"), ("3", "1"), ("4", "3")))

    keys = [coordinates(s) for s in starts]
    population = Counter(keys)
    assert len(keys) == 273 and len(population) == 66
    assert population[0, 0, 0, 0] == 43
    assert Counter(population.values()) == {1: 10, 2: 45, 13: 10, 43: 1}
    for column in zip(*(coordinates(field.frame(field.blank, g)) for g in field.groups)):
        assert Counter(column) == {0: 10, -12: 1, 6: 3, -3: 2}
    pairs = comb(len(keys), 2)
    differences = [pairs - equal_pairs(column) for column in zip(*keys)]
    assert differences == [27846] * 4

    # Run every ordered prefix through length three on every history.  One
    # signature per history keeps all of the comparisons, including repeats.
    sig = [0] * len(starts)
    remaining = []
    for length in range(4):
        for p in product(field.groups, repeat=length):
            for j, s in enumerate(starts):
                sig[j] = 2 * sig[j] + field.transmit(field.force(s, p))
        assert len(set(zip(keys, sig))) == len(population)
        remaining.append(equal_pairs(sig) - equal_pairs(keys))
    assert same_partition(keys, sig)

    return {"histories": len(keys), "history_pairs": pairs, "tuples": len(population),
            "tuples_by_multiplicity": dict(Counter(population.values())),
            "equal_pairs": equal_pairs(keys),
            "equal_pair_checks_through_two": equal_pairs(keys) * len(histories),
            "disputed_by_coordinate": differences, "disputed_total": sum(differences),
            "prefix_lengths": list(range(length + 1)),
            "unseparated_unequal_history_pairs_through_length": remaining}


if __name__ == "__main__":
    print(json.dumps({"three": three(), "four": four()}, sort_keys=True, separators=(",", ":")))

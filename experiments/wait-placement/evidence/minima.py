"""Finite checks for the contact 6 transition. Run python3 -ISB minima.py.

Compare every unordered pair of distinct lists of the same length and product,
including the subset with the same multiset. Compute the intact and three
withheld histories directly. Test the separate threshold and suffix predictions
against these computations. A finite continuation tests the parity calculation.
The invariant after the first positive g is needed for an infinite conclusion.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json
from typing import NamedTuple


def factors(text):
    return tuple(map(F, text.split()))


ALPHABET = factors("1/5 1/4 3/10 1/3 10/21 1/2 2/3 3/4 10/11 1")
LONG = factors("1/5 3/10 10/11 1")
# After round N+1, reduce sufficiently to force all remaining crossings.
TAIL = factors("1/5 1 2/3")
EDGES = "AB AC AS BC BS CS".split()
PREP = "ABC SC A ?S S?AB".split()
FIRST = "C C?B C S?A BC AB A S?B SAB AC".split()
ORDINARY = "C C?B C S?A BC SAB A S?B SAB AC".split()
ROW = {i: [k for k, edge in enumerate(EDGES) if i in edge] for i in "ABCS"}
INDEX = {(i, j): k for k, (i, j) in enumerate(EDGES)}
INDEX.update({(j, i): k for (i, j), k in list(INDEX.items())})


def signed(q, i, sender):
    first, second, third = ROW[i]
    return q[first] + q[second] + q[third] - 3 * q[INDEX[i, sender]]


def contacts(q, unit, block, reached="AB"):
    """Each entry is in units of 1/(2*unit). All responding groups have size <=3."""
    q = list(q)
    prev = ""
    reads = []
    for contact in block:
        active, _, conditional = contact.partition("?")
        for i in conditional:
            source = prev.replace(i, "")
            assert len(source) == 1  # before any one-off withholding
            value = signed(q, i, source)
            if contact == "S?AB" and i not in reached:
                value = 0
            reads.append(value)
            if value > 0:
                active += i
        assert 1 <= len(active) <= 3
        if len(active) > 1:
            gain = 2 * unit // (len(active) - 1)
            for edge in combinations(active, 2):
                q[INDEX[edge]] += gain
        prev = active
    assert block == PREP or prev == "AC"
    return tuple(q), reads


def initial(reached):
    q, reads = contacts((0,) * 6, 1, PREP, reached)
    assert reads == [2, 2 * ("A" in reached), 2 * ("B" in reached)]
    q, reads = contacts(q, 1, FIRST)
    expected = {"AB": (-3, -3, 3, -2), "A": (-1, -4, 3, -3),
                "B": (-1, 2, -1, 1), "": (-1, -4, -1, -3)}
    assert (signed(q, "B", "C"), signed(q, "B", "A"),
            signed(q, "A", "C"), reads[2]) == expected[reached]
    assert all(reads) and q[-1] == 2
    return q


START = {s: initial(s) for s in ("AB", "A", "B", "")}
assert START["AB"] == (5, 3, 4, 5, 2, 2)


def trajectory(waits, reached):
    """Read the ordinary rounds 2 through N+4. Save the state before N+1."""
    q = START[reached]
    unit = 1
    word = []
    ties = 0
    for j, c in enumerate(waits + TAIL, 1):
        unit *= c.denominator
        before = tuple(v * c.numerator for v in q)
        if j == len(waits):
            table = tuple(F(v, 2 * unit) for v in before)
        q, reads = contacts(before, unit, ORDINARY)
        b, u, g = (value > 0 for value in reads)
        word.append((b, u, g))  # these are the only unforced pulses
        assert reads[0] and reads[1] and u == ("A" in reached)
        if g:
            assert 0 < abs(signed(q, "B", "C")) < 2 * unit
            assert signed(q, "B", "A") > 0
        ties += reads[2] == 0
    return table, tuple(word), ties


class Case(NamedTuple):
    multiset: tuple
    reductions: int
    pulse: tuple
    table: tuple
    sums: tuple
    R: int | None
    K: int | None
    phase: bool
    ties: tuple


def check(waits):
    n = len(waits)
    prefix = [F(1)]
    for c in waits + TAIL:
        prefix.append(prefix[-1] * c)
    total = prefix[n]
    suffix = [total / prefix[j] for j in range(1, n)]  # U2 through UN
    base = sum(suffix, F(0))
    result = {}
    for reached, start in START.items():
        table, pulse, ties = trajectory(waits, reached)
        if reached == "B":  # positive z already, so g is certain
            first = 1
            assert not ties
        else:
            cutoff = F(1, 3) if reached == "AB" else F(1, 4)
            first = next(j for j in range(1, len(prefix)) if prefix[j] < cutoff)
            assert ties == prefix[1:].count(cutoff)
        assert pulse == tuple((j > first and (j - first) % 2 == 1,
                               "A" in reached, j >= first)
                              for j in range(1, len(prefix)))
        silent = sum(suffix[:first - 1], F(0))
        extra = sum(suffix[first::2], F(0))
        gains = (base, base, (1 + ("A" in reached)) * base,
                 base + extra, 2 * base - silent, 0)
        assert table == tuple(total * v / 2 + inc for v, inc in zip(start, gains))
        result[reached] = (table, pulse, ties, first if first <= n else None,
                           (base, extra, silent))
    table, pulse, ti, R, sums = result["AB"]
    _, missed, tm, K, _ = result["A"]
    return Case(tuple(sorted(waits)), sum(c < 1 for c in waits), pulse, table,
                sums, R, K, missed[-1][0], (ti, tm))


def classify(left, right):
    same = left.pulse == right.pulse
    equal = left.table == right.table  # previous pulses AC in both
    opposite = left.phase != right.phase
    assert same == (left.R == right.R)
    assert equal == (left.sums == right.sums)
    assert (left.K is None) == (right.K is None)
    assert opposite == (left.K is not None and left.K % 2 != right.K % 2)
    labels = ["pairs"]
    if opposite:
        labels.append("opposite")
    if equal:
        labels.append("equal_state")
    if same:
        labels.append("same_pulses")
        if opposite:
            labels.append("same_pulses_opposite")
        if equal:
            labels.append("same_pulses_equal_state")
            lo, hi = sorted((left.reductions, right.reductions))
            if left.R is not None:
                assert lo > 1  # distinct lists, first intact g reached
            if opposite:
                assert len(left.multiset) >= 4 and lo >= 2 and hi >= 3
                labels.extend(("same_pulses_equal_state_opposite", f"reductions_{lo}_{hi}"))
                if left.R > 1:
                    labels.append("delayed_intact_opposite_at_reunion")
                if not any(left.ties + right.ties):
                    labels.append("tie_free_opposite_at_reunion")
    return labels


def enumerate_lists(alphabet, n):
    groups = defaultdict(list)
    ties = Counter()
    for waits in product(alphabet, repeat=n):
        case = check(waits)
        groups[case.table[-1]].append(case)  # CS equals the full product
        for role, count in zip(("intact", "missed"), case.ties):
            ties[role] += count > 0
    by_product, by_permutation = Counter(), Counter()
    for group in groups.values():
        for left, right in combinations(group, 2):
            labels = classify(left, right)
            by_product.update(labels)
            if left.multiset == right.multiset:
                by_permutation.update(labels)
    return dict(n=n, lists=len(alphabet) ** n, lists_with_ties=ties,
                equal_product=by_product, permutations=by_permutation)


def example(left, right, crossings, split, same_pulses=True):
    a, b = check(factors(left)), check(factors(right))
    assert a.table == b.table and (a.pulse == b.pulse) == same_pulses
    assert (a.K, b.K) == crossings and (a.phase != b.phase) == split
    classify(a, b)
    return dict(lists=[left, right], R=[a.R, b.R], K=crossings, opposite=split,
                same_intact_pulses=same_pulses,
                sums=a.sums, table=a.table, ties=[a.ties, b.ties])


def main():
    assert __debug__
    cases = {
        "strict": example("1/5 3/10 1/2 10/21", "3/10 1/5 10/21 1/2", (1, 2), True),
        "unity": example("1/5 3/10 1 10/11", "3/10 1/5 10/11 1", (1, 2), True),
        "two_vs_three": example("1/5 1 1 3/4", "3/10 2/3 3/4 1", (1, 2), True),
        "no_crossing": example("1 1/2 1", "2/3 1 3/4", (None, None), False),
        "different_earlier_pulses": example(
            "2/5 1 5/7 7/9 9/10 10/11 11/20", "4/5 1 1 1 5/34 17/20 1",
            (4, 5), True, same_pulses=False),
        "late": example("1 1 1 1 1 1 1/5 3/10 1 10/11",
                        "1 1 1 1 1 1 3/10 1/5 10/11 1", (7, 8), True),
    }
    assert cases["strict"]["sums"] == (F(11, 14), F(5, 21), 0)
    assert cases["two_vs_three"]["sums"] == (F(9, 4), F(3, 4), 0)
    assert cases["different_earlier_pulses"]["R"] == [3, 5]
    assert check(factors("1/3 1 3/4 1 1/2")).ties == (2, 2)
    print(json.dumps(dict(
        scope="Distinct unordered pairs. Permutations are included in equal_product. Missing counts are zero.",
        entries=EDGES, sums=["all", "b positive", "g silent"],
        ties=["intact", "only A reached"], tail_after_round_N_plus_1=TAIL,
        alphabet=ALPHABET, lengths=[enumerate_lists(ALPHABET, n) for n in range(1, 5)],
        long_alphabet=LONG, longer=enumerate_lists(LONG, 6), examples=cases,
    ), default=str, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

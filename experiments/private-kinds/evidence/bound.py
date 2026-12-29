"""Find two forced ranks with a true witness missing the whole kind at C.

Run with python3 -ISB bound.py. Every count of pairs treats the chosen
double mark of A and single mark of B as part of the input. Ranks refer to
the two appearances of that A mark in order. All indices printed are 1-based.

Each reported case gives C patterns by rank and the count profiles common to
both ranks. Its settings by rank are triples [B in joint names, C counts for
joint names including zeros, sorted counts for C-only kinds]. Joint names
start with those of A, then continue in order of first appearance in B.

Compare K = 1..7 under free private meanings, equal C multiplicities, and
equal multiplicities with fixed meanings across all three inlets. A reversal
below seven refutes the proposed loose minimum. A fixed reversal at seven
would improve on the known eight-event construction. The examiner's true
placements supply the omission and settings tests only. The receiver has
the cap and local order and equality, with no promise about omissions.
"""

from collections import defaultdict
from itertools import combinations, product
import json


def name(word):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in word)


def patterns(k):
    """All k-event partitions. Any shorter history admits missed padding."""
    if k == 0:
        yield ()
    else:
        for prefix in patterns(k - 1):
            for x in range(2 + max(prefix, default=-1)):
                yield prefix + (x,)


def subsets(positions):
    for size in range(len(positions) + 1):
        yield from combinations(positions, size)


def read(source, positions):
    return tuple(source[t] for t in positions)


def index(sources, k):
    """A bit is one source. Save every embedding, including other placements
    of a pattern after one fit has already been found.
    """
    places = []
    fits = defaultdict(int)
    fixed = defaultdict(lambda: [0] * k)
    proper = list(subsets(range(k)))[:-1]
    for number, source in enumerate(sources):
        bit = 1 << number
        at = defaultdict(list)
        for positions in proper:
            at[name(read(source, positions))].append(positions)
        places.append(at)
        for pattern, choices in at.items():
            fits[pattern] |= bit
            for j, events in enumerate(zip(*choices)):
                if len(set(events)) == 1:
                    fixed[pattern, j][events[0]] |= bit
    return places, fits, fixed


def coincide(left, right):
    # At fixed T the two placements vary independently. Both positions
    # must be constant, and those constants must agree. Any other fitting
    # T supplies a rival, including a possible absence or a different kind.
    mask = 0
    for a, b in zip(left, right):
        mask |= a & b
    return mask


def numbers(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def maximal(sources, places, fits, a, i, supporting, rivals):
    for n in numbers(supporting):
        source = sources[n]
        kind = source[places[n][a][0][i]]
        x = tuple(t for t, value in enumerate(source) if value != kind)
        # fits includes every placement of C in a rival, even one using
        # the target kind. If X fits, all subrecords of X fit there too.
        if not (fits[name(read(source, x))] & rivals):
            yield n, x


def descriptions(sources, places, fits, a, b, witnesses, rivals):
    """Return local counts, actual settings and successful local C patterns."""
    counts, settings, records = set(), set(), set()
    for n, x in witnesses:
        source = sources[n]
        for cpos in subsets(x):
            cword = read(source, cpos)
            c = name(cword)
            if fits[c] & rivals:
                continue
            records.add(c)
            counts.add(tuple(sorted(cword.count(v) for v in set(cword))))
            for apos, bpos in product(places[n][a], places[n][b]):
                # A and B share actual source names here. A C-only kind
                # need match just its count. A known kind may occur zero times.
                ab = read(source, apos + bpos)
                known = tuple(dict.fromkeys(ab))
                shared = tuple(cword.count(v) for v in known)
                fresh = tuple(sorted(cword.count(v) for v in set(cword) - set(ab)))
                settings.add((name(ab), shared, fresh))
    return counts, settings, records


def digits(pattern):
    return ''.join(map(str, pattern))


def check(k):
    sources = list(patterns(k))
    places, fits, fixed = index(sources, k)
    doubles = []
    singles = []
    for p in sorted(fits):
        for v in range(len(set(p))):
            where = tuple(i for i, x in enumerate(p) if x == v)
            if len(where) == 2:
                doubles.append((p, where))
            if len(where) == 1:
                singles.append((p, where[0]))
    both = equal = same_ab = unchanged = 0
    reversals = []
    for (a, (i, j)), (b, w) in product(doubles, singles):
        common = fits[a] & fits[b]
        support = [coincide(fixed[a, h], fixed[b, w]) for h in (i, j)]
        if not all(support):
            continue
        both += 1
        rivals = [common & ~mask for mask in support]
        witnesses = [list(maximal(sources, places, fits, a, h, mask, bad))
                     for h, mask, bad in zip((i, j), support, rivals)]
        if not all(witnesses):
            continue
        first, last = [descriptions(sources, places, fits, a, b, good, bad)
                       for good, bad in zip(witnesses, rivals)]
        assert first[2] and last[2] and first[2].isdisjoint(last[2])
        same_counts = first[0] & last[0]
        same_settings = first[1] & last[1]
        equal += bool(same_counts)
        same_ab += bool({x[0] for x in first[1]} & {x[0] for x in last[1]})
        unchanged += bool(same_settings)
        settings = [[(digits(ab[len(a):]), shared, fresh)
                     for ab, shared, fresh in sorted(part[1])]
                    for part in (first, last)]
        reversals.append(dict(A=digits(a), positions=[i + 1, j + 1], B=digits(b),
                              word=w + 1, C=[sorted(map(digits, part[2]))
                                             for part in (first, last)],
                              counts=sorted(same_counts), settings=settings))
    return dict(K=k, sources=len(sources), pairs=len(doubles) * len(singles),
                each_rank_forced_in_some_source=both, unrestricted=len(reversals),
                fixed_AB_without_C_count_test=same_ab,
                equal_counts=equal, fixed_equal_counts=unchanged, cases=reversals)


if __name__ == '__main__':
    print(json.dumps([check(k) for k in range(1, 8)], separators=(',', ':')))

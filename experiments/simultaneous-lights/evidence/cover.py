"""Count legal pairings from two binary pictures of a ring.

Run python3 -ISB cover.py > cover.json for all ordered pictures of sizes 7..11.
Bit i represents place i. In the joint mask bit n+i is the later visit to i.
"""

import json
from functools import lru_cache
from math import comb


@lru_cache(None)
def _cycles(n):
    # Walk forward one column while changing row. An even ring requires a
    # second walk starting in the opposite column parity of the first row.
    length = n if n % 2 == 0 else 2 * n
    cycles = []
    for start in range(2 * n // length):
        cycle = []
        for step in range(length):
            i = (start + step) % n
            vertex = 1 << (i + n * (step % 2))
            # The next edge joins columns 0 and 1 iff i == 0, on either row.
            cycle.append((vertex, int(i == 0)))
        cycles.append(tuple(cycle))
    return tuple(cycles)


def cover(n, a, b):
    """Return (number of matchings, sorted distinct unsigned 01 counts).

    Crossings are reported only for legal films ending with 0 and 1 lit.
    The empty film has one matching. Either direction of exchange is allowed.
    """
    if n < 3 or min(a, b) < 0 or (a | b) >> n:
        raise ValueError("expected a ring of at least three places and two n-bit masks")
    if a.bit_count() != b.bit_count():
        return 0, ()
    lit = a | (b << n)
    forced = 0
    ways = (0,)  # One crossing count per choice on intact cycles, with repeats.
    for cycle in _cycles(n):
        for cut, (vertex, _) in enumerate(cycle):
            if not lit & vertex:
                break
        else:
            # An intact cycle has two alternating edge sets. Keep multiplicity
            # even if both choices cross the gap the same number of times.
            sums = tuple(sum(x for _, x in cycle[p::2]) for p in (0, 1))
            ways = tuple(w + x for w in ways for x in sums)
            continue

        # Start after a missing vertex. Every lit run has a forced first pair.
        # The final vertex is dark, so it also catches an odd run at the end.
        pending = None
        for vertex, crossing in cycle[cut + 1:] + cycle[:cut + 1]:
            if not lit & vertex:
                if pending is not None:
                    return 0, ()
            elif pending is None:
                pending = crossing
            else:
                forced += pending
                pending = None
    counts = tuple(sorted({forced + w for w in ways})) if b & 3 == 3 else ()
    return len(ways), counts


def relations(crossings):
    """Distinct relations allowed by the unsigned counts, empty if untested."""
    return tuple(sorted({"agree" if x == 1 else "oppose" for x in crossings}))


def _cycle_totals(n, k):
    # Count size-k sets of nonadjacent edges, splitting on whether one named
    # edge is present. To count distinct pictures instead, the two perfect
    # matchings of an entire cycle give just one pair of pictures.
    length = n if n % 2 == 0 else 2 * n
    half = length // 2
    counts = [comb(length - j, j) + (comb(length - j - 1, j - 1) if j else 0)
              for j in range(half + 1)]

    def coefficient(values):
        if length == 2 * n:
            return values[k]
        return sum(values[i] * values[k - i]
                   for i in range(max(0, k - half), min(half, k) + 1))

    return coefficient(counts), coefficient(counts[:-1] + [1])


def _row(n, k):
    pictures = [a for a in range(1 << n) if a.bit_count() == k]
    equal = len(pictures) ** 2
    unequal = len(pictures) * ((1 << n) - len(pictures))
    multiplicities = {m: 0 for m in (0, 1, 2, 4)}
    eligible = [0] * 8
    by_relation = {"agree": 0, "oppose": 0, "agree+oppose": 0}
    for a in pictures:
        for b in pictures:
            m, xs = cover(n, a, b)
            multiplicities[m] += 1
            if b & 3 == 3:
                assert bool(m) == bool(xs)
                eligible[sum(1 << x for x in xs)] += 1
                if m:
                    by_relation["+".join(relations(xs))] += 1
            else:
                assert not xs
    trajectories = sum(m * count for m, count in multiplicities.items())
    legal = equal - multiplicities[0]
    assert (trajectories, legal) == _cycle_totals(n, k)
    assert sum(eligible) == len(pictures) * (comb(n - 2, k - 2) if k >= 2 else 0)
    assert sum(eligible[1:]) == sum(by_relation.values())
    return dict(n=n, k=k, unequal=unequal, equal=equal, matchings=multiplicities,
                trajectories=trajectories, eligible_masks=eligible, relations=by_relation)


def summary():
    rows = [_row(n, k) for n in range(7, 12) for k in range(n + 1)]
    for n in range(7, 12):
        assert sum(row["equal"] + row["unequal"] for row in rows
                   if row["n"] == n) == 4 ** n
    return {
        "key": "k counts earlier lights. Unequal totals are rejected by counting. "
               "Matchings groups equal-total pairs by number of assignments. "
               "Trajectories counts assignments with multiplicity. "
               "Eligible masks count equal-total films ending with 01 lit, by array "
               "index. Index 0 means impossible. Bit x marks a possible unsigned "
               "crossing count x. Relations counts legal eligible films.",
        "rows": rows,
    }


if __name__ == "__main__":
    result = summary()
    print('{"key": ' + json.dumps(result["key"]) + ', "rows": [')
    print(",\n".join(json.dumps(row, sort_keys=True) for row in result["rows"]))
    print("]}")

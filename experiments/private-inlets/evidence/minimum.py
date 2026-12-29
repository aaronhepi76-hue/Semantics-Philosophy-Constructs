"""Private names, two target reports. Run with python3 -ISB minimum.py.

K is the event cap. Naming each new kind by its order of appearance makes
one source for every partition of K ordered events. Any shorter history pads
to K with missed events. At each source we keep every proper subsequence,
including empty. Different inlets can choose their placements independently.

The JSON uses one-based positions. ABC counts include the designated pair
on A and singleton on B. Arrays of length two are by target rank. Arrays of
length three count nested tests in order of 'levels'. ABCC counts ordered
pairs of canonical C patterns for each designated AB. For each successful
AB we display one pair of histories at its strongest level. The source
digits apply only within that history. The C marks are renamed for display.
"""

from collections import Counter
from itertools import combinations, permutations, product
from json import dumps
from math import comb


def words(length, prefix=(), kinds=0):
    if len(prefix) == length:
        yield prefix
    else:
        for x in range(kinds + 1):
            yield from words(length, prefix + (x,), max(kinds, x + 1))


def pattern(word):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in word)


def read(source, positions):
    return tuple(source[i] for i in positions)


def tables(k):
    sources = list(words(k))
    subsets = [p for n in range(k) for p in combinations(range(k), n)]
    placements, fits = [], {}
    for i, source in enumerate(sources):
        rows = {}
        for p in subsets:
            rows.setdefault(pattern(read(source, p)), []).append(p)
        placements.append(rows)
        for word in rows:
            fits[word] = fits.get(word, 0) | (1 << i)
    return sources, placements, fits


def members(mask):
    """A bit represents one source, irrespective of placement count."""
    while mask:
        bit = mask & -mask
        yield bit, bit.bit_length() - 1
        mask ^= bit


def unanimous(placements, joint, a, targets, b, index):
    """For each rank, find sources forcing it. Check all A and B positions."""
    good = [0, 0]
    tested = 0
    for bit, i in members(joint):
        rows = placements[i]
        partners = set()
        for pa, pb in product(rows[a], rows[b]):
            tested += 1
            t = pb[index]
            partners.add(pa.index(t) if t in pa else None)
        for rank, j in enumerate(targets):
            if partners == {j}:
                good[rank] |= bit
    return good, tested


def witnesses(sources, placements, admitted, a, j, b, c):
    """Enumerate every actual blind placement, including shorter C records."""
    for _, i in members(admitted):
        source, rows = sources[i], placements[i]
        for pa, pb, pc in product(rows[a], rows[b], rows[c]):
            if source[pa[j]] not in read(source, pc):
                yield source, pa, pb, pc


def setting(witness):
    """All A and B meanings jointly. Match C counts even on named zeros."""
    source, pa, pb, pc = witness
    ab = read(source, pa + pb)
    counts = Counter(read(source, pc))
    seen = tuple(counts.pop(x, 0) for x in dict.fromkeys(ab))
    fresh = tuple(sorted(counts.values()))
    return pattern(ab), seen, fresh


def can_align(first, second):
    """Direct check on actual placements, independent of the setting key.

    Try every permutation of C in the second witness. The pairs of kinds
    read side by side must give a bijection over all three inlets together.
    """
    source, a, b, c = first
    other, d, e, f = second
    if len(c) != len(f):
        return False
    left = read(source, a + b + c)
    right = read(other, d + e + f)
    size = len(set(left))
    if len(set(right)) != size:
        return False
    return any(len(set(zip(left, read(other, d + e + order)))) == size
               for order in permutations(f))


def digits(word):
    return ''.join(map(str, word))


def positions(row):
    return [i + 1 for i in row]


def show(witness, fixed):
    source, pa, pb, pc = witness
    third = read(source, pc)
    # Match local counts. If fixing meanings, break ties using A,B joint
    # order followed by new kinds in order of appearance on C.
    order = dict.fromkeys(read(source, pa + pb) + third if fixed else third)
    keys = sorted((x for x in order if x in third), key=third.count)
    return dict(source=digits(source), A=positions(pa), B=positions(pb),
                C=positions(pc), marks=digits(keys.index(x) for x in third))


def search(k):
    sources, placements, fits = tables(k)
    local = sorted(fits, key=lambda w: (len(w), w))
    left = [(a, (i, j)) for a in local
            for i, j in combinations(range(len(a)), 2)
            if a[i] == a[j] and a.count(a[i]) == 2]
    right = [(b, i) for b in local for i, x in enumerate(b) if b.count(x) == 1]
    profiles = {c: sorted(Counter(c).values()) for c in local}
    feasible = tested = 0
    forced, blind, actual = [0, 0], [0, 0], [0, 0]
    pairs, records, histories = [0] * 3, [0] * 3, [0] * 3
    examples = []
    for (a, targets), (b, index) in product(left, right):
        joint = fits[a] & fits[b]
        if not joint:
            continue
        feasible += 1
        good, count = unanimous(placements, joint, a, targets, b, index)
        tested += count
        hits = [{}, {}]
        for rank, j in enumerate(targets):
            if not good[rank]:
                continue
            rivals = joint ^ good[rank]
            for c, mask in fits.items():
                admitted = mask & good[rank]
                if not admitted or mask & rivals:
                    continue
                # C was unrestricted in the exclusion. Only now require
                # a witnessing placement omitting the whole target kind.
                forced[rank] += 1
                rows = list(witnesses(sources, placements, admitted, a, j, b, c))
                if rows:
                    hits[rank][c] = rows
                    blind[rank] += 1
                    actual[rank] += len(rows)

        strongest = -1
        for c, d in product(*hits):
            same_counts = profiles[c] == profiles[d]
            best = -1
            for one, two in product(hits[0][c], hits[1][d]):
                fixed = setting(one) == setting(two)
                assert fixed == can_align(one, two)
                assert not fixed or same_counts
                level = 2 if fixed else int(same_counts)
                for n in range(level + 1):
                    histories[n] += 1
                best = max(best, level)
                if level > strongest:
                    strongest = level
                    selected = one, two
            for n in range(best + 1):
                records[n] += 1
        if strongest >= 0:
            for n in range(strongest + 1):
                pairs[n] += 1
            examples.append(dict(A=digits(a), targets=positions(targets),
                                 B=digits(b), word=index + 1, level=strongest,
                                 histories=[show(w, strongest == 2) for w in selected]))

    total = sum(len(rows) for row in placements for rows in row.values())
    return dict(K=k, sources=len(sources), placements=total, patterns=len(fits),
                A=len(left), B=len(right), feasible_AB=feasible,
                AB_placements=tested, forced_ABC=forced, blind_ABC=blind,
                blind_placements=actual, successful_AB=pairs,
                successful_ABCC=records, paired_placements=histories,
                examples=examples)


def main():
    bells = [1]
    results = []
    for k in range(1, 8):
        # Choose which i events lie outside the first event's block.
        bells.append(sum(comb(k - 1, i) * bells[i] for i in range(k)))
        result = search(k)
        assert result['sources'] == bells[k]
        assert result['patterns'] == sum(bells[:-1])
        assert result['placements'] == bells[k] * (2 ** k - 1)
        assert result['A'] == sum(comb(i, 2) * bells[i - 2] for i in range(2, k))
        assert result['B'] == sum(i * bells[i - 1] for i in range(1, k))
        results.append(result)
    print(dumps(dict(levels=['arbitrary', 'equal_counts', 'equal_counts_fixed_settings'],
                     results=results), separators=(',', ':')))


if __name__ == '__main__':
    main()

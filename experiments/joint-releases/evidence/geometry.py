"""Replay with python3 -ISB geometry.py. No input files or third-party modules.

Compare every placement of the eight isolated lights with actual endpoint
coverage, under the grant that compatible paths can all occur together.
The proposed bounds would fail here if two films with one record and one
description differed on a family, or if too few descriptions could be
distinguished by simultaneous demands on distinct sources. Independently
relax visible obligations to challenge the global upper bound at k=2.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
import json
from math import comb


D = dict(R=(0, 0), N=(0, -1), S=(0, 1), E=(1, 0), W=(-1, 0),
         NE=(1, -1), NW=(-1, -1), SE=(1, 1), SW=(-1, 1))
SIDES = ("N", "S", "E", "W")
CORNERS = ("NE", "NW", "SE", "SW")
TYPES = SIDES + CORNERS
F = frozenset


def subsets(xs):
    xs = sorted(xs)
    for n in range(len(xs) + 1):
        yield from map(F, combinations(xs, n))


# A palette is an allowance, padded to exactly k. Different palettes are
# neither different histories nor necessarily different observable answers.
PALETTES = {k: list(map(F, combinations(D, k))) for k in range(1, 10)}


def mask(k, accepts):
    return sum(1 << i for i, allowed in enumerate(PALETTES[k]) if accepts(allowed))


@cache
def containing(k, required):
    return mask(k, required.issubset)


@cache
def hitting(k, options):
    return mask(k, lambda allowed: not allowed.isdisjoint(options))


def inside(size, p):
    return 0 <= p[0] < size[0] and 0 <= p[1] < size[1]


def step(p, d, sign=1):
    return (p[0] + sign * D[d][0], p[1] + sign * D[d][1])


def entries(size, q):
    return F(d for d in D if not inside(size, step(q, d, -1)))


def reduce_clauses(raw, k):
    if k >= 7:
        return F()
    sides = raw.intersection(SIDES)
    if k >= 5:
        return sides
    return sides.union(c for c in raw.intersection(CORNERS) if sides.isdisjoint(c))


@cache
def by_signs(k, clauses):
    return mask(k, lambda a: all(any(s in d for s in c for d in a) for c in clauses))


def upper():
    # Per axis, first-only, last-only, both and neither exhaust all cases.
    # Lengths 1, 2, 3 realise every combination and every strip geometry.
    kinds = {}
    for size in product(range(1, 4), repeat=2):
        kinds[size] = {entries(size, q) for q in product(*map(range, size))} - {F()}
    ordinary = kinds[3, 3]
    assert ordinary == {F(d for d in D if set(c).intersection(d)) for c in TYPES}
    assert all(kinds[w, h] <= ordinary for w, h in product((2, 3), repeat=2))
    assert max(len(v) for size, v in kinds.items() if 1 in size) == 3

    def signatures(k, restrictions):
        result = {containing(k, F())}
        for clause in restrictions:
            result |= {x & hitting(k, clause) for x in result}
        return result

    counts, strips = {}, {}
    for k in range(2, 10):
        exact = signatures(k, ordinary)
        assert 0 not in exact
        for raw in subsets(TYPES):
            assert by_signs(k, raw) == by_signs(k, reduce_clauses(raw, k))
        assert exact == {by_signs(k, reduce_clauses(raw, k)) for raw in subsets(TYPES)}
        counts[k] = len(exact)
        strips[k] = max(len(signatures(k, v)) for size, v in kinds.items() if 1 in size)
    assert list(counts.values()) == [47, 47, 47, 16, 16, 1, 1, 1]

    # Fix M. Every v seen in M must be extendible, even if we ignore
    # visible obligations. With k=2 only pairs in V x V can add information
    # to M. Intersecting with the fixed base coverage mask or discarding
    # pairs that share their only source can only coarsen this projection.
    profiles = signatures(2, ordinary)
    hist = defaultdict(Counter)
    maximisers = []
    for V in subsets(D):
        pairs = mask(2, lambda p: p <= V)
        projections = {a & pairs for a in profiles
                       if all(a & containing(2, F([v])) for v in V)}
        n = len(projections)
        zeros = sum(any(D[d][i] == 0 for d in V) for i in range(2))
        assert 1 <= n <= (16, 43, 40)[zeros]
        if len(V) <= 1:
            assert n == 1
        hist[zeros][n] += 1
        if n == 43:
            maximisers.append(sorted(V))
    assert sum(sum(h.values()) for h in hist.values()) == 512
    assert sorted(maximisers) == sorted(sorted(d for d in D if D[d][i]) for i in range(2))
    # At k=1 a nonempty request must have one common velocity. Whenever
    # every path is in M their witnesses can be united with that velocity.
    counts_after_projection = dict(counts)
    counts_after_projection[2] = max(max(h) for h in hist.values())
    bounds = [1] + [max(counts_after_projection[k], strips[k]) for k in range(2, 10)]
    assert bounds == [1, 43, 47, 47, 16, 16, 1, 1, 1]
    return dict(ordinary_exterior_profiles=counts, max_strip_profiles=strips,
                k2_histogram_by_number_of_axes_with_a_supported_zero=dict(hist),
                k2_supports_at_43=maximisers, fixed_record_bound=bounds)


def physical(size, old, new, k):
    """Forward sweep from all measured and adjacent exterior positions.

    Give each lit observation its own bit. A palette works exactly when
    the union of its actual paths covers all bits. There is no use of
    corner signs, descriptions or proposed visible paths in this sweep.
    """
    bits = [{p: 1 << (2 * i + j) for i, p in enumerate(sorted(picture))}
            for j, picture in enumerate((old, new))]
    need = sum(bits[0].values()) + sum(bits[1].values())
    coverage = dict.fromkeys(D, 0)
    visible = set()
    for p in product(*(range(-1, n + 1) for n in size)):
        if inside(size, p) and p not in old:
            continue
        for d in D:
            q = step(p, d)
            if inside(size, q) and q not in new:
                continue
            coverage[d] |= bits[0].get(p, 0) | bits[1].get(q, 0)
            if p in old:
                visible.add((p, d))

    def covers(allowed):
        got = 0
        for d in allowed:
            got |= coverage[d]
        return got == need

    legal = mask(k, covers)
    assert legal
    M = F((p, d) for p, d in visible if legal & containing(k, F([d])))
    return M, legal


@cache
def base(size, k, M):
    old = F(p for p, d in M)
    new = F(step(p, d) for p, d in M if inside(size, step(p, d)))
    legal = containing(k, F())
    for p in old:
        legal &= hitting(k, F(d for d in D if (p, d) in M))
    for q in new:
        legal &= hitting(k, entries(size, q) | F(d for d in D if (step(q, d, -1), d) in M))
    return old, new, legal


# For a fixed M, all requests containing a path outside M fail. For the
# rest, the set of required velocities suffices. Count every family by
# its exact set, including repeats of one velocity on different sources.
@cache
def families(M):
    multiplicities = Counter({F(): 1})
    for p in sorted({p for p, d in M}):
        before = multiplicities.copy()       # omitting this source is legal
        for d in D:
            if (p, d) in M:
                for required, n in before.items():
                    multiplicities[required.union([d])] += n
    return multiplicities


def target(wire):
    return step(*wire)


def check_wires(M, wires, required, distinct_targets=False):
    assert set(wires) <= M
    assert len({p for p, d in wires}) == len(wires)
    assert F(d for p, d in wires) == required
    if distinct_targets:
        assert len({target(w) for w in wires}) == len(wires)


def compact_wires(size, M, required):
    # Four earlier lights cannot carry a single global six-wire list.
    # Seek distinct sources afresh. Prefer distinct targets, then few exits.
    options = [sorted(w for w in M if w[1] == d) for d in sorted(required)]
    candidates = (ws for ws in product(*options) if len({p for p, d in ws}) == len(ws))
    return min(candidates, default=None,
               key=lambda ws: (-len(set(map(target, ws))),
                               sum(not inside(size, target(w)) for w in ws)))


@cache
def witnesses(size, M, fixed):
    supported = F(d for p, d in M)
    if fixed:
        check_wires(M, tuple(w for w in fixed if w[1] in supported), supported, True)
    found = {}
    for required in subsets(supported):
        wires = (tuple(w for w in fixed if w[1] in required) if fixed
                 else compact_wires(size, M, required))
        if wires is not None:
            check_wires(M, wires, required, bool(fixed))
            assert len(wires) == len(required)
            if fixed:
                assert all(inside(size, target(w)) for w in wires)
            found[required] = wires
    assert found.keys() == families(M).keys()
    return found


def probes(name, k):
    if k == 2:
        directions = (["SE SW", "NE NW", "N SW", "N SE", "S SW", "S SE", "N NW", "N NE"]
                      if name == "compact" else
                      ["E SW", "E NW", "SW NW", "NE SE", "W SW", "E SE", "W NW", "E NE"])
        result = {c: F(v.split()) for c, v in zip(TYPES, directions, strict=True)}
    else:
        result = {}
        for c in SIDES:
            seed = ["R"] + [d for d in CORNERS if c not in d]
            extra = [d for d in D if c not in d and d not in seed]
            result[c] = F((seed + extra)[:k])
        if k < 5:
            for c in CORNERS:
                opposite = c.translate(str.maketrans("NSEW", "SNWE"))
                result[c] = F(["R", *opposite, opposite][:k])
    for c, selected in result.items():
        assert len(selected) == k
        assert {s for s in SIDES if not any(s in d for d in selected)} == set(c)
    return result


def show(wires):
    return [[p, d, target((p, d))] for p, d in wires]


def inspect_record(size, name, k, M, fixed, films, primary):
    demands = witnesses(size, M, fixed)
    mult = families(M)
    allowed = {a: containing(k, a) for a in demands}
    tables, totals = {}, {}
    by_description = defaultdict(set)
    for raw, legal in films.items():
        table = F(a for a, compatible in allowed.items() if legal & compatible)
        assert F() in table
        tables[raw] = table
        totals[raw] = sum(mult[a] for a in table)
        by_description[reduce_clauses(raw, k)].add(table)
    assert all(len(group) == 1 for group in by_description.values())
    distinct = len(set(tables.values()))
    assert distinct == len(by_description)
    out = dict(placements=len(films), singles=len(M),
               exits=sum(not inside(size, target(w)) for w in M),
               velocities=sorted({d for p, d in M}),
               representable_subsets_by_size=dict(Counter(map(len, demands))),
               families_using_singles=sum(mult.values()), full_tables=distinct)
    if not primary:
        assert k == 2 and distinct == 4 and set(out["velocities"]) == set(CORNERS)
        return out

    assert distinct == (43 if k == 2 else 47 if k <= 4 else 16)
    tests = probes(name, k)
    for c, a in tests.items():
        check_wires(M, demands[a], a, True)
        assert sum(not inside(size, target(w)) for w in demands[a]) == (
            1 if name == "compact" and c in CORNERS else 0)
    canonical = set(by_description)
    assert canonical <= films.keys()
    for raw, table in tables.items():
        missing = {c for c, a in tests.items() if a not in table}
        assert missing == {c for c in tests if c in raw or not raw.isdisjoint(c)}
        assert reduce_clauses(missing, k) == reduce_clauses(raw, k)
    answers = {r: tuple(a in tables[r] for a in tests.values()) for r in canonical}
    assert len(set(answers.values())) == distinct
    out.update(separated_pairs=comb(distinct, 2),
               separating_probes={c: show(demands[a]) for c, a in tests.items()})

    if name == "compact":
        # A stronger restriction than the question imposes. With exits
        # disallowed the compact corner probes need a common destination.
        local = F(w for w in M if inside(size, target(w)))
        internal = witnesses(size, local, ())
        injective = F(a for a, ws in internal.items() if len(set(map(target, ws))) == len(ws))
        assert all((tests[c] in injective) == (c in SIDES) for c in tests)
        ordinary_count = len({t.intersection(internal) for t in tables.values()})
        restricted_count = len({t & injective for t in tables.values()})
        assert (ordinary_count, restricted_count) == (43, 12)
        out.update(full_tables_no_exits=ordinary_count,
                   full_tables_no_exits_and_distinct_destinations=restricted_count)

    # Equal counts do not force equality of full answers. Conversely a
    # redundant corner can change a picture without changing any answer.
    n, s = F("N"), F("S")
    assert totals[n] == totals[s] and tables[n] != tables[s]
    assert tables[n] == tables[F(["N", "NE"])]
    assert (tables[F()] == tables[F(["NE"])]) == (k >= 5)
    assert all(F(["NE", "SW"]) in table for table in tables.values())
    v = {"compact": "N", "alternating": "E", "solid": "R"}[name]
    repeat = tuple(sorted(w for w in M if w[1] == v)[:2])
    assert len(repeat) == 2
    check_wires(M, repeat, F([v]), True)
    assert all(F([v]) in table for table in tables.values())
    out["equal_passing_family_count_N_or_S"] = totals[n]
    out["always_possible_repeated_velocity"] = show(repeat)

    if k == 2:
        bad = ((((3, 2), "NE"), ((3, 0), "SE")) if name == "compact" else
               (((0, 4), "NE"), ((4, 4), "NW")))
        vs = F(d for p, d in bad)
        check_wires(M, bad, vs)
        assert all(vs not in table for table in tables.values())
        old, new, _ = base(size, k, M)
        missed = sorted(q for q in new if all(inside(size, step(q, d, -1))
                                               and step(q, d, -1) not in old for d in vs))
        assert missed == ([(3, 1)] if name == "compact" else [(1, 4), (3, 4), (5, 4)])
        out.update(failed_base_probe=show(bad), unsupplied_base_lights=missed)
    return out


ALT = (((2, 3), "E"), ((4, 4), "W"), ((0, 4), "NE"), ((6, 4), "NW"),
       ((0, 3), "SE"), ((6, 3), "SW"))
SOLID = (((1, 4), "NW"), ((2, 4), "N"), ((3, 4), "NE"), ((1, 3), "SW"),
         ((2, 3), "S"), ((3, 3), "SE"), ((4, 3), "E"), ((6, 4), "W"), ((6, 3), "R"))


def trial(name, k):
    if name == "compact":
        size, fixed, forbidden = (7, 3), (), F("EW")
        old, new = F(product((3, 4), (0, 2))), F([(3, 1), (4, 1)])
        edge_x = 1
        expected = F(d for d in D if D[d][1])
    else:
        size, edge_x = (7, 7), 3
        if name == "alternating":
            fixed, forbidden = ALT, F("NS")
            old, new = (F(product(range(start, 7, 2), (3, 4))) for start in (0, 1))
            expected = F(d for d in D if D[d][0])
        else:
            fixed, forbidden = SOLID, None
            old = new = F(product(range(7), (3, 4)))
            expected = F(D)
    bottom = size[1] - 1
    sites = dict(N=(edge_x, bottom), S=(edge_x, 0), E=(0, 1), W=(6, 1),
                 NE=(0, bottom), NW=(6, bottom), SE=(0, 0), SW=(6, 0))
    for c, q in sites.items():
        assert entries(size, q) == F(d for d in D if set(c).intersection(d))
        assert not any(step(p, d) == q for p in old for d in D)
    groups = defaultdict(dict)
    for raw in subsets(TYPES):
        M, legal = physical(size, old, new.union(sites[c] for c in raw), k)
        x, y, backed = base(size, k, M)
        assert (x, y) == (old, new)
        assert legal == backed & by_signs(k, reduce_clauses(raw, k))
        assert (F(d for p, d in M) == expected) == (forbidden is None or not forbidden <= raw)
        groups[M][raw] = legal
    assert len(groups) == (2 if k == 2 else 1)
    return [inspect_record(size, name, k, M, fixed, films, F() in films)
            for M, films in groups.items()]


if __name__ == "__main__":
    results = dict(upper=upper(), compact=trial("compact", 2),
                   alternating=trial("alternating", 2),
                   solid={k: trial("solid", k) for k in range(3, 7)})
    print(json.dumps(results, sort_keys=True, separators=(",", ":")))

"""One square after X,M,Y. Run python3 -ISB contact.py >contact.json.

Prospective checks for 10985b5, agenda/video/{one-more-square,square-review,paths}.md.
Known: P and Q first three images and proposed mask pairs. Hold M,Y fixed
apart from moving the entire construction. Enumerate assignments, with overlap,
for every possible X. Compare the records formed by a second construction
before reading a single site at time 3 with what complete paths then allow.
Failures include a spurious contact, an omitted legal route, a wrong symmetry,
or earlier input reaching the mark route except through its record.
Expect naive row deletion and two-list routing to fail on the named movies.
Exchange and restore the records, compare a smaller switch and recomputation.
Move the entire test under all signed axis permutations and translations.

Grants: x right, y down, simultaneous cyclic 4x4, no occlusion, all nine
unit-box velocities including rest, one or two nonempty translating masks.
p,q and probe placement, transfer rule and (for the symmetry and bit switch)
restricted domain are supplied. Marks denote alternatives at q, not an owner.
The three-velocity control intentionally breaks the bound.
"""
from itertools import combinations, product
from collections import defaultdict, Counter
import json

P, Q, M, Y = 0x02af, 0x08af, 0x005f, 0x208f
p, q, z = (0, 0), (1, 0), (2, 2)
N, W, L, R, U, D = (1, -1), (-1, -1), (-1, 0), (1, 0), (0, -1), (-1, 1)
SITES = tuple((x, y) for y in range(4) for x in range(4))
V = tuple(product((-1, 0, 1), repeat=2))


def step(s, v, t=1):
    return ((s[0] + t*v[0]) % 4, (s[1] + t*v[1]) % 4)


def bit(s):
    return 1 << (4*s[1] + s[0])


def sites(mask):
    return tuple(s for s in SITES if mask & bit(s))


def direct(m, y):
    """Oracle: choose one or two actual masks, including all memberships."""
    lights = sites(m)
    # For each subset indexed by its membership at the six middle lights,
    # tabulate its X,M,Y images by moving the occupied positions.
    n = (1 << len(lights)) - 1
    shifts = {}
    for v in V:
        table = {0: (0, 0, 0)}
        for i, s in enumerate(lights):
            a, b, c = [bit(step(s, v, t)) for t in (-1, 0, 1)]
            for j in range(1 << i):
                x0, m0, y0 = table[j]
                table[j + (1 << i)] = x0 + a, m0 + b, y0 + c
        shifts[v] = table

    by_x = defaultdict(list)
    total = 0
    for v in V:
        x0, _, y0 = shifts[v][n]
        total += 1
        if y0 == y:
            by_x[x0].append(((v, m),))
    # A only, B only, or both. Require both velocities actually present.
    assignments = []
    for word in product((1, 2, 3), repeat=len(lights)):
        i, j = [sum(1 << k for k, a in enumerate(word) if a & b) for b in (1, 2)]
        if i and j:
            assignments.append((i, j))
    for u, v in combinations(V, 2):
        a, b = shifts[u], shifts[v]
        total += len(assignments)
        for i, j in assignments:
            xa, ma, ya = a[i]
            xb, mb, yb = b[j]
            if ya | yb == y:
                by_x[xa | xb].append(((u, ma), (v, mb)))
    assert total == 9 + 36*(3**6 - 2) == 26181
    return dict(sorted(by_x.items())), total


def at(h, s):
    return frozenset(v for v, mask in h if mask & bit(s))


def image(h, t):
    # Direct replay from the actual memberships. Time 1 is M.
    return sum(bit(pos) for pos in {step(s, v, t-1) for v, a in h for s in sites(a)})


def maximal(m, y, x=None, omit=None):
    """Receiver front end. A ray covers only observed lights or is dropped.
    For one support take all remaining rays simultaneously. If even those
    leave a hole no subset can repair it. An omitted ray stays absent.
    """
    views = {0: m, 1: y}
    if x is not None:
        views[-1] = x
    required = {(t, s) for t, a in views.items() for s in sites(a)}
    covers = {v: set() for v in V}
    rays = {v: set() for v in V}
    for s, v in product(sites(m), V):
        events = {(t, step(s, v, t)) for t in views}
        if events <= required and (s, v) != omit:
            rays[v].add((s, v))
            covers[v].update(events)
    for k in (1, 2):
        for support in combinations(V, k):
            if all(rays[v] for v in support) and set.union(*(covers[v] for v in support)) == required:
                yield set.union(*(rays[v] for v in support))


def decode(m, y, origin, probe):
    possible = {(s, v) for paths in maximal(m, y) for s, v in paths
                if step(s, v, 2) == probe}
    assert len(possible) == 1
    (s, v), = possible
    assert s == origin
    return v


def form(movie, a, b):
    """Time 2. Only the returned immutable relation reaches the main route."""
    x, m, y = movie
    rel = frozenset((v, w) for rays in maximal(m, y, x)
                    for s, v in rays if s == a for r, w in rays if r == b)
    # Both targets are lit. No pairs means a conflict before the new sample.
    return rel or None


def form_absence(movie, a, b, contact):
    """Optional second record for absence, formed at time 2 with the ray removed."""
    x, m, y = movie
    return frozenset(w for rays in maximal(m, y, x, omit=(a, contact))
                     for r, w in rays if r == b)


def row(rel, v):
    return frozenset(w for u, w in rel if u == v)


def lists(rel):
    return frozenset(u for u, _ in rel), frozenset(w for _, w in rel)


def edge(a, b):
    e, = (v for v in V if step(a, v) == b)
    return e


def reverse(v):
    return -v[0], -v[1]


def answer(rel, contact, light):
    """Time 3, supplied only for this M,Y and its rigid copies.
    With a nonempty contact row the opposite branch reverses the axial
    motions at q. If the row is empty, darkness removes nothing.
    """
    if rel is None:
        raise ValueError("No history matches the first three views")
    yes = row(rel, contact)
    if light:
        return yes
    return frozenset(map(reverse, yes)) if yes else lists(rel)[1]


def deletion(rel, contact):
    return frozenset(w for v, w in rel if v != contact)


def mark_routes(b, choices, packet, t):
    """Mark is independent of the earlier frames. Coincident sites merge."""
    return {step(b, w, t-1): packet for w in choices}


def transmit(rel, b, contact, light, packet, t):
    """The main route. No movie, masks, second record or trial label."""
    return mark_routes(b, answer(rel, contact, light), packet, t)


def transmit_extra(rel, absent, b, contact, light, packet, t):
    """The second receiver uses a separate absence record, without symmetry."""
    return mark_routes(b, row(rel, contact) if light else absent[contact], packet, t)


def compress(rel, contact, e):
    yes = row(rel, contact)
    assert yes in ({e}, {reverse(e)})
    return yes == {e}


def switch(one_bit, e, light):
    return {e if one_bit == light else reverse(e)}


def from_lists(two_lists, contact, light):
    vp, vq = two_lists
    possible = (contact in vp) if light else bool(vp - {contact})
    return vq if possible else frozenset()


def recompute(movie, a, b, contact, light, dummy):
    # This rival has a separate movie store and ignores the exchanged record.
    if light:
        return row(form(movie, a, b), contact)
    return form_absence(movie, a, b, contact)


def transform(swap, sx, sy, offset):
    """An independent map of the whole experiment, including probe and directions."""
    def vector(v):
        x, y = v[::-1] if swap else v
        return sx*x, sy*y

    def point(s):
        x, y = vector(s)
        return (offset[0] + x) % 4, (offset[1] + y) % 4

    def mask(m):
        return sum(bit(point(s)) for s in sites(m))

    def history(h):
        return tuple(sorted((vector(v), mask(m)) for v, m in h))

    return vector, point, mask, history


def reflection(h):
    """Internal involution in canonical coordinates. It changes memberships
    in M without changing the X or Y of a diagonal account.
    """
    return tuple(sorted(((-v[0], v[1]), sum(bit(step(s, R, 2)) for s in sites(m)))
                        for v, m in h))


def controls(groups):
    raw = {(s, v) for s, v in product(sites(M), V)
           if bit(step(s, v)) & Y and step(s, v, 2) == z}
    assert raw == {(p, N), (p, D)}
    assert decode(M, Y, p, z) == N
    # Distinct supports that could actually supply every light of M and Y.
    supports = {frozenset(v for v, _ in h) for group in groups.values() for h in group}
    assert supports == {frozenset((u, v)) for u in (N, W, U) for v in (L, R)}
    assert supports == {frozenset(v for s, v in rays) for rays in maximal(M, Y)}
    flipped = 0
    for x, group in groups.items():
        diagonal = bool(x & bit((3, 1)))
        for h in group:
            assert [image(h, t) for t in (0, 1, 2, 4)] == [x, M, Y, x]
            assert diagonal == (U not in dict(h))
            if not diagonal:
                assert x & 0x00f0 == 0x0020
                continue
            for (dx, dy), mask in h:
                for s, t in product(sites(mask), (-1, 1)):
                    assert step(s, (dx, dy), t) == step(step(s, R, 2), (-dx, dy), t)
            mate = reflection(h)
            assert reflection(mate) == h and mate in group and h != mate
            assert (N in at(h, p)) != (N in at(mate, p))
            for s in (q, (3, 0)):
                assert len(at(h, s)) == 1 and at(h, s) <= {L, R}
            assert at(mate, q) == set(map(reverse, at(h, q)))
            flipped += 1
    return dict(raw_paths=["N via 1,3", "down-left via 3,1"],
                viable_supports=sorted("".join(sorted(NAME[v] for v in h)) for h in supports),
                sole_source="N from p", diagonal_accounts=flipped, involution_pairs=flipped//2)


def broken_controls(groups, a, b, probe, contact, mask, vector):
    # square-review.md attached 28af to P. That mask belongs to the Q control.
    broken_cases = []
    for source, new_x in ((P, 0x22af), (Q, 0x28af)):
        dark, = (h for h in groups[mask(source)] if contact not in at(h, a))
        broken = dark + ((vector(D), bit(a)),)
        movie = tuple(map(mask, (new_x, M, Y)))
        assert tuple(image(broken, t) for t in (0, 1, 2)) == movie
        assert sample(broken, probe) and contact not in at(broken, a)
        assert movie[0] not in groups and not form(movie, a, b)
        broken_cases.append(broken)
    return broken_cases


NAME = {N: "N", W: "W", L: "L", R: "R", U: "U", D: "down-left"}


def describe(h):
    return {NAME[v]: f"{a:04x}" for v, a in h}


def letters(directions):
    return "".join(sorted(NAME[w] for w in directions))


def expected(group, a, b):
    return {(v, w) for h in group for v in at(h, a) for w in at(h, b)}


def gold(group, b):
    return {w for h in group for w in at(h, b)}


def sample(h, probe):
    # Only the examiner can see h. Only this one Boolean leaves the sensor.
    return any(step(s, v, 2) == probe for v, mask in h for s in sites(mask))


def endpoints(group, b, t):
    # Independent prediction from complete memberships, one step at a time.
    result = set()
    for h in group:
        for w in at(h, b):
            dest = b
            for _ in range(t-1):
                dest = step(dest, w)
            result.add(dest)
    return result


def canonical(groups):
    cases = {}
    totals = Counter()
    classes = defaultdict(list)
    for x, group in groups.items():
        rel = form((x, M, Y), p, q)
        assert rel == expected(group, p, q)
        yes, no = [answer(rel, N, light) for light in (True, False)]
        key = f"{x:04x}"
        classes[rel].append(key)
        cases[key] = dict(accounts=len(group),
                          pairs=sorted(NAME[v]+NAME[w] for v, w in rel),
                          light=letters(yes), dark=letters(no), deleted=letters(deletion(rel, N)))
        if x in (P, Q):
            lit, = (h for h in group if sample(h, z))
            extra, = deletion(rel, N) - no
            assert at(lit, p) == {extra, N} and at(lit, q) == {extra}
            cases[key].update(masks=[describe(h) for h in group],
                              lists=[letters(v) for v in lists(rel)],
                              spurious_dark_pair=NAME[extra]*2)
        totals["histories"] += len(group)
        totals["light_histories"] += sum(sample(h, z) for h in group)
        totals["middle_overlap_histories"] += sum(bool(h[0][1] & h[1][1]) for h in group)
        totals["overlap_at_p"] += sum(len(at(h, p)) > 1 for h in group)
        totals["overlap_at_q"] += sum(len(at(h, q)) > 1 for h in group)
        totals["X_permitting_light"] += bool(yes)
        totals["X_permitting_dark"] += bool(no)
        totals["ambiguous_light_answers"] += len(yes) > 1
        totals["ambiguous_dark_answers"] += len(no) > 1
    for xs in classes.values():
        assert len({cases[x]["dark"] for x in xs}) == 1
    failures = [key for key, info in cases.items() if info["dark"] != info["deleted"]]
    assert failures == ["02af", "08af"]
    totals.update(X=len(groups), relations=len(classes), deletion_errors=len(failures))
    return dict(totals=dict(totals), cases=cases, deletion_errors=failures,
                repeated_relations=[xs for xs in classes.values() if len(xs) > 1])


PACKETS = ("amber", "violet")


def check_named(movies, records, switches, a, b, contact, point, counts):
    """Exchange at fixed movie, frame, probe input and packet. Then restore."""
    e = edge(a, b)
    rp, rq = records[P], records[Q]
    assert rp != rq and lists(rp) == lists(rq)
    assert lists(rp) == ({contact, e, reverse(e)}, {e, reverse(e)})
    assert row(rp, contact) == {reverse(e)} and row(rq, contact) == {e}
    assert all(bit(point(s)) & movies[x][0] for x in (P, Q) for s in ((0, 0), (2, 0)))
    results = {}
    for x, other in ((P, Q), (Q, P)):
        retained, donor = records[x], records[other]
        before = switches[x]
        states = (retained, donor, retained)
        bits = (before, switches[other], before)
        assert bits[0] != bits[1]
        assert deletion(retained, contact) == {e, reverse(e)}
        branch = {}
        for light in (True, False):
            actual = answer(retained, contact, light)
            assert len(actual) == 1
            both = from_lists(lists(retained), contact, light)
            assert both == {e, reverse(e)}
            # Test recomputation on the original movie, with each dummy value.
            recomputed = [recompute(movies[x], a, b, contact, light, r) for r in states]
            assert recomputed == [actual]*3
            for packet in PACKETS:
                route = [transmit(r, b, contact, light, packet, 4) for r in states]
                bit_route = [mark_routes(b, switch(state, e, light), packet, 4) for state in bits]
                assert route == bit_route and route[0] == route[2] != route[1]
                assert all(len(d) == 1 and set(d.values()) == {packet} for d in route)
                assert mark_routes(b, both, packet, 4) == route[0] | route[1]
                assert [mark_routes(b, d, packet, 4) for d in recomputed] == [route[0]]*3
                assert all(transmit(r, b, contact, light, packet, 3) ==
                           {point((3, 0)): packet} for r in states)
                old, new, _ = [next(iter(d)) for d in route]
                counts["exchange_restore_trials"] += 1
                counts["time3_collisions"] += 1
                counts["time4_distinct_sites"] += (old != new)
                counts["time4_same_column"] += (old[0] == new[0])
            branch["light" if light else "dark"] = dict(
                time4_original_exchange_restore=[str(old), str(new), str(old)],
                dummy_recomputed=[str(old)]*3,
                lists_time4=list(map(str, sorted(mark_routes(b, both, packet, 4)))))
        results[f"{x:04x}"] = dict(edge_bit=int(before), **branch)
    return results


def run():
    original, total = direct(M, Y)
    # Check every first image as input, including all incompatible ones.
    accepted = {x for x in range(65536) if form((x, M, Y), p, q) is not None}
    assert accepted == set(original)
    report = dict(M="005f", Y="208f", sites_xy=dict(p=p, q=q, probe=z),
                  directions={name: d for d, name in NAME.items()},
                  direct_assignments=total, X_checked=65536, conflicts=65536-len(accepted),
                  geometry=controls(original))
    counts = Counter()
    for args in product((False, True), (1, -1), (1, -1), SITES):
        identity = args == (False, 1, 1, (0, 0))
        vector, point, mask, history = transform(*args)
        assert len(set(map(point, SITES))) == 16 and set(map(vector, V)) == set(V)
        for s, v, dt in product(SITES, V, range(-1, 4)):
            assert point(step(s, v, dt)) == step(point(s), vector(v), dt)
        a, b, probe = map(point, (p, q, z))
        m, y = map(mask, (M, Y))
        moved, n = (original, total) if identity else direct(m, y)
        assert {x: sorted(hs) for x, hs in moved.items()} == {
            mask(x): sorted(map(history, hs)) for x, hs in original.items()}
        counts["geometries_including_identity"] += 1
        counts["direct_assignments"] += n
        counts["histories"] += sum(map(len, moved.values()))

        # Preparation through time 2. No sample or payload is an input.
        contact = decode(m, y, a, probe)
        assert contact == vector(N)
        movies = {x: (mask(x), m, y) for x in original}
        records = {x: form(movie, a, b) for x, movie in movies.items()}
        switches = {x: compress(records[x], contact, edge(a, b)) for x in (P, Q)}
        extra = {x: {v: form_absence(movie, a, b, v) for v in V} for x, movie in movies.items()}
        for x, rel in records.items():
            absent = extra[x]
            group = moved[mask(x)]
            assert all(image(h, 4) == mask(x) for h in group)
            assert rel == expected(group, a, b)
            assert rel == {(vector(u), vector(w)) for u, w in expected(original[x], p, q)}
            for v in V:
                assert row(rel, v) == gold([h for h in group if v in at(h, a)], b)
                assert absent[v] == gold([h for h in group if v not in at(h, a)], b)
                counts["hypothetical_row_and_absence_checks"] += 1

            # Read exactly one square. Include impossible indications as empty sets.
            assert all(sample(h, probe) == (contact in at(h, a)) for h in group)
            for light in (True, False):
                branch = [h for h in group if sample(h, probe) == light]
                base = [h for h in original[x] if sample(h, z) == light]
                chosen = answer(rel, contact, light)
                assert chosen == gold(branch, b) == set(map(vector, gold(base, q)))
                assert chosen == (row(rel, contact) if light else absent[contact])
                if not light:
                    naive = deletion(rel, contact)
                    assert chosen <= naive and (naive != chosen) == (x in (P, Q))
                    counts["deletion_errors"] += naive != chosen
                counts["contact_branches"] += 1
                counts["empty_branches"] += not branch
                for t in (3, 4):
                    destinations = endpoints(branch, b, t)
                    assert destinations == set(map(point, endpoints(base, q, t)))
                    for packet in PACKETS:
                        out = transmit(rel, b, contact, light, packet, t)
                        assert out == transmit_extra(rel, absent, b, contact, light, packet, t)
                        assert out == {s: packet for s in destinations}
                        counts["payload_checks"] += 1
        pair = check_named(movies, records, switches, a, b, contact, point, counts)
        broken = broken_controls(moved, a, b, probe, contact, mask, vector)
        counts["false_positives_with_three"] += len(broken)
        if identity:
            report["geometry"]["broken_bound"] = [
                dict(from_X=f"{source:04x}", X=f"{image(h, 0):04x}", masks=describe(h),
                     light=sample(h, z), N_at_p=N in at(h, p), legal_with_two=False)
                for source, h in zip((P, Q), broken)]
            report["fixed"] = canonical(original)
            report.update(named=dict(marks=PACKETS, time3_both=(3, 0), time4_lights_both=True,
                                     trials=pair))
    assert counts["geometries_including_identity"] == 128
    assert counts["time3_collisions"] == counts["time4_distinct_sites"] == 128*2*2*len(PACKETS)
    assert counts["time4_same_column"]*2 == counts["time4_distinct_sites"]
    report["all_transforms"] = dict(counts)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    run()

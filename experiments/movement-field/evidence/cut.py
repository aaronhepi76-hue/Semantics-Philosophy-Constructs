"""Mathematical checks for cut.md and tighten.md at b449332.

Run with python3 -ISB cut.py. No field rules or trial output are imported.
Suffix means one directed edge legal after both prefixes. At the cut a
deterministic continuation sees only the complete state and the suffix.
"""

from collections import Counter, defaultdict
from itertools import permutations, product
import json


def adjacent(n, i, j):
    return abs(i - j) in (1, n - 1)


def sign(n, a, b):
    assert adjacent(n, a, b)
    return 1 if (b - a) % n == 1 else -1


def opposite(n, steps, films):
    legal = {e: {f for f in steps if e + f in films} for e in steps}
    pos, neg = (sorted(e for e in steps if sign(n, *e) == s) for s in (1, -1))
    hist = Counter()
    excluded = set()
    for e, g in product(pos, neg):
        common = legal[e] & legal[g]
        assert all(films[e + f] != films[g + f] for f in common)
        hist[len(common)] += 1
        if common:
            excluded.add((e, g))
    pairs = len(excluded)
    triples = sum(k * v for k, v in hist.items())
    assert pairs == {5: 15, 6: 30}.get(n, n * n)
    assert triples == 2 * n * (n - 3) ** 2
    assert (2, 3) in legal[0, 1] & legal[1, 0]
    if n >= 7:
        assert (5, 6) in legal[0, 1] & legal[4, 3]
    else:
        assert not legal[0, 1] & legal[4, 3]

    # Equivariant states only. A stabilizer's rotations have period r|n.
    # Exclude r=1: a fully rotation-invariant symmetric single-ring table
    # and pulse set with individually fixed helpers is also reflection-fixed.
    # With no reflection the orbit has size 2r. With a reflection it has
    # size r and identifies 01 with all j -> j-1 for one residue j mod r.
    banned = {g[0] for e, g in excluded if e == (0, 1)}
    possible = []
    for r in range(2, n + 1):
        if n % r == 0:
            possible.append(2 * r)
            if any(banned.isdisjoint(range(t, n, r)) for t in range(r)):
                possible.append(r)
    return dict(excluded_pairs=pairs, triples=triples,
                pairs_by_suffix_count=dict(sorted(hist.items()))), min(possible)


def one_marker(n, films):
    # An equivariant single marker is determined by its location for 0->1.
    success = []
    for offset in range(n):
        labels = defaultdict(set)
        for (a, b, c, d), agree in films.items():
            m = (a + offset * sign(n, a, b)) % n
            labels[m, c, d].add(agree)
        mixed = sum(len(values) > 1 for values in labels.values())
        if mixed == 0:
            success.append(offset)
        if offset == 2:
            ambiguous = mixed
    assert success == ([2, n - 1] if n <= 6 else [])
    assert ambiguous == 2 * n * max(0, n - 6)

    ties = wrong = 0
    for (a, b, c, d), agree in films.items():
        m = (b + sign(n, a, b)) % n
        dc, dd = (min(abs(i - m), n - abs(i - m)) for i in (c, d))
        if dc == dd:
            ties += 1
        elif (dc < dd) != agree:
            wrong += 1
    assert ties == 4 * n * (n % 2) * (n >= 7)
    assert wrong == 4 * n * max(0, n // 2 - 3)
    return dict(valid_offsets=success, offset2_mixed_keys=ambiguous,
                distance_ties=ties, distance_errors_excluding_ties=wrong)


def abstract(n, steps, floor):
    p = next(k for k in range(2, n + 1) if n % k == 0)

    def encode(a, b):
        marks = frozenset(range(a % p, n, p))
        edges = frozenset(frozenset((i, (i + sign(n, a, b)) % n)) for i in marks)
        return marks, edges

    states = set()
    sites_only, edges_only = defaultdict(set), defaultdict(set)
    for a, b in steps:
        marks, edges = encode(a, b)
        states.add((marks, edges))
        sites_only[marks].add(sign(n, a, b))
        edges_only[edges].add(sign(n, a, b))
        for edge in edges:
            i, = edge & marks
            j, = edge - marks
            assert sign(n, i, j) == sign(n, a, b)
        if p == 2:
            assert Counter(i for edge in edges for i in edge) == Counter(range(n))
        for t, s in product(range(n), (1, -1)):
            def move(i):
                return (t + s * i) % n
            moved = (frozenset(map(move, marks)),
                     frozenset(frozenset(map(move, e)) for e in edges))
            assert moved == encode(move(a), move(b))
    assert len(states) == 2 * p
    for projection in (sites_only, edges_only):
        assert len(projection) == p and all(v == {-1, 1} for v in projection.values())
    if p == 2:
        even, matching = encode(0, 1)
        odd, reverse = encode(1, 0)
        assert matching == reverse and not even & odd and even | odd == set(range(n))
    assert floor == (5 if n == 5 else len(states))
    return dict(p=p, encoded_states=len(states), orbit_lower_bound=floor)


def patterns(word="", used=0):
    # '-' is empty. New distinct nonempty groups get names in order of use.
    if len(word) == 4:
        yield word
        return
    for i in range(used + 2):
        yield from patterns(word + "-HBCD"[i], max(used, i))


def key(word, film):
    # Forced pictures, fixed companion groups of nonvisual sites, then clear.
    # Helper-helper increments are independent of the film. Each distinct
    # flashed row gets the normalized indicator of its group, or no change.
    return tuple(sorted((x, role) for role, x in zip(word, film) if role != "-"))


def connected(n, record):
    x, y = (i for i, role in record if role == "B")
    allowed = set(range(n)) - {i for i, role in record if role == "H"}
    reached = {x}
    todo = [x]
    while todo:
        v = todo.pop()
        for u in allowed - reached:
            if adjacent(n, u, v):
                todo.append(u)
                reached.add(u)
    return y in reached


OMISSIONS = [("0134", "2134"), ("1234", "1034"),
             ("0123", "0143"), ("0134", "0132")]
REVERSALS = [("0123", "1023"), ("0123", "0132")]


def companions(n, films):
    counts = Counter()
    passing = []
    for word in patterns():
        groups = defaultdict(list)
        for film in films:
            groups[key(word, film)].append(film)
        mixed = any(len({films[f] for f in fs}) > 1 for fs in groups.values())
        if "-" in word or word[0] == word[1] or word[2] == word[3]:
            assert mixed
            counts["empty" if "-" in word else "within_step"] += 1
            cases = [OMISSIONS[i] for i in range(4) if word[i] == "-"]
            cases += [REVERSALS[i] for i in (0, 1) if word[2*i] == word[2*i+1]]
            for pair in cases:
                f, g = (tuple(map(int, digits)) for digits in pair)
                assert films[f] and not films[g] and key(word, f) == key(word, g)
            continue
        assert not mixed
        passing.append(word)
        if word in ("HBBH", "HBHB"):
            counts["two_films_per_key"] += 1
            assert len(groups) == 2 * n * (n - 3)
            for record, fs in groups.items():
                f, g = fs
                if word == "HBBH":
                    assert g == f[::-1] and connected(n, record) == films[f] == films[g]
                else:
                    tags = [role for i, role in record]
                    alternating = all(tags[k] != tags[k-1] for k in range(4))
                    assert g == f[2:] + f[:2] and alternating == films[f] == films[g]
        else:
            counts["unique"] += 1
            assert len(groups) == len(films)
        if word == "HBCH":
            for a, b, c, d in films:
                swapped = (d, b, c, a)
                assert key(word, swapped) == key(word, (a, b, c, d))
                assert swapped not in films
        if word in ("HBCH", "HBBH"):
            counts[word + "_keys"] = len(groups)
    assert (counts["empty"], counts["within_step"], counts["two_films_per_key"],
            counts["unique"]) == (37, 8, 2, 5)
    return {w: counts[w] for w in ("HBCH_keys", "HBBH_keys")}, passing


def run():
    rings = []
    good = None
    for n in range(5, 13):
        steps = [e for e in permutations(range(n), 2) if adjacent(n, *e)]
        films = {e + f: sign(n, *e) == sign(n, *f) for e, f in product(steps, repeat=2)
                 if set(e).isdisjoint(f)}
        assert len(steps) == len({key("HB", e) for e in steps}) == 2 * n
        assert len(films) == 4 * n * (n - 3) == 2 * sum(films.values())
        suffix, floor = opposite(n, steps, films)
        roles, passing = companions(n, films)
        assert good is None or good == passing
        good = passing
        rings.append(dict(n=n, films=len(films), **suffix, **one_marker(n, films),
                          **abstract(n, steps, floor), **roles))
    return dict(
        opposite_pairs="One positive and one negative prefix. A shared directed suffix excludes equal states.",
        common_suffix_example="01 and 10 admit 23 at every size.",
        marker_example="01 and 43 both mark 2. Suffix 56 separates them for n>=7.",
        orbit="One symmetric ring, fixed helpers, pulses, equivariant cut. Abstract only.",
        parity="For even n, 01 and 10 have identical edge sets but mark even and odd sites respectively.",
        projections="Sites or edges alone each give p states, each state with both signs.",
        roles=dict(patterns=52, empty=37, nonempty_with_equal_step_ends=8,
                   passing=good, two_films_per_key=["HBHB", "HBBH"],
                   omission_witnesses=OMISSIONS, reversal_witnesses=REVERSALS),
        rings=rings)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

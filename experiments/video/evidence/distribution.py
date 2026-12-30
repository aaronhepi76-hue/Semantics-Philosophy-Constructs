"""All single contacts on selected four-by-four middle views.

The examiner assigns one or two velocities at every lit middle site, permits
overlap and steps the assignments forward and back. Compare every possible
X,Y thus obtained with the proposed case calculation from observed X,M,Y.
Test all X at the two fixed M,Y too, including illegal starts. One difference
in case viability, surviving source paths, conflict or destinations at any
mark site defeats agreement. Repeat on moved examples with moved targets.

The laws (at most two velocities, exact cyclic translation, positive union),
sampling, contact coding, mark operation and comparison are supplied. The
calculation has X,M,Y during preparation. Its later reader gets only per-case
T,F and mark paths. The examiner retains complete assignments. Agreement
would establish neither a required representation nor an origin for the rule.

The named films and the earlier assignment count for M=005f are known.
Before this test the prediction is that X=02ad and 0aad agree at z=(2,2)
and differ on light at z=(2,3). See agenda/video/contact-tests.md section 3
and which-next-contact.md at 50548d6. Run with python3 -ISB distribution.py.
"""

from collections import defaultdict
from itertools import combinations, product
import json


SITES = range(16)
VELOCITIES = range(9)
CASES = tuple(combinations(VELOCITIES, 2))
FIXED = {
    (0x005f, 0x208f): (0x02af, 0x08af, 0x012f, 0x0aaf, 0x02ad, 0x0aad),
    (0x0b03, 0xa0f0): (0x3020, 0x7020),
}
MIDDLES = (0, 1, 3, 0x000f, 0x8421, 0x9009, 0x0b03, 0x005f, 0x82a3, 0x00ff)
# One row for each possible mark site. The first 9 bits name contributing
# velocities, the next 16 name destinations at time 4. A separate bit keeps
# a viable but empty answer distinct from conflict, even with M=0.
POSSIBLE = 1 << (25 * 16)


def path_bits(q, v, d):
    return ((1 << v) | (1 << (9 + d))) << (25 * q)


def bits(mask, n=16):
    return [i for i in range(n) if mask & (1 << i)]


def directions(response, q):
    return bits(response >> (25 * q), 9)


def result(response, q):
    return [response == 0, bits(response >> (25 * q + 9))]


def hex4(mask):
    return f"{mask:04x}"


# Examiner. First step individual contributions to make complete images.
def translate_part(cells, v):
    dx, dy = v % 3 - 1, v // 3 - 1
    first = third = fourth = rows = 0
    for q in cells:
        x, y = (q % 4 - dx) % 4, (q // 4 - dy) % 4
        first |= 1 << (4*y + x)
        for t in (1, 2, 3, 4):
            x, y = (x + dx) % 4, (y + dy) % 4
            position = 4*y + x
            if t == 1:
                assert position == q
            elif t == 2:
                third |= 1 << position
            elif t == 3:
                fourth |= 1 << position
            else:
                rows |= path_bits(q, v, position)
    return first, third, fourth, rows


def films(m, select=None):
    """Group assignments by X,Y. A selection is applied only after generation."""
    histories = defaultdict(list)
    if not m:
        histories[0, 0].append((0, POSSIBLE, ()))
        return histories
    cells = bits(m)
    parts = [{} for v in VELOCITIES]
    for size in range(1, len(cells) + 1):
        for subset in combinations(cells, size):
            mask = sum(1 << q for q in subset)
            for v in VELOCITIES:
                parts[v][mask] = translate_part(subset, v)
    # Exactly one active velocity. Exclude empty parts in the two-velocity
    # enumeration so a singleton is never counted once for each unused mate.
    for v in VELOCITIES:
        x, y, z, rows = parts[v][m]
        if select is None or (x, y) in select:
            histories[x, y].append((z, POSSIBLE | rows, ((v, m),)))
    for choices in product((1, 2, 3), repeat=len(cells)):
        a = sum(1 << q for q, c in zip(cells, choices) if c & 1)
        b = sum(1 << q for q, c in zip(cells, choices) if c & 2)
        if not a or not b:
            continue
        for v, w in CASES:
            x1, y1, z1, r1 = parts[v][a]
            x2, y2, z2, r2 = parts[w][b]
            key = x1 | x2, y1 | y2
            if select is None or key in select:
                histories[key].append((z1 | z2, POSSIBLE | r1 | r2,
                                       ((v, a), (w, b))))
    return histories


def observed(assignments):
    """Silence, then 16 dark and 16 light readings, without the case rule."""
    responses = [0] * 33
    for z, rows, _ in assignments:
        responses[0] |= rows
        for i in SITES:
            responses[1 + i + 16 * ((z >> i) & 1)] |= rows
    return responses


def inside_cases(assignments):
    # A case lists allowed velocities. An assignment need not use both.
    groups = defaultdict(list)
    for history in assignments:
        active = tuple(v for v, _ in history[2])
        if len(active) == 2:
            groups[active].append(history)
        else:
            for case in CASES:
                if not active or active[0] in case:
                    groups[case].append(history)
    return groups


# Proposed calculation. Derive candidate paths directly from observations.
def at(q, v, dt):
    col = (q + dt * (v % 3 - 1)) & 3
    row = ((q >> 2) + dt * (v // 3 - 1)) & 3
    return 4 * row + col


def camera(m):
    return [[(q, 1 << at(q, v, -1), 1 << at(q, v, 1),
              at(q, v, 2), path_bits(q, v, at(q, v, 3))) for q in bits(m)]
            for v in VELOCITIES]


def prepare(x, m, y, wiring):
    coverage = []
    eligible = []
    for paths in wiring:
        available = []
        xx = mm = yy = 0
        for q, a, b, landing, marks in paths:
            if x & a and y & b:
                available.append((q, a, b, landing, marks))
                xx |= a
                mm |= 1 << q
                yy |= b
        coverage.append(xx | mm << 16 | yy << 32)
        eligible.append(available)

    need = x | m << 16 | y << 32
    cases = {}
    for v, w in CASES:
        if coverage[v] | coverage[w] != need:
            continue
        requirements = defaultdict(int)
        drops = [0] * 16
        rows = POSSIBLE
        possible = forced = 0
        for q, a, b, landing, marks in eligible[v] + eligible[w]:
            possible |= 1 << landing
            requirements[0, a] |= 1 << landing
            requirements[1, q] |= 1 << landing
            requirements[2, b] |= 1 << landing
            rows |= marks
            drops[landing] |= marks
        for options in requirements.values():
            if options.bit_count() == 1:
                forced |= options
        # Each q+3v is distinct for fixed q on this grid. Thus dropping a
        # path removes exactly its own destination in that row.
        cases[v, w] = possible, forced, rows, drops
    return cases


def read(case):
    possible, forced, rows, drops = case
    dark = [0 if forced & (1 << i) else rows & ~drops[i] for i in SITES]
    light = [rows if possible & (1 << i) else 0 for i in SITES]
    return [rows] + dark + light


def compare(x, m, y, wiring, assignments):
    expected = observed(assignments)
    groups = inside_cases(assignments)
    cases = prepare(x, m, y, wiring)
    assert cases.keys() == groups.keys(), (x, m, y, "cases")
    total = [0] * 33
    for h, record in cases.items():
        actual = read(record)
        direct = observed(groups[h])
        assert actual == direct, (x, m, y, h, actual, direct)
        # Check T and F themselves, before combining cases.
        assert record[0] == sum(1 << i for i in SITES if direct[17+i])
        assert record[1] == sum(1 << i for i in SITES if not direct[1+i])
        for k, rows in enumerate(actual):
            total[k] |= rows
    assert total == expected, (x, m, y, total, expected)
    return expected, len(cases)


def table_entry(responses):
    return {"silence": result(responses[0], 1),
            "dark": [result(r, 1) for r in responses[1:17]],
            "light": [result(r, 1) for r in responses[17:]]}


def aperture(assignments, responses):
    """At p=0, q=1 test the hand prediction using actual assignment pairs."""
    relation = set()
    account = []
    for z, rows, parts in assignments:
        relation.update(product(directions(rows, 0), directions(rows, 1)))
        account.append({"velocity_and_M_mask": [[v, hex4(a)] for v, a in parts],
                        "time_3": hex4(z)})
    assert relation == {(2, 3), (5, 5)}
    return {"pq": sorted(relation), "assignments": account,
            "q_velocity": {str(i): {"dark": directions(responses[1+i], 1),
                                     "light": directions(responses[17+i], 1)}
                           for i in (10, 14)}}


def survey(m, named, table, probes):
    collection = films(m)
    wiring = camera(m)
    assignments = cases = overlaps = conflicts = ambiguous = 0
    for (x, y), histories in collection.items():
        assignments += len(histories)
        overlaps += sum(1 for _, _, parts in histories if len(parts) == 2
                        and parts[0][1] & parts[1][1])
        responses, count = compare(x, m, y, wiring, histories)
        cases += count
        conflicts += responses.count(0)
        ambiguous += sum(1 for i in SITES if responses[1+i] and responses[17+i])
        if (m, y) in FIXED:
            table[hex4(m) + "," + hex4(y)][hex4(x)] = table_entry(responses)
            if x in FIXED[m, y]:
                named[x, m, y] = responses
                if x in (0x02ad, 0x0aad):
                    probes[hex4(x)] = aperture(histories, responses)
    n = m.bit_count()
    assert assignments == (9 + 36 * (3**n - 2) if n else 1)
    assert overlaps == (36 * (3**n - 2**n) if n else 0)
    assert conflicts + ambiguous == len(collection) * 16
    report = {"assignments": assignments, "overlapping_at_M": overlaps,
              "legal_X_Y": len(collection), "viable_cases_across_films": cases,
              "conditions_including_silence": 33 * len(collection),
              "conflicting_conditions": conflicts,
              "sites_allowing_both_per_film_summed": ambiguous}
    for mm, y in FIXED:
        if mm != m:
            continue
        rejected = 0
        for x in range(65536):
            if (x, y) not in collection:
                assert not prepare(x, m, y, wiring), (x, m, y, "illegal film")
                rejected += 1
        report.update(fixed_Y=hex4(y), rejected_X=rejected, legal_X=65536-rejected)
        assert 65536-rejected == len(table[hex4(m) + "," + hex4(y)])
    return report


def motions():
    """Act on the whole film, rotating/reflection about (0,0), then translating."""
    for mirror, turns in product((False, True), range(4)):
        def move(x, y):
            if mirror:
                x = -x
            for _ in range(turns):
                x, y = -y, x
            return x, y

        velocity = []
        for v in VELOCITIES:
            a, b = move(v % 3 - 1, v // 3 - 1)
            velocity.append(3 * (b + 1) + a + 1)
        for dx, dy in product(range(4), repeat=2):
            site = []
            for i in SITES:
                a, b = move(i % 4, i // 4)
                site.append((a + dx) % 4 + 4 * ((b + dy) % 4))
            yield site, velocity


def transformed(named):
    selected = defaultdict(lambda: defaultdict(list))
    targets = set()
    for site, velocity in motions():
        targets.add((site[0], site[1]))
        for film, base in named.items():
            x, m, y = (sum(1 << site[i] for i in bits(mask)) for mask in film)
            selected[m][x, y].append((base, site, velocity))

    checks = unique = 0
    for m, wanted in selected.items():
        wiring = camera(m)
        # Fresh assignments for these middle views, without using the
        # expected transformation of a mark to generate the test histories.
        collection = films(m, wanted)
        assert collection.keys() == wanted.keys()
        for (x, y), histories in collection.items():
            unique += 1
            moved, _ = compare(x, m, y, wiring, histories)
            for base, site, velocity in wanted[x, y]:
                checks += 1
                order = [0] + [offset + j for offset in (1, 17) for j in site]
                for before, index in zip(base, order, strict=True):
                    after = moved[index]
                    for q in (0, 1):
                        conflict, destinations = result(before, q)
                        expected = [conflict, sorted(site[i] for i in destinations)]
                        assert result(after, site[q]) == expected
                        assert directions(after, site[q]) == sorted(
                            velocity[v] for v in directions(before, q))
    assert checks == 128 * 8 and len(targets) == 64
    return {"transformations_per_named_film": 128, "named_films": len(named),
            "ordered_target_pairs": len(targets), "distinct_M": len(selected),
            "distinct_films": unique, "conditions_on_distinct_films": 33 * unique,
            "conditions_including_repetitions": 33 * checks}


def check_prediction(probes, named):
    a = probes["02ad"]["q_velocity"]
    b = probes["0aad"]["q_velocity"]
    assert a["10"] == b["10"] == {"dark": [5], "light": [3]}
    assert a["14"] == {"dark": [3], "light": [5]}
    assert b["14"] == {"dark": [], "light": [3, 5]}
    first = named[0x02ad, 0x005f, 0x208f]
    second = named[0x0aad, 0x005f, 0x208f]
    assert result(first[1+14], 1) == [False, [2]]
    assert result(second[1+14], 1) == [True, []]
    assert result(first[17+14], 1) == [False, [0]]
    assert result(second[17+14], 1) == [False, [0, 2]]
    # Show the route of the extra X light in the assignment admitting left.
    assert translate_part([4], 2)[:3] == (1 << 11, 1 << 1, 1 << 14)
    assert any([2, "0051"] in h["velocity_and_M_mask"]
               for h in probes["0aad"]["assignments"])


def opposite_paths():
    """Full top row. Two suppliers per light can still force a landing."""
    m = 0x000f
    histories = films(m)[m, m]
    pair = inside_cases(histories)[3, 5]
    record = prepare(m, m, m, camera(m))[3, 5]
    assert any(parts == ((3, m), (5, m)) for _, _, parts in pair)
    # Both parts can be full, so every old light has two distinct suppliers.
    # Two opposite steps from a fixed middle anchor meet on the same site.
    assert all(z == m for z, _, _ in pair)
    assert record[:2] == (m, m)
    within = result(observed(pair)[1+3], 1)
    combined = result(observed(histories)[1+3], 1)
    assert within == [True, []] and combined == [False, [1]]
    return {"X_M_Y": "000f", "case": [3, 5], "assignments_in_case": len(pair),
            "T": hex4(record[0]), "F": hex4(record[1]),
            "q1_dark_at_3_within_case": within,
            "q1_dark_at_3_combined": combined}


def formatted(value, depth=0):
    """Keep each short response vector together for inspection."""
    if not isinstance(value, dict):
        return json.dumps(value, sort_keys=True)
    indent = "  " * depth
    rows = [indent + "  " + json.dumps(key) + ": " + formatted(item, depth + 1)
            for key, item in sorted(value.items())]
    return "{\n" + ",\n".join(rows) + "\n" + indent + "}"


def main():
    named, probes, table = {}, {}, defaultdict(dict)
    summary = {hex4(m): survey(m, named, table, probes) for m in MIDDLES}
    assert len(table["005f,208f"]) == 12 and len(table["0b03,a0f0"]) == 7
    check_prediction(probes, named)
    record = {
        "sites": "4*y+x, velocities 3*(dy+1)+dx+1. Time 1 is M.",
        "scope": "All X,Y induced by assignments at the listed M. Each legal "
                 "film has 33 conditions, each checked for all 16 mark sites. "
                 "For the two fixed M,Y all other X were checked for no case.",
        "by_M": summary,
        "totals_before_transformations": {
            k: sum(item[k] for item in summary.values())
            for k in ("assignments", "overlapping_at_M", "legal_X_Y",
                      "viable_cases_across_films", "conditions_including_silence",
                      "conflicting_conditions")},
        "symmetries": transformed(named),
        "two_suppliers_one_landing": opposite_paths(),
        "aperture": probes,
        "table_key": "M,Y then X. Mark at site 1. Each response is [conflict, "
                     "destinations]. The dark and light arrays use site indices.",
        "network_table": table,
    }
    print(formatted(record))


if __name__ == "__main__":
    main()

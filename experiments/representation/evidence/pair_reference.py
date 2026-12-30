"""Replay the two pictures from forced events. Loads use a common integer unit."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from math import lcm

UNIT = lcm(*range(1, 13))
VISUAL = "123456789"
COLUMNS = ("147", "258", "369")
PICTURES = ["".join(c) for k in range(10) for c in combinations(VISUAL, k)]
SUPPORT = {p: {c for c in COLUMNS if set(p).intersection(c)} for p in PICTURES}
PAIRS = [p for p in PICTURES if len(p) == len(SUPPORT[p]) == 2]


def write(table, pulses, *, equal=False, undo=False):
    result = {i: row.copy() for i, row in table.items()}
    if len(pulses) >= 2:
        step = UNIT if equal else UNIT // (len(pulses) - 1)
        for i, j in permutations(pulses, 2):
            result[i][j] += -step if undo else step
    return result


def prepare(helpers="hjl", *, swap=False, equal=False):
    sites = VISUAL + helpers + "o"
    table = {i: dict.fromkeys(sites, 0) for i in sites}
    options = [[()] + list(combinations(c, 2)) for c in COLUMNS]
    exposures = Counter()
    for a, b, c in product(*options):
        frame = "".join(a + b + c)
        if swap:
            frame = frame.translate(str.maketrans("56", "65"))
        exposures.update(permutations(frame, 2))
        table = write(table, frame, equal=equal)
    assert len(exposures) == 72 and set(exposures.values()) == {16}
    for h, i, _ in product(helpers, VISUAL, range(5)):
        table = write(table, h + i)
    return write(write(table, "oh"), "")


def drive(table, i, last):
    row = table[i]
    d = len(row) - 1
    return Fraction((len(last) - (i in last)) * sum(row.values())
                    - d * sum(row[j] for j in last), d * UNIT)


def first(table, p, *, omit=False):
    direct = table if omit else write(table, p)
    pulses = "".join(i for i in table if drive(direct, i, p) > 0)
    return pulses, write(direct, pulses)


def change_row(table, source):
    result = {i: row.copy() for i, row in table.items()}
    for i in table:
        result[i]["o"] = result["o"][i] = source["o"][i]
    return result


def final(table, q):
    after = write(table, q)
    assert after["o"] == table["o"]
    return drive(after, "o", q)


base = prepare()
assert len(set(PICTURES)) == len(PICTURES) == 512 and len(PAIRS) == 27
for i in VISUAL:
    assert sum(base[i].values()) == 47 * UNIT
    for j in VISUAL.replace(i, ""):
        assert base[i][j] == UNIT * (72 if SUPPORT[i] == SUPPORT[j] else 56) // 15

states = {p: first(base, p) for p in PICTURES}
profiles, groups = {}, {}
rows, tables = set(), set()
for p, (pulses, table) in states.items():
    direct = write(base, p)
    t = len(p)
    assert drive(direct, "o", p) == Fraction(t, 12)
    assert pulses.endswith("o") == bool(t) and set(pulses) <= set(VISUAL + "o")
    for c in COLUMNS:
        a = len(set(p).intersection(c))
        for i in c:
            predicted = Fraction(11 * t - 64 * a, 60)
            if i in p:
                predicted = Fraction(4 * t - 3 - 16 * a, 15) if t > 1 else 0
            assert drive(direct, i, p) == predicted

    B = pulses.removesuffix("o")
    b = len(B)
    groups[p] = B
    rows.add(tuple(table["o"].values()))
    tables.add(tuple(tuple(row.values()) for row in table.values()))
    late = write(table, p, undo=True)
    assert late == write(base, pulses) and late["o"] == table["o"]
    answers = {}
    for q in PICTURES:
        u, z = len(q), sum(i in B for i in q)
        actual = final(table, q)
        expected = Fraction(u, 6) - Fraction(z, b) if b else Fraction(u, 12)
        assert actual == expected, (p, q, actual, expected)
        answers[q] = actual > 0
        if t == u == len(SUPPORT[p]) == len(SUPPORT[q]) and t:
            assert answers[q] == (SUPPORT[p] == SUPPORT[q])
    # A single dot recovers membership in B by silence, even when b = 6.
    assert "".join(i for i in VISUAL if not answers[i]) == B
    profiles[p] = bytes(answers.values())

distinct = len(set(profiles.values()))
assert distinct == len(rows) == len(set(groups.values())) == 43 and len(tables) == 506
sizes = Counter(map(len, groups.values()))
assert sizes == {0: 173, 1: 81, 2: 27, 3: 210, 6: 21}
assert Counter(map(len, set(groups.values()))) == {0: 1, 1: 9, 2: 27, 3: 3, 6: 3}
assert {(len(groups[p]), sum(profiles[p])) for p in PICTURES} == {
    (0, 511), (1, 292), (2, 354), (3, 382), (6, 448)}
assert states["124578"][0] == states["123457"][0] == "369o"
assert profiles["124578"] == profiles["123457"] and states["124578"][1] != states["123457"][1]
# A difference in the remaining tables reaches site 3 on a common later picture.
assert [drive(write(states[p][1], "1234"), "3", "1234") for p in ("124578", "123457")] == [
    Fraction(1, 20), Fraction(-3, 10)]


def at(p, q):
    return final(states[p][1], q)


assert at("", "") == at("12", "46") == at("124", "46") == 0
assert at("12", "45") == at("13", "46") == Fraction(1, 3) and at("13", "45") == 0
assert at("12", "456") == at("46", "124") == Fraction(1, 6)
assert groups["12345"] == "3" and at("12345", "12345") == Fraction(-1, 6)
assert len(set(groups[p] for p in PAIRS)) == 3
disjoint = [(p, q) for p, q in product(PAIRS, repeat=2) if set(p).isdisjoint(q)]
assert len(disjoint) == 432 and sum(at(p, q) > 0 for p, q in disjoint) == 108

early_pulses, early_table = first(base, "12", omit=True)
assert early_pulses == "12369o" and drive(base, "1", "12") == Fraction(11, 60)
assert final(early_table, "46") == Fraction(2, 15)
assert final(early_table, "12") == Fraction(-1, 15)
uniform, smaller = prepare(equal=True), prepare("hj")
early_changes = 0
for p in PAIRS:
    pulses, table = states[p]
    direct = write(base, p)
    assert direct["o"] == base["o"]  # inhibit first response write
    early, changed = first(base, p, omit=True)
    assert set(early) == set(pulses + p)
    assert write(base, pulses)["o"] == table["o"]  # substitute before writing
    restored = change_row(changed, table)
    assert restored["o"] == table["o"] and change_row(restored, changed) == changed
    flat, flat_table = first(uniform, p)
    assert flat == "o"
    for q in PICTURES:
        assert final(direct, q) == final(flat_table, q) == Fraction(len(q), 12)
        assert (final(restored, q) > 0) == (at(p, q) > 0)
    reduced, small_table = first(smaller, p)
    assert reduced == pulses
    for q in PAIRS:
        match = SUPPORT[p] == SUPPORT[q]
        early_changes += (final(changed, q) > 0) != match
        donor, other = states[q]
        exchanged = change_row(table, other)
        assert write(direct, donor)["o"] == exchanged["o"] == other["o"]
        assert (final(exchanged, p) > 0) == match
        assert change_row(exchanged, table) == table
        assert final(small_table, q) == Fraction(4, 11) - (0 if match else Fraction(1, 3))

assert early_changes == 27 * 13
swapped = first(prepare(swap=True), "12")[1]
assert [final(swapped, q) > 0 for q in ("45", "46", "78", "79")] == [False, True, True, False]
print(json.dumps({
    "ordered_pairs": sum(map(len, profiles.values())),
    "pulses_at_o": sum(map(sum, profiles.values())),
    "first_pictures_by_B_size": sizes,
    "different_B": len(set(groups.values())),
    "different_rows": len(rows),
    "different_profiles": distinct,
    "different_tables": len(tables),
    "disjoint_two_column_pairs": len(disjoint),
    "early_deletion_changes_of_729": early_changes,
}, indent=2, sort_keys=True))

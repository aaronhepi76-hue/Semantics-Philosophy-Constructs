"""Ordinary picture continuations at o. Replay events without importing the field."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
from math import comb, lcm

VISUAL = "123456789"
SITES = VISUAL + "hjlo"
COLUMNS = ("147", "258", "369")
D = len(SITES) - 1
UNIT = lcm(*range(1, D + 1))
PICTURES = ["".join(c) for k in range(10) for c in combinations(VISUAL, k)]


def exposures():
    choices = [[""] + ["".join(pair) for pair in combinations(c, 2)] for c in COLUMNS]
    for selection in product(*choices):
        yield "".join(selection)
    for h, v in product("hjl", VISUAL):
        yield from [h + v] * 5
    yield "oh"
    yield ""


def loads(events):
    table = {i: dict.fromkeys(SITES, 0) for i in SITES}
    for group in events:
        for i, j in combinations(group, 2):
            share = UNIT // (len(group) - 1)
            table[i][j] += share
            table[j][i] += share
    return table


def drives(table, q):
    # Numerators in units of 1/(12 UNIT). Self-load is always zero.
    return {i: (len(q) - (i in q)) * sum(row.values()) - D * sum(row[j] for j in q)
            for i, row in table.items()}


def positive(values):
    return "".join(i for i in SITES if values[i] > 0)


PREP = tuple(exposures())
assert len(PREP) == 64 + 135 + 2
# q overwrites the pulses, retains earlier loads and adds its own increment.
BASE = {q: drives(loads(PREP + (q,)), q) for q in PICTURES}


def reply(history, q):
    # Superpose the earlier groups on the drive for preparation plus q alone.
    values = BASE[q].copy()
    for group in history:
        if len(group) < 2:
            continue
        share = UNIT // (len(group) - 1)
        hits = sum(i in q for i in group)
        for i in group:
            # Each member gained one unit in total. Exclude its cue in both terms.
            values[i] += (len(q) - (i in q)) * UNIT - D * (hits - (i in q)) * share
    return positive(values)


@cache
def outlet_increment(group):
    if "o" not in group or len(group) < 2:
        return (0,) * D
    return tuple(UNIT // (len(group) - 1) if i in group else 0 for i in SITES[:-1])


def outlet_row(first, second):
    # The only other event touching o was oh. Neither picture writes here.
    return tuple(a + b + c for a, b, c in zip(
        outlet_increment("oh"), outlet_increment(first), outlet_increment(second)))


@cache
def last_bits(row):
    total = sum(row)
    return bytes(len(r) * total > D * sum(row[int(i) - 1] for i in r) for r in PICTURES)


states = defaultdict(list)
for p in PICTURES:
    a = reply((), p)
    table = loads(PREP + (p, a))
    state = a, tuple(table[i][j] for i, j in combinations(SITES, 2))
    states[state].append(p)

assert len(states) == 506
assert sorted(group for group in states.values() if len(group) > 1) == list(map(list, COLUMNS))
one, two = defaultdict(list), defaultdict(list)
for (a, _), pictures in states.items():
    p = pictures[0]
    responses = [reply((p, a), q) for q in PICTURES]
    second = bytes("o" in b for b in responses)
    third = tuple(last_bits(outlet_row(a, b)) for b in responses)
    assert third[0] == second  # Blank second picture leaves o unchanged.
    one[second].append((p, third))
    two[second, third].append(p)


def ties(partition):
    return sum(comb(len(group), 2) for group in partition.values())


assert len(one) == 43 and ties(one) == 22477
assert len(two) == 506 and ties(two) == 0
assert last_bits.cache_info().currsize == 1084


@cache
def replay(*pictures):
    """Rebuild the entire table at every response, including the last direct write."""
    q = pictures[-1]
    history = replay(*pictures[:-1])[0] if len(pictures) > 1 else ()
    direct = history + (q,)
    values = drives(loads(PREP + direct), q)
    return direct + (positive(values),), Fraction(values["o"], D * UNIT)


# Singletons suffice for all pairs distinguishable with one more picture.
assert len({bits[1:10] for bits in one}) == len(one)
for bits, group in one.items():
    for p, _ in group:
        assert bytes(replay(p, q)[1] > 0 for q in VISUAL) == bits[1:10]


def difference(xs, ys):
    return next(i for i, (x, y) in enumerate(zip(xs, ys)) if x != y)


# One ordinary witness per pair that no single picture distinguishes.
checked = 0
for second, tied in one.items():
    for (p, left), (other, right) in combinations(tied, 2):
        j = difference(left, right)
        k = difference(left[j], right[j])
        for start, profile in ((p, left), (other, right)):
            events, drive = replay(start, PICTURES[j], PICTURES[k])
            assert ("o" in events[3]) == second[j]
            assert ("o" in events[5]) == (drive > 0) == profile[j][k]
        checked += 1
assert checked == ties(one)


def contrast(pair, q, responses, probes):
    for i, p in enumerate(pair):
        assert replay(p, q)[0][-1] == responses[i]
        for r, predicted in probes.items():
            assert replay(p, q, r)[1] == Fraction(predicted[i])


contrast(("124578", "123457"), "1234", ("3o", "o"),
         {"16": ("1/6", "0"), "123": ("-7/12", "1/6")})
contrast(("12", "15"), "1", ("35689o", "23689o"),
         {"238": ("1/60", "-11/60"), "358": ("-11/60", "1/60")})
quiet = [replay(p, "13")[0] for p in ("12", "15")]
assert {"2" in events[-1] for events in quiet} == {False, True}
assert all("o" not in events[-1] for events in quiet)
assert loads(quiet[0])["o"] == loads(quiet[1])["o"]
assert all(replay("12", "13", r)[1] == replay("15", "13", r)[1] for r in PICTURES)

# Two occupied columns and at most four dots. Recover the missing sites M
# from the passing pairs in Y, then recover X by varying its singleton q.
examples = 0
for p in PICTURES:
    occupied = [c for c in COLUMNS if set(c).intersection(p)]
    if len(p) > 4 or len(occupied) != 2:
        continue
    examples += 1
    Z, = set(COLUMNS) - set(occupied)
    assert {q for q in VISUAL if replay(p, q)[1] <= 0} == set(Z)
    for (X, Y), z in product((occupied, occupied[::-1]), Z):
        decoded = set()
        for q in X:
            M = set(Y).intersection(p) if q in p else set()
            assert set(replay(p, q)[0][-1]) == set("o" + Y + Z) - M
            passing = []
            for T in combinations(Y, 2):
                r = "".join(sorted((z,) + T))
                drive = replay(p, q, r)[1]
                hits = len(M.intersection(T))
                assert drive == Fraction(5, 12) - Fraction(3 - hits, 6 - len(M))
                assert (drive > 0) == (hits == min(2, len(M)) and bool(M))
                if drive > 0:
                    passing.append(set(T))
            if passing:
                decoded.add(q)
                decoded.update(Y if len(passing) == 3 else set.intersection(*passing))
        assert decoded == set(p)
assert examples == 126

print(json.dumps({
    "first_pictures": len(PICTURES),
    "distinct_states": len(states),
    "second_profiles": len(one),
    "second_and_third_profiles": len(two),
    "pairs_separated_with_one": comb(len(states), 2) - ties(one),
    "pairs_requiring_two_replayed": checked,
    "pairs_unresolved": ties(two),
    "third_reports": len(states) * len(PICTURES) ** 2,
    "distinct_rows_after_second": last_bits.cache_info().currsize,
    "two_column_examples": examples,
}, indent=2, sort_keys=True))

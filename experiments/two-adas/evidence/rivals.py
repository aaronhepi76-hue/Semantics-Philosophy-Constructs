"""Rival devices for agenda/two-adas-test.md. Run with python3 -ISB rivals.py.

The examiner compares the route for the *next* contact. In these designs the
offered levels never enter an update. Left 0 and right 1 reveal the whole route.
Only the joint reader may inspect both bits to act. Nothing here imports a
receiver, uses its output to define the law or gives a device a reference state.
"""

import json
from collections import Counter, deque
from itertools import product


# Examiner. Keep enough of the outside record to continue both ways forever.
def adjacent(past, x):
    # Preserve the last mark separately even after finding a double high.
    word = past + str(x)
    return ("11" if "11" in word else "") + word[-1]


def position(distance, x):
    if x:
        return 1
    return None if distance is None else (distance + 1) % 3


def runs(counts, x):
    seen, lows_odd, tail_odd = counts
    if x:
        return True, lows_odd, not tail_odd
    return seen, lows_odd ^ seen, False


LAWS = {
    "adjacent": ("", adjacent, lambda p: int("11" in p or p.endswith("1"))),
    "position": (None, position, lambda d: None if d is None else int(d != 0)),
    "runs": ((False, False, False), runs, lambda c: int(c[0] and not (c[1] and c[2]))),
}


def closure(job, start, step, read, *, after_low=False):
    """Expand even unconstrained and failing cuts. Keep a shortest path to each."""
    initial, advance, require = LAWS[job]
    todo = deque([(initial, start, "")])
    seen, failures = set(), []
    skipped = 0
    while todo:
        ref, state, word = todo.popleft()
        if (ref, state) in seen:
            continue
        seen.add((ref, state))
        need = require(ref)
        if need is None or (after_low and not ref.endswith("0")):
            skipped += 1
        elif read(state) != need:
            failures.append(dict(past=word, state=state, need=need, got=read(state)))
        for x in (0, 1):
            todo.append((advance(ref, x), step(state, x), word + str(x)))
    return dict(products=len(seen), edges=2 * len(seen), unconstrained=skipped,
                failures=failures)


def private(pair):
    return pair[0]


# Consecutive highs. The one-way design has only B -> A.
def last_mark(pair, x):
    a, b = pair
    return a | (b & x), x


def delay(pair, x):
    a, b = pair
    return x | (a & b), a


def three_adjacent(state, x):
    return ((0, 1), (0, 2), (2, 2))[state][x]


def check_adjacent():
    return {
        "solo_3": closure("adjacent", 0, three_adjacent, lambda s: int(s != 0)),
        "strict_delay_changed_A": closure("adjacent", (0, 0), delay, private),
        "one_way_joint": closure("adjacent", (0, 0), last_mark, lambda p: p[0] | p[1]),
        "one_way_private": closure("adjacent", (0, 0), last_mark, private),
        "one_way_private_after_low": closure("adjacent", (0, 0), last_mark, private,
                                             after_low=True),
    }


# Position. Keep the delivery to B separate from the actual old A bit.
def original_b(b, delivered, x):
    return x | (1 - (b | delivered))


def opposite_b(b, delivered, x):
    return x | (1 - delivered)


def pair_step(pair, x, update_b=original_b, *, delivered=None):
    a, b = pair
    return x | int(a == b), update_b(b, a if delivered is None else delivered, x)


def resettable(pair, x):
    a, b = pair
    return (1, 0) if x else (1 - (a & b), a)


def three_position(state, x):
    return 2 if x else (state - 1) % 3


def strict_delays():
    """All eight-row A tables, old A copied to B unconditionally, initial 00.

    The two digits of a read code give the routes for A=0 and A=1.
    Test the two short pasts with every earlier constrained cut as well as
    checking to closure. A failed prefix cannot be repaired by a later match.
    """
    result = {}
    for code in product((0, 1), repeat=2):
        first_failure, pairs, failures_at_end = Counter(), Counter(), Counter()
        for table in product((0, 1), repeat=8):
            def step(pair, x):
                a, b = pair
                return table[4 * a + 2 * b + x], a

            def read(pair):
                return code[pair[0]]

            check = closure("position", (0, 0), step, read)
            errors = check["failures"]
            first_failure[errors[0]["past"] if errors else "none"] += 1
            first = step((0, 0), 1)
            low, high = step(first, 0), step(first, 1)
            if read(first) == read(low) == read(high) == 1:
                pairs[f"{low[0]}{low[1]} / {high[0]}{high[1]}"] += 1
                if read(step(low, 0)) != 0:
                    failures_at_end["100"] += 1
                if read(step(high, 0)) != 1:
                    failures_at_end["110"] += 1
        result["".join(map(str, code))] = dict(
            tables=sum(first_failure.values()), first_failure=dict(first_failure),
            matching_through_10_and_11=dict(pairs), then_failing=dict(failures_at_end))
    return result


def position_map(update_b):
    """Reachable whole states with ordinary deliveries, including pre-mark lows."""
    todo, rows = [(0, 0)], {}
    while todo:
        pair = todo.pop()
        name = "".join(map(str, pair))
        if name in rows:
            continue
        rows[name] = {}
        for x in (0, 1):
            successor = pair_step(pair, x, update_b)
            rows[name][str(x)] = "".join(map(str, successor))
            todo.append(successor)
    return rows


def delivery_trial(update_b, delivered):
    """Replay 100 from scratch. Edit only A -> B on the first low."""
    marked = pair_step((0, 0), 1, update_b)
    sent = marked[0] if delivered is None else delivered
    middle = pair_step(marked, 0, update_b, delivered=sent)
    final = pair_step(middle, 0, update_b)
    # Cut both wires before the fresh contact.
    side = private(final)
    return dict(after_1=marked, sent_to_B=sent, after_10=middle,
                returned_to_A=middle[1], after_100=final,
                disconnected_A="LR"[side], pulse_on_01=(0, 1)[side])


def delivery_trials(update_b):
    normal = delivery_trial(update_b, None)
    sent = normal["sent_to_B"]
    return dict(ordinary=normal, changed=delivery_trial(update_b, 1 - sent),
                restored=delivery_trial(update_b, sent))


def outside_trial(advances):
    """The outside world alone gets the advance flags, one per gap."""
    contacts = ((1, 0, 1), (0, 0, 1), (0, 0, 1), (1, 0, 1))
    place, reference = 0, None
    pair, record = (0, 0), []
    for i, (x, left, right) in enumerate(contacts):
        side = private(pair)
        expected = None if reference is None else int(place != reference)
        record.append(dict(place=place, reference=reference, physical_route=expected,
                           old=pair, A=side, pulse=(left, right)[side]))
        if x:
            reference = place
        if i + 1 < len(contacts):
            pair = pair_step(pair, x)
            place = (place + advances[i]) % 3
    return dict(contacts=contacts, advances=advances, record=record)


def check_position():
    return {
        "solo_3": closure("position", 0, three_position, lambda s: int(s != 0)),
        "resettable_delay": closure("position", (0, 0), resettable, private),
        "strict_delays_by_read_code": strict_delays(),
        "original": closure("position", (0, 0), pair_step, private),
        "opposite": closure("position", (0, 0),
                            lambda p, x: pair_step(p, x, opposite_b), private),
        "ordinary_maps": {"original": position_map(original_b),
                          "opposite": position_map(opposite_b)},
        "delivery_100": {"original": delivery_trials(original_b),
                         "opposite": delivery_trials(opposite_b)},
        "outside": {"ordinary": outside_trial((1, 1, 1)),
                    "missed": outside_trial((1, 0, 1)),
                    "restored": outside_trial((1, 1, 1))},
    }


# Runs. The solo state order is the row order in when-a-return-is-needed.md.
def four_runs(state, x):
    return ((0, 1), (2, 1), (1, 3), (1, 2))[state][x]


def flag_and_three(pair, x):
    # A=0 for both odd or no high yet, 1 for even lows, 2 for odd lows
    # and even tail. Upstream B distinguishes the two uses of A=0.
    a, seen = pair
    if not seen:
        new_a = x
    elif x:
        new_a = 2 - a
    else:
        new_a = 2 if a == 1 else 1
    return new_a, seen | x


def check_runs():
    return {
        "solo_4": closure("runs", 0, four_runs, lambda s: int(s in (1, 2))),
        "one_way_A3_B2": closure("runs", (0, 0), flag_and_three,
                                 lambda p: int(p[0] != 0)),
    }


def verify(report):
    """Independent predictions from the plan. Print the observations first."""
    for cases in report.values():
        for name, result in cases.items():
            if name == "one_way_private":
                assert result["failures"] == [dict(past="1", state=(0, 1), need=1, got=0)]
            elif "failures" in result:
                assert not result["failures"], (name, result)

    pos = report["position"]
    for code, result in pos["strict_delays_by_read_code"].items():
        assert result["tables"] == 256 and "none" not in result["first_failure"]
        survivors = result["matching_through_10_and_11"]
        if code in ("01", "10"):
            forced = "11" if code == "01" else "00"
            assert set(survivors) == {f"{forced} / {forced}"}
        assert sum(survivors.values()) == sum(result["then_failing"].values())

    maps, edits = pos["ordinary_maps"], pos["delivery_100"]
    assert maps["original"] == maps["opposite"]
    assert set(maps["original"]) == {"00", "11", "10"}
    assert edits["original"]["ordinary"] == edits["opposite"]["ordinary"]
    for name, cases in edits.items():
        normal, changed = cases["ordinary"], cases["changed"]
        assert normal == cases["restored"]
        assert normal["sent_to_B"] == 1 and changed["sent_to_B"] == 0
        assert normal["after_10"] == (1, 0) and normal["after_100"] == (0, 0)
        assert normal["disconnected_A"] == "L" and normal["pulse_on_01"] == 0
        bit = int(name == "opposite")
        assert changed["after_10"] == (1, bit) and changed["after_100"] == (bit, 0)
        assert changed["disconnected_A"] == "LR"[bit] and changed["pulse_on_01"] == bit

    outside = pos["outside"]
    assert outside["ordinary"] == outside["restored"]
    assert outside["ordinary"]["contacts"] == outside["missed"]["contacts"]
    a, b = outside["ordinary"]["record"], outside["missed"]["record"]
    for left, right in zip(a, b, strict=True):
        assert all(left[k] == right[k] for k in ("old", "A", "pulse"))
    assert a[-1]["physical_route"] == a[-1]["A"] == b[-1]["A"] == 0
    assert b[-1]["physical_route"] == 1


if __name__ == "__main__":
    report = dict(adjacent=check_adjacent(), position=check_position(), runs=check_runs())
    print(json.dumps(report, indent=2, sort_keys=True))
    verify(report)

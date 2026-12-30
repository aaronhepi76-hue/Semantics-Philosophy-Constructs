"""Four-site replay from papers/one-signal-two-uses.md and agenda/returning-use/.

Run python3 -ISB same_reference.py. Fractions are exact. The field sees only a
table, the previous pulses, a contact and any locally intercepted deliveries.
The examiner branches on fresh tables and applies any gain edits after firing.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from typing import NamedTuple


SITES = "ABCS"
EDGES = ["".join(p) for p in combinations(SITES, 2)]
H = F(1, 2)
BLOCK = "C C?B C S?A BC SAB A S?B SAB AC".split()
ROUNDS = range(1, 13)
READS = {2: ("B", "C"), 4: ("A", "C"), 8: ("B", "A")}


class State(NamedTuple):
    q: dict
    last: str


class Event(NamedTuple):
    reads: dict
    gain: dict
    after: State


def change(state, delta):
    q = state.q.copy()
    for pair, amount in delta.items():
        q[pair] += amount
        assert q[pair] >= 0
    return State(q, state.last)


def row(state, site):
    return {pair.replace(site, ""): amount
            for pair, amount in state.q.items() if site in pair}


def step(state, contact, intercept=()):
    high, _, intermediate = contact.partition("?")
    active = set(high)
    reads = {}
    for i in intermediate:
        links = row(state, i)
        cue = "".join(j for j in state.last if j != i and (j, i) not in intercept)
        d = sum(links.values()) * len(cue) - 3 * sum(links[j] for j in cue)
        reads[i] = (cue, d)
        if d > 0:
            active.add(i)
    pulse = "".join(sorted(active))
    gain = {i + j: F(1, len(pulse) - 1) for i, j in combinations(pulse, 2)}
    return Event(reads, gain, change(State(state.q, pulse), gain))


# Independent predictions. Each exceptional row gives the three actual read
# numerators expected inside that block and the next entry (x, z, a). A zero
# from an empty cue is distinct from a zero at a tie on a nonempty cue.
START = {"AB": (H, -1, H), "A": (-H, -H, H), "B": (H, H, -H),
         "neither": (-H, -H, -H), "no SC": (-H, -H, -H)}
EXCEPTIONS = {
    "cancel BC": (1, (H, H, -H), (H, -1, 1 + H)),
    "withhold C": (1, (0, H, -H), (H, -1, 1 + H)),
    "cancel BS": (1, (H, H, H), (-1 - H, 0, 1 + H)),
    "withhold A": (2, (-H, 1 + H, 0), (-H, 1, 2 + H)),
    "exchange at 4": (1, (H, H, H), (2 + H, 1, -1 - H)),
    "exchange at 10": (1, (H, H, H), (-H, -2, 4 + H)),
}


def predict(name):
    x, z, a = START.get(name, START["AB"])
    edited, inside, following = EXCEPTIONS.get(name, (None, None, None))
    expected = {}
    for r in ROUNDS:
        if r == edited:
            values = inside
            x, z, a = following
        else:
            b, u = x > 0, a > 0
            later = z + b + H
            g = later > 0
            values = x, a, later
            x, z, a = x - 2 * b + g, z + b + g, a + u
        expected[r] = dict(zip(READS, values)), (x, z, a)
    return expected


def projection(state):
    b, a = row(state, "B"), row(state, "A")
    tb, ta = sum(b.values()), sum(a.values())
    return tb - 3 * b["C"], tb - 3 * b["A"], ta - 3 * a["C"]


def check_event(event, pulse):
    assert event.after.last == pulse, (event, pulse)
    expected = {pair: H if len(pulse) == 3 else 1
                for pair in EDGES if set(pair) <= set(pulse)}
    assert event.gain == expected, (event, expected)


def series(values):
    return " ".join(map(str, values))


def table(state):
    return {edge: str(state.q[edge]) for edge in EDGES}


def totals(state):
    return {i: str(sum(row(state, i).values())) for i in SITES}


def preparations():
    blank = State(dict.fromkeys(EDGES, F(0)), "")
    first = step(blank, "ABC")
    check_event(first, "ABC")
    states, record, paths = {}, {}, {}
    for name in START:
        absent = name == "no SC"
        reached = "" if name in ("neither", "no SC") else name
        second = step(first.after, "" if absent else "SC")
        third = step(second.after, "A")
        sender = step(third.after, "?S")
        check_event(second, "" if absent else "CS")
        check_event(third, "A")
        check_event(sender, "" if absent else "S")
        assert sender.reads == {"S": ("A", 0 if absent else 1)}
        blocked = [] if absent else [("S", i) for i in "AB" if i not in reached]
        receipt = step(sender.after, "S?AB", blocked)
        check_event(receipt, reached + "S")
        assert receipt.reads == {i: (("S", 1) if i in reached else ("", 0)) for i in "AB"}
        assert projection(receipt.after) == START[name]
        low_contact = "S?" + reached if reached else "S"
        low = step(sender.after, low_contact)
        assert (receipt.gain, receipt.after) == (low.gain, low.after)
        assert low.reads == {i: receipt.reads[i] for i in reached}
        # Reapply the intact receipt, reinstating SC first on the absent path.
        source = sender.after
        if absent:
            source = step(step(step(first.after, "SC").after, "A").after, "?S").after
        states[name] = receipt.after
        paths[name] = run(receipt.after)
        restored = step(source, "S?AB").after
        assert run(low.after) == paths[name]
        assert restored == states["AB"] and run(restored) == paths["AB"]
        record[name] = {
            "pulses": series(e.after.last or "-" for e in (first, second, third, sender, receipt)),
            "S at 4, A and B at 5": series([sender.reads["S"][1], receipt.reads["A"][1],
                                            receipt.reads["B"][1]]),
            "matched contact at 5": low_contact,
            "receipt gain": {pair: str(v) for pair, v in receipt.gain.items()},
            "Q": table(receipt.after),
        }
    return states["AB"], paths, record


def run(start, contacts=None, misses=None, edits=None):
    contacts, misses, edits = contacts or {}, misses or {}, edits or {}
    events = {}
    state = start
    for r in ROUNDS:
        for p, original in enumerate(BLOCK, 1):
            key = (r, p)
            contact = contacts.get(key, original)
            event = step(state, contact, misses.get(key, ()))
            state = change(event.after, edits[key]) if key in edits else event.after
            events[key] = event._replace(after=state)
    return events


def verify(path, expected, contacts=None, misses=None):
    contacts, misses = contacts or {}, misses or {}
    for r in ROUNDS:
        values, following = expected[r]
        for p, original in enumerate(BLOCK, 1):
            key = (r, p)
            high = contacts.get(key, original).split("?")[0]
            reads = {}
            if p in READS:
                site, cue = READS[p]
                reads[site] = ("" if key in misses else cue, values[p])
                if values[p] > 0:
                    high += site
            assert path[key].reads == reads, (key, path[key], reads)
            check_event(path[key], "".join(sorted(high)))
        assert projection(path[r, 10].after) == following, (r, path[r, 10], following)


def summary(path):
    result = {}
    for p, (site, _) in READS.items():
        label = site + str(p)
        result[label + " input"] = series(path[r, p].reads[site][1] for r in ROUNDS)
        result[label + " pulses"] = "".join(str(int(site in path[r, p].after.last)) for r in ROUNDS)
    return result


def rejoin(left, right, r, p):
    # Equal tables immediately, different pulses until the next forced contact.
    a, b = left[r, p].after, right[r, p].after
    assert a.q == b.q and a.last != b.last
    following = (r, p + 1) if p < 10 else (r + 1, 1)
    assert all(left[k] == right[k] for k in left if k >= following)
    return {"round, step": [r, p], "common Q": table(a), "last": [a.last, b.last],
            "equal from": following}


def cue_check(path):
    record = []
    for r, neighbor in ((1, 2), (2, 1), (3, 2)):
        state = path[r, 1].after
        alternate = state._replace(last=path[neighbor, 1].after.last)
        assert step(alternate, "C?B") == path[r, 2]
        removed = step(state, "C?B", [("C", "B")])
        assert removed.reads == {"B": ("", 0)}
        check_event(removed, "C")
        links = row(state, "B")
        cue, value = path[r, 2].reads["B"]
        record.append({"round": r, "incoming": cue, "BA BC BS": series(links[i] for i in "ACS"),
                       "T_B": str(sum(links.values())), "B2": str(value),
                       "without C": str(removed.reads["B"][1])})
    return record


def main():
    expected = {name: predict(name) for name in [*START, *EXCEPTIONS]}
    start, paths, prep = preparations()
    intact = paths["AB"]
    adjustments = {
        "cancel BC": ((1, 2), {"BC": -1}, (1, 3)),
        "cancel BS": ((1, 8), {"BS": -1}, (1, 9)),
        "exchange at 4": ((1, 4), {"BC": -1, "AS": -1, "BS": 1, "AC": 1}, (1, 10)),
        "exchange at 10": ((1, 10), {"BS": -1, "AC": -1, "AB": 1, "CS": 1}, (1, 10)),
    }
    for name, (at, delta, undo) in adjustments.items():
        paths[name] = run(start, edits={at: delta})
        edited, prior = paths[name][at].after, intact[at].after
        assert edited.last == prior.last and edited.q != prior.q
        inverse = {k: -v for k, v in delta.items()}
        assert change(edited, inverse) == prior
        if at != undo:
            restored = run(start, edits={at: delta, undo: inverse})
            assert all(restored[k] == intact[k] for k in intact if k >= undo)
        else:
            assert run(change(edited, inverse)) == run(prior)
    misses = {"withhold C": {(1, 2): [("C", "B")]}, "withhold A": {(2, 8): [("A", "B")]}}
    for name, lost in misses.items():
        paths[name] = run(start, misses=lost)
    for name, path in paths.items():
        verify(path, expected[name], misses=misses.get(name))

    joins = {
        "cancel BC / withhold C": rejoin(paths["cancel BC"], paths["withhold C"], 1, 2),
        "cancel BS / withhold A": rejoin(paths["cancel BS"], paths["withhold A"], 2, 8),
    }
    for p, replacement in [(4, {(1, 2): "S?B", (1, 4): "C?A"}),
                           (10, {(1, 8): "A?B", (1, 10): "CS"})]:
        name = "exchange at " + str(p)
        edited = paths[name]
        ordinary = run(start, contacts=replacement)
        verify(ordinary, expected[name], contacts=replacement)
        assert all(edited[1, i].after.last == intact[1, i].after.last for i in range(1, 11))
        assert totals(edited[1, p].after) == totals(intact[1, p].after)
        match = rejoin(edited, ordinary, 1, p)
        match["contacts"] = {i: c for (_, i), c in replacement.items()}
        match["pulses in round 1"] = series(ordinary[1, i].after.last for i in range(1, 11))
        match["totals including intact"] = totals(edited[1, p].after)
        joins[name + " / ordinary"] = match

    for r in ROUNDS:
        assert intact[r, 2].after.last == ("BC" if r % 2 else "C")
        assert paths["A"][r, 2].after.last == "C"
        assert intact[r, 4].after.last == paths["A"][r, 4].after.last == "AS"
        assert paths["B"][r, 4].after.last == "S"
        assert intact[r, 8].after.last == "BS" and paths["A"][r, 8].after.last == "S"
        # Measure the remaining displacement after charging two units per B2 pulse.
        for name, remainder in (("AB", 1), ("A", 0)):
            path = paths[name]
            x = path[r, 2].reads["B"][1]
            next_x = projection(path[r, 10].after)[0]
            assert next_x - x + 2 * ("B" in path[r, 2].after.last) == remainder
        assert all(intact[r, p].after != paths["A"][r, p].after for p in range(1, 11))
    print(json.dumps({
        "contacts before round 1": "ABC SC A ?S S?AB",
        "preparation key": "Who received S at step 5. No SC replaces SC with a blank.",
        "preparation": prep,
        "block": series(BLOCK),
        "read positions": "B2 on C, A4 on C, B8 on A. Inputs are three times D.",
        "rounds 1 through 12": {name: summary(path) for name, path in paths.items()},
        "B before step 2": cue_check(intact),
        "entry to round 2, x z a": {name: series(projection(path[1, 10].after))
                                     for name, path in paths.items()},
        "gain edits": {name: {"after": at, "change": delta, "undo on separate copy after": undo}
                       for name, (at, delta, undo) in adjustments.items()},
        "local misses at B": {"withhold C": [1, 2], "withhold A": [2, 8]},
        "comparisons": joins,
    }, indent=2))


if __name__ == "__main__":
    main()

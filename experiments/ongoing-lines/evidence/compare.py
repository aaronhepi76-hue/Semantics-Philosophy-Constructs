"""Check the compact table against full histories. Only the examiner uses oracle."""
from itertools import product
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import oracle
from contacts import ALPHABET
from table import Table, begin


def detached(state):
    """Examiner cuts old access between events. Fixed d, duty and four fields."""
    # A Python string can contain a literal surrogate pair as two values.
    # Encode names as integer sequences to avoid identifying it with one
    # Unicode code point in an ASCII-escaped JSON round trip.
    def wire(item):
        if type(item) is str:
            return {"name": list(map(ord, item))}
        if type(item) is tuple:
            return [wire(x) for x in item]
        return item
    record = json.loads(json.dumps(wire(state.fields())),
                        object_hook=lambda row: "".join(map(chr, row["name"])))
    if record is None:
        return Table(state.d, state.alarms, None)
    k, required, free, lines = record
    return Table(state.d, state.alarms, k, tuple(required), tuple(map(tuple, free)),
                 tuple((line, bit, tuple(map(tuple, row))) for line, bit, row in lines))


def expand(fields):
    """Undo the compact encoding for a small table. Not used by the live service."""
    if fields is None:
        return {}
    k, required, free, lines = fields
    assignments = {}
    costs = dict(free)
    for entries in product(*(row[-1] for row in lines)):
        sites = tuple(p for p, _ in entries)
        occupied = [p for p in sites if p is not None]
        if len(set(occupied)) < len(occupied) or not set(required) <= set(occupied):
            continue
        left = k - sum((s or 0) - costs.get(p, 0) for p, s in entries)
        if left >= 0:
            assignments[sites] = left
    return assignments


def answer(placements, names, line):
    if not placements:
        return ("conflict",)
    if line not in names:
        return ("absent",)
    values = {mu[names.index(line)] for mu in placements}
    if len(values) == 1 and None not in values:
        return ("fixed", values.pop())
    return ("open",)


def verify(events, d, states=None):
    placements = oracle.placements(events, d)
    names = sorted({e[1] for e in events if e[0] == "read"})
    for alarms in (True, False):
        if not alarms and not placements:
            continue    # There is no truthful-only duty on an impossible continuation.
        state = (states[alarms] if states is not None else begin(d, alarms).after(events))
        expected = oracle.expected(events, d, alarms)
        assert state.fields() == expected, (events, d, alarms, state, expected)
        assert expand(state.fields()) == placements, (events, d, alarms)
        for line in names + ["absent"]:
            assert state.answer(line) == answer(placements, names, line), (events, line)
    return bool(placements)


def through_five(d):
    stack = [((), (begin(d, False), begin(d, True)))]
    truth_states, alarm_states = set(), set()
    totals = [0] * 6
    legal = [0] * 6
    minimum = d
    while stack:
        events, states = stack.pop()
        h = len(events)
        totals[h] += 1
        lawful = verify(events, d, states)
        alarm_states.add(states[True])
        if lawful:
            truth_states.add(states[False])
            minimum = min(minimum, states[False].K, states[True].K)
            legal[h] += 1
        if h < 5:
            restored = tuple(detached(t) for t in states)
            assert restored == states and all(t is not r for t, r in zip(states, restored))
            states = restored
            for e in ALPHABET:
                stack.append((events + (e,), tuple(t.take(e) for t in states)))
    assert sum(totals) == 9331
    return dict(d=d, transitions_from_decoded_fields_per_service=sum(totals)-1, by_length=totals, lawful_by_length=legal,
                alarm_states_including_reached_conflict=len(alarm_states),
                truthful_states_on_lawful_records=len(truth_states), lowest_K=minimum)


def representatives(d, names=("X", "Y")):
    """One lawful prefix per alarm description on the specified line set."""
    cases = {}
    for h in range(len(names), 5):
        for word in product(ALPHABET, repeat=h):
            if {e[1] for e in word if e[0] == "read"} != set(names):
                continue
            key = oracle.expected(word, d, True)
            if key is not None and key not in cases:
                cases[key] = word
    return list(cases.values())


def name_regression():
    name = chr(0xd800) + chr(0xdc00)
    for alarms in (False, True):
        initial = begin(0, alarms).take(("read", name, 0))
        restored = detached(initial)
        assert restored == initial and restored.answer(chr(0x10000)) == ("absent",)
        assert restored.after((("move", "P"), ("read", name, 1))).answer(name) == ("fixed", "P")


if __name__ == "__main__":
    name_regression()
    print(json.dumps([through_five(d) for d in range(3)], indent=2))

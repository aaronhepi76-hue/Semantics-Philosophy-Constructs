"""Physical schedules, earliest links, a new name and use after isolation."""
from dataclasses import asdict
from itertools import product, permutations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import delay
from connections import ABSENT, CONFLICT, OPEN, Result, Starts
from switches import CUTS, Inlet, example, run, send
from later import Sum, Binding, Actuator, parse, terrain
from memory_cases import separate


def fixed(place):
    return Result("fixed", place)


def actual_options(events, distinct=True):
    """Reconstruct on demand from the whole record by independent queue replay.

    None means an unoperated site, independently selectable for each line.
    No hidden reversals are admitted in this calculation.
    """
    words = sorted({e[1] for e in events if e[0] == "read"})
    motors = sorted({e[1] for e in events if e[0] == "move"})
    allowed = {}
    for w in words:
        bits = tuple(e[2] for e in events if e[:2] == ("read", w))
        allowed[w] = []
        for p in [*motors, None]:
            schedule = "".join("t" if e == ("move", p) else
                               "r" if e[:2] == ("read", w) else "." for e in events)
            if bits in delay._samples(schedule):
                allowed[w].append(p)
    fits = []
    for choice in product(*(allowed[w] for w in words)):
        used = [p for p in choice if p is not None]
        if not distinct or len(used) == len(set(used)):
            fits.append(dict(zip(words, choice)))
    return fits


def on_demand(events, distance, track):
    """A rival may reconstruct every start. No address transmission is used."""
    fits = actual_options(events)
    if not fits:
        return CONFLICT
    destinations = set()
    for assignment in fits:
        p = assignment["W"]
        for _ in range(distance):
            p = track.next.get(p)
        destinations.add(p)
    if len(destinations) == 1 and None not in destinations:
        return fixed(destinations.pop())
    return OPEN


def contact_records():
    answer = dict(first=fixed("R"), second=fixed("P"), open=OPEN, conflict=CONFLICT)
    stored = {}
    common = set()
    counts = {}
    for case in CUTS:
        b = example(case, extra=case == "conflict")
        common.add(separate(b.contacts))
        r = run(b.contacts)
        d = r.address("W")
        assert d == answer[case]
        # All controls, last reported values, numbers of changes and counts
        # are identical. The last action is always P.
        assert r._count == dict.fromkeys("PQR", 2)
        assert {w: (line.bit, line.changes) for w, line in r._lines.items()} == {
            "X": (0, 2), "Y": (0, 2), "W": (1, 1)}
        assert set(r.possibilities()["W"]) == set("PQR")
        if d != CONFLICT:
            assert r.address("X") == r.address("Y") == OPEN
        joint = actual_options(b.contacts)
        counts[case] = len(joint)
        assert {a["W"] for a in joint} == r.hand_over(True)["W"].known
        assert {a["W"] for a in actual_options(b.contacts, False)} == set("PQR")
        for world in joint:
            # Each admitted placement can produce precisely the observed
            # contacts in this bench, even with the same sampling policy.
            assert example(case, drivers=world).contacts == b.contacts
        for mask in product((0, 1), repeat=3):
            changed = {w for w, bit in zip("XYW", mask) if bit}
            e = example(case, extra=case == "conflict", reversed_lines=changed)
            assert run(e.contacts).hand_over() == r.hand_over()
        stored[case] = dict(contacts=b.contacts, hidden=b.hidden, samples=b.samples,
                            actual=b.drivers, local=r.possibilities(), feasible=joint,
                            direction=asdict(d), allowing_one=asdict(run(b.contacts, 1).address("W")))
    assert len(common) == 1 and counts == dict(first=2, second=2, open=6, conflict=0)
    return stored


def misdirection():
    true = example("first")
    unreported = example("first", outside=True)
    ordinary = run(unreported.contacts)
    relaxed = run(unreported.contacts, 1)
    assert unreported.contacts == true.contacts
    assert ordinary.address("W") == fixed("R") and unreported.drivers["W"] == "U"
    assert relaxed.address("W") == OPEN and relaxed.hand_over(True)["W"].elsewhere
    relayed = example("first", displaced={"W": "other-object"})
    assert relayed.contacts == true.contacts and relayed.samples == true.samples
    assert relayed.at["W"] != true.at["W"] and relayed.drivers["W"] == "R"
    return dict(zero_grant="R", actual_with_omission="U", unreported=unreported.hidden,
                one_grant=asdict(relaxed.address("W")), same_record=True,
                indicators=[true.at["W"], relayed.at["W"]], driver_for_both="R")


def changing_names():
    checks = 0
    for a, b in product(permutations("PQR"), permutations("XYW")):
        pc = dict(zip("PQR", ("arm-" + x for x in a)))
        wc = dict(zip("XYW", ("label-" + x for x in b)))
        for case, answer in (("first", "R"), ("second", "P")):
            inlet = Inlet()
            for tag, name, *args in example(case).contacts:
                name = (pc if tag == "move" else wc)[name]
                send(inlet, (tag, name, *args))
            r = inlet.receiver
            assert r.address(wc["W"]) == fixed(pc[answer])
            before = r.hand_over(True)
            send(inlet, ("read", wc["W"], 1))  # repetition
            assert r.hand_over(True) == before
            assert r.address("new") == ABSENT
            send(inlet, ("read", "new", 0))
            send(inlet, ("move", "new-motor"))
            assert r.address("new") == OPEN and r.address(wc["W"]) == fixed(pc[answer])
            assert "new-motor" not in r.possibilities()[wc["W"]]
            send(inlet, ("read", "new", 1))
            # X, Y and W already occupy all three original controls.
            assert r.address("new") == fixed("new-motor")
            checks += 1
    return checks


class ReplaceReturn(Sum):
    """Examiner changes only the response after calculation, before binding."""
    def finish(self):
        self.original = super().finish()
        return 3 - self.original


class Field:
    def __init__(self, different):
        self.different = different
        self.visits = []

    def __getitem__(self, site):
        self.visits.append(site)
        return int(self.different and site in "AJ")


def use(publication, phrase, movement, instrument, different=False, replace=None):
    """Only a publication enters from early activity. Deliveries are detached."""
    writer = Binding(publication)
    publication.clear()
    assert not writer.delivery()
    assertion = parse(phrase, instrument)
    writer.apply(assertion, movement)
    results = writer.delivery()
    target = assertion.target
    assert set(results) == {target}
    before = results[target]
    actuator = Actuator(results)
    results.clear()
    del writer
    if replace is not None:
        actuator._cells[target] = fixed(replace)
    field = Field(different)
    response = actuator.look(target, field)
    assert field.visits == ([] if isinstance(response, Result) else
                            [actuator.address(target).site])
    return before, field.visits, response


def interventions():
    base = []
    tested = equal_readings = 0
    for case, address, other in (("first", "R", "P"), ("second", "P", "R")):
        record = example(case).contacts
        for count in (1, 2):
            expression = " + ".join(["1"] * count)
            phrase = f"W steps {expression} to Dax"
            track = terrain()
            destination = track.follow(address, count)
            opposite = track.follow(other, count)
            opposite_count = track.follow(address, 3 - count)
            assert len({destination, opposite, opposite_count}) == 3
            for rich in (False, True):
                early = run(record).hand_over(rich)
                assert "Dax" not in early
                for different in (False, True):
                    correct = use(early.copy(), phrase, track, Sum(), different)
                    assert correct[:2] == (fixed(destination), [destination])
                    # The same word assertion reaches all versions.
                    omitted = {k: v for k, v in early.items() if k != "W"}
                    assert use(omitted, phrase, track, Sum()) == (OPEN, [], OPEN)
                    assert use({}, phrase, track, Sum()) == (OPEN, [], OPEN)
                    edit = early.copy()
                    edit["W"] = Starts(frozenset([other]), False) if rich else fixed(other)
                    changed = use(edit, phrase, track, Sum(), different)
                    assert changed[:2] == (fixed(opposite), [opposite])
                    assert (changed[2] != correct[2]) == different
                    equal_readings += not different
                    # The independent calculation has only the original contacts.
                    assert on_demand(record, count, track) == fixed(destination)
                    # Changing only the late address affects exposure but
                    # leaves the newly written position unchanged.
                    redirected = use(early.copy(), phrase, track, Sum(), different, opposite)
                    assert redirected == (correct[0], changed[1], changed[2])
                    calculator = ReplaceReturn()
                    numeric = use(early.copy(), phrase, track, calculator, different)
                    assert calculator.original == count
                    assert numeric[:2] == (fixed(opposite_count), [opposite_count])
                    assert use(early.copy(), phrase, track, Sum(), different) == correct
                    tested += 1
            base.append(dict(history=case, assertion=phrase, W=address, visit=destination,
                             other_W=opposite, other_return=opposite_count))
    assert tested == 16 and equal_readings == 8
    return dict(examples=base, variations=tested, new_visit_same_reading=equal_readings)


def converge():
    results = []
    for case in CUTS:
        events = example(case, extra=case == "conflict").contacts
        phrase = "W steps 1 + 1 to Dax"
        for merge in (False, True):
            track = terrain(merge)
            coarse = use(run(events).hand_over(), phrase, track, Sum())
            full = use(run(events).hand_over(True), phrase, track, Sum())
            reconstructed = on_demand(events, 2, track)
            assert full[0] == reconstructed
            if case == "open" and merge:
                assert coarse == (OPEN, [], OPEN) and full[:2] == (fixed("D"), ["D"])
            else:
                assert coarse == full
            results.append(dict(history=case, converge=merge, status_only=asdict(coarse[0]),
                                starts_carried=asdict(full[0]), direct=asdict(reconstructed)))
    # The two definite cases merge at D, but a genuinely unseen source U
    # is possible under one extra reversal. The known paths no longer suffice.
    open_world = run(example("first", outside=True).contacts, 1).hand_over(True)
    assert open_world["W"].elsewhere
    assert use(open_world, phrase, terrain(True), Sum()) == (OPEN, [], OPEN)
    return results


if __name__ == "__main__":
    print(json.dumps(dict(early=contact_records(), misdirection=misdirection(),
                          renamings=changing_names(), later=interventions(),
                          merge=converge()), indent=2, sort_keys=True))

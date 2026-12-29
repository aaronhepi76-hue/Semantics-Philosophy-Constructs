"""The examiner sees the events. The part moving gets the sealed values only."""
from dataclasses import asdict
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from apparatus import Handover, integrated, evaluate, transduce
from rail import MOTOR, RAIL, Engine
from exposure import SOURCES, deliver, material, sample, strip
from arrivals import receive
from selection import select
from survive import disjoint


def check_move(move, start, expected):
    assert move["destination"] == expected
    if expected is None:
        assert not move["contact"] and move["position"] == start
        assert move["reference"] is move["value"] is None
        assert move["route"][1]["incoming"][0] == "hold"
        return
    assert move["contact"] and move["position"] == expected
    step = 1 if expected > start else -1
    assert move["path"] == list(range(start, expected + step, step))
    use, cell = move["route"][:2]
    assert use["part"] == "reference" and use["symbol"] == str(move["reference"])
    assert use["to"] == [cell["part"], "read"]
    assert cell["part"] == "slot " + use["symbol"]
    assert cell["symbol"] == str(move["value"])
    assert cell["incoming"] == ["read", move["phase"]]


def pair(packet, expected, before=(), between=(), reroute=None):
    rail = Handover.unpack(packet).connect()

    def apply(edits):
        changes = []
        for key, value in edits:
            if key == "reference":
                changes.append(rail.bind(value))
            elif key == "sum":
                changes.append(rail.set_total(value))
            else:
                changes.append(rail.store(key, value))
        return changes

    first = apply(before)
    outward = rail.move("out", reroute)
    second = apply(between)
    returning = rail.move("back")
    check_move(outward, 0, expected[0])
    check_move(returning, outward["position"], expected[1])
    return dict(before=first, outward=outward, between=second, returning=returning)


def ordinary():
    # The examiner compares the actual history after the handover.
    controls = (("second", 1, (27, 20)), ("first", 1, (17, 10)),
                ("other_B", 1, (17, 10)), ("eight", 1, (18, 10)),
                ("other_A", 1, (None, None)), ("open", 1, (None, None)),
                ("second", -1, (13, 20)), ("first", -1, (3, 10)),
                ("separate", 1, (None, None)), ("copy", 1, (27, 20)))
    rows = []
    for case, sign, expected in controls:
        queues, cap = sample(case, sign)
        labelled = deliver(queues)
        active, _ = receive(labelled, cap)
        normal = active.transfer()
        alternative, _ = sample(case, sign, alternate=True)
        varied, _ = receive(deliver(alternative), cap)
        assert normal == varied.transfer() and active.link == varied.link
        assert queues["C"] != alternative["C"]
        assert integrated(labelled, cap) == expected
        action = pair(normal, expected)
        assert active.link.reference == action["outward"]["reference"]
        source, mask = SOURCES[case]
        index = next(i for i, w in enumerate(queues["B"]) if w in ("add", "subtract"))
        event = mask[1][index]
        a_events = [p for p in mask[0] if source[p-1] == "a"]
        actual = a_events.index(event)+1 if event in a_events else None
        if active.link.reference is not None:
            assert (actual != active.link.reference) == (case == "copy")
        if case == "separate":
            assert actual is None and active.link.missing
        rows.append(dict(case=case, cap=cap, source=source, mask=mask,
                         actual_entry=actual, words=queues["B"], terms=queues["C"],
                         evaluations=[evaluate(t) for t in queues["C"]],
                         same_value_terms=alternative["C"],
                         link=asdict(active.link), handover=json.loads(normal),
                         destinations=expected))
    assert rows[0]["handover"] == rows[-1]["handover"]
    assert sample("second")[0] == sample("copy")[0]
    return rows


def changed_after_transfer():
    streams, cap = sample("second")
    receiver, _ = receive(deliver(streams), cap)
    packet = receiver.transfer()
    del receiver, streams
    assert json.loads(packet) == [[10, 20], 1, 7, 2]
    records = {}
    for title, before, between, redirect, expected in (
            ("unchanged", (), (), None, (27, 20)),
            ("exchange", (("reference", 1),), (), None, (17, 10)),
            ("exchange_between", (), (("reference", 1),), None, (27, 10)),
            ("restore", (("reference", 1), ("reference", 2)), (), None, (27, 20)),
            ("suppress", (("reference", None),), (), None, (None, None)),
            ("suppress_return", (), (("reference", None),), None, (27, None)),
            ("suppress_then_restore", (("reference", None),), (("reference", 2),), None, (None, 20)),
            ("reroute", (), (), 17, (17, 20)),
            ("write_selected", ((2, 19),), (), None, (26, 19)),
            ("write_other", ((1, 11),), (), None, (27, 20)),
            ("write_between", (), ((2, 19),), None, (27, 19)),
            ("change_total", (("sum", 8),), (), None, (28, 20)),
            ("restore_total", (("sum", 8), ("sum", 7)), (), None, (27, 20))):
        records[title] = pair(packet, expected, before, between, redirect)
    for key in ("restore", "restore_total"):
        for leg in ("outward", "returning"):
            assert records[key][leg] == records["unchanged"][leg]
    a = records["reroute"]["outward"]["route"]
    assert a[2]["send"] == ["seek", "27"] and a[3]["incoming"] == ["seek", "17"]
    return dict(packet=json.loads(packet), cases=records)


def value_motor(address):
    # A distinct one-way actuator. It has no reference or choice of slot.
    m = Engine()
    m.add("one", MOTOR, RAIL)
    m.offer("one", "seek", str(address))
    readings = []
    for _ in range(len(RAIL)+1):
        event = m.step("one")
        if event.incoming is None:
            readings.append(int(event.symbol))
        if event.send:
            assert event.send == ("contact", str(address))
            return readings
    raise AssertionError("motor failed to reach the value")


def control():
    # The distribution of private values changes no mark or link.
    queues, cap = sample("open", positions=(10, 10))
    device, _ = receive(deliver(queues), cap)
    assert device.value_only() == 17
    assert device.link.status == "open" and device.link.entries == (1, 2)
    pair(device.transfer(), (None, None))
    raw = material(terms=("3-1", "3-1", "3-1"))
    conflict, _ = receive(deliver(raw), 5)
    assert conflict.link.status == "conflict"
    pair(conflict.transfer(), (None, None))
    assert transduce(strip(8, 1)) == (None, None)
    assert transduce(strip(8, 2)) == transduce(strip(8, 3)) == ("a", 8)
    path = value_motor(device.value_only())
    assert path == list(range(18))
    return dict(common_value_action=device.value_only(), path_without_a_reference=path,
                same_position_link=asdict(device.link), impossible_link=asdict(conflict.link))


def more_slots():
    result = []
    for r in range(2, 9):
        values = tuple(3*i for i in range(1, r+1))
        for j in range(1, r+1):
            words, world = disjoint(r, j, 0)
            slot = select(words, len(world)).reference
            # An independent consumer with the indicated values.
            p = Handover(values, 1, 7, slot).packet()
            actual = pair(p, (values[j-1]+7, values[j-1]))
            assert actual["outward"]["reference"] == j
            result.append(dict(entries=r, blind=words[2], slot=slot,
                               destinations=[actual[k]["destination"] for k in ("outward", "returning")]))
    return result


if __name__ == "__main__":
    print(json.dumps(dict(ordinary=ordinary(), interventions=changed_after_transfer(),
                          controls=control(), supplied_values_for_more_slots=more_slots()),
                     indent=2, sort_keys=True))

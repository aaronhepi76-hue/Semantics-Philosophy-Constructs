"""Examiner. No source, hidden correspondence or test case arrives at the actuator."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipient import Machine, seal, start, integrated
from exposures import sequence, ordinary, truth


def show(values):
    return sorted(x+1 for x in values if x is not None) + (["none"] if None in values else [])


def move(packet, before=None, between=None):
    rail = start(packet)
    write = None if before is None else rail.store(*before)
    first = rail.move("out")
    edit = None if between is None else rail.store(*between)
    last = rail.move("back")
    for phase in (first, last):
        selected = phase["reference"]
        if selected is None:
            assert phase["destination"] is None and not phase["contact"]
        else:
            cell = phase["route"][1]
            assert phase["position"] == phase["destination"]
            assert cell["incoming"] == ["read", phase["phase"]]
            assert cell["part"] == "slot " + str(selected)
            assert cell["symbol"] == str(phase["value"])
    return (first["destination"], last["destination"]), dict(before=write, first=first, between=edit, last=last)


def run(case="first", *, direction="up", larger=False, fourth=12, mode="separate",
        changes=None, connected=True, offered=None, bind=None, before=None, between=None):
    deliveries = sequence(ordinary(case, direction, larger, fourth), mode)
    state = Machine(8)
    operations = []
    for pin, raw in deliveries:
        value = (changes or {}).get(len(operations)+1) if pin == "C" else None
        report = state.take(pin, raw, value, connected)
        if report is not None:
            operations.append(report)
    relation = state.calculate()
    operands = state.operands()
    arriving = relation if offered is None else frozenset(offered)
    packet = seal(operands, arriving)
    # Editing a sealed reference is distinct from replacing a calculated set.
    received = json.loads(packet)
    if bind is not None:
        received[3] = bind
    del state
    destinations, path = move(json.dumps(received), before, between)
    if changes is None and connected and offered is bind is before is between is None:
        assert integrated(deliveries) == destinations
    # Source and old inputs for these comparisons remain with the examiner.
    actual = truth(case)
    return dict(case=case, order=mode, examiner=actual, arithmetic=operations,
                result=show(relation), supplied_to_selection=show(arriving),
                sent=json.loads(packet), rail_receives=received,
                destinations=destinations, use=path)


def verify():
    tests = [
        ("first", {}, (22, 12)),
        ("second", dict(case="second"), (28, 18)),
        ("larger", dict(larger=True), (24, 12)),
        ("direction", dict(direction="down"), (2, 12)),
        ("position", dict(fourth=11), (21, 11)),
        ("other_position", dict(case="second", fourth=11), (28, 18)),
        ("stored", dict(before=(4, 11)), (21, 11)),
        ("stored_other", dict(case="second", before=(4, 11)), (28, 18)),
        ("between", dict(between=(4, 11)), (22, 11)),
        ("sealed", dict(bind=7), (28, 18)),
        ("selection", dict(offered={6}), (28, 18)),
        ("reverse_selection", dict(case="second", offered={3}), (22, 12)),
        ("open", dict(offered={3, 6}), (None, None)),
        ("missing", dict(offered={3, None}), (None, None)),
        ("absent", dict(offered={None}), (None, None)),
        ("conflicting", dict(offered=set()), (None, None)),
        ("less_context", dict(case="less"), (None, None)),
        ("two_returns", dict(changes={4: 1, 6: 2}), (28, 18)),
        ("first_return", dict(changes={1: 4}), (24, 12)),
        ("last_return", dict(changes={6: 4}), (24, 12)),
        ("same_amount_conflict", dict(changes={3: 1, 4: 2, 5: 2, 6: 2}), (None, None)),
        ("without_feedback", dict(connected=False), (None, None)),
        ("restored", dict(connected=True), (22, 12)),
    ]
    results = {}
    for name, settings, expected in tests:
        row = run(**settings)
        assert row["destinations"] == expected, (name, row)
        results[name] = row
    a = results["first"]
    b = results["second"]
    assert a["result"] == [4] and b["result"] == [7]
    for case in (a, b):
        assert case["result"] == [case["examiner"]["physical_partner"]]
        for order in ("reverse", "alternate"):
            control = run(case["case"], mode=order)
            assert dict(control, order=case["order"]) == case
    for original, changed in ((a, results["stored"]), (b, results["stored_other"])):
        for key in ("examiner", "arithmetic", "sent", "rail_receives"):
            assert original[key] == changed[key]
        assert changed["use"]["before"]["incoming"] == ["store", "11"]
        assert changed["use"]["before"]["part"] == "slot 4"
    assert results["restored"] == a
    assert {4, 5} <= set(results["less_context"]["result"])
    assert results["selection"]["sent"] == b["sent"]
    assert results["reverse_selection"]["sent"] == a["sent"]
    assert results["sealed"]["sent"] == a["sent"]
    assert results["sealed"]["rail_receives"] == b["rail_receives"]

    def field(row, name):
        return tuple(x[name] for x in row["arithmetic"])

    def receipts(row):
        return tuple(sequence[-1] for sequence in field(row, "received"))

    double = results["two_returns"]
    assert receipts(a) == (2, 1, 2, 2, 1, 2)
    assert receipts(double) == receipts(b) == (2, 1, 2, 1, 2, 2)
    assert field(double, "external") == field(a, "external") != field(b, "external")
    assert double["sent"] == b["sent"] and double["examiner"] == a["examiner"]
    assert field(a, "term")[4] == "1+0" and field(double, "term")[4] == "1+1"
    for key in ("first_return", "last_return"):
        assert field(results[key], "term") == field(a, "term")
        assert field(results[key], "emitted") == field(a, "emitted")
        assert field(results[key], "mark") == field(a, "mark")
        assert results[key]["sent"] == results["larger"]["sent"]
    assert receipts(results["without_feedback"]) == (2, 1, 1, 2, 1, 1)
    assert receipts(results["same_amount_conflict"]) == (2, 1, 1, 2, 2, 2)
    assert results["same_amount_conflict"]["result"] == results["without_feedback"]["result"] == []
    return results


def prefix():
    cuts = {}
    for case in ("first", "second"):
        module = Machine(8)
        for item in sequence(ordinary(case))[:-1]:
            module.take(*item)
        assert module.arithmetic.count == 5
        result = module.calculate()
        assert result == {3, 4, 5, 6}
        try:
            module.operands()
        except ValueError:
            cuts[case] = dict(comparison=show(result), amount_ready=False)
        else:
            raise AssertionError("unexpected motor transfer on a partial private operand")
    return cuts


if __name__ == "__main__":
    print(json.dumps(dict(verify(), prefixes=prefix()), indent=2, sort_keys=True))

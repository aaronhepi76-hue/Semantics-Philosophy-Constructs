"""Replay the outside check in agenda/before-a-row.md. Run python3 -ISB outside.py.

The examiner permutes distinct physical events. Only receipts reach the device.
Each inventory has one pulse per wire and one rise per switch, with the extra
drop and rise explicitly listed in the reset example. The reference readings
in the examples are separate emissions, independent of the wire pulses.
"""

from collections import Counter
from itertools import permutations, product
import json
from math import factorial


def failure(events, reset=False):
    """First local obstruction. No rule consults the order of the two ends."""
    up, travelling, ready = set(), set(), set()
    for token in events:
        act, item = token[0], token[1:]
        if act == "+":
            assert item not in up
            up.add(item)
        elif act == "-":
            if not reset or item != "M" or item not in up:
                return "forbidden drop"
            up.remove(item)
            reset = False
        elif act == "!":
            if item[0] not in up:
                return "source down at release"
            if item in ("L1", "R3"):
                ready.add(item)
            else:
                travelling.add(item)
        elif act == ">":
            if item not in travelling:
                return "passage before release"
            if item[1] in up:
                return "destination up at passage"
            travelling.remove(item)
            ready.add(item)
        elif act == "@":
            if item == "T2":  # independent test contact
                continue
            if item not in ready:
                return "premature receipt"
            ready.remove(item)
        else:
            raise ValueError(token)
    assert not travelling and not ready
    return None


def order(events, act):
    return tuple(token[1:] for token in events if token.startswith(act))


def inventory(switches, wires):
    return (["+" + x for x in switches]
            + [act + wire for wire in wires for act in "!>@"])


def enumerate_line(wires):
    """Try all 9! orders, including physically impossible orders within a pulse."""
    failures, legal, releases = Counter(), Counter(), Counter()
    witnesses = {}
    for events in permutations(inventory("LMR", wires)):
        reason = failure(events)
        if reason:
            failures[reason] += 1
            continue
        rises = "".join(order(events, "+"))
        passed, received = order(events, ">"), order(events, "@")
        releases[order(events, "!")] += 1
        legal[rises, passed, received] += 1
        if passed != received:
            witnesses.setdefault(rises, " ".join(events))

    # Predictions are checked only after generation. Keep a reverse-delivery
    # witness for each possible rise order, including both one-wire reversals.
    assert failures.total() + legal.total() == factorial(9)
    predicted = {("LM", "MR"): {"LMR"}, ("ML", "RM"): {"RML"},
                 ("LM", "RM"): {"LRM", "RLM"}, ("ML", "MR"): {"MLR", "MRL"}}
    assert {r for r, p, a in legal} == set(witnesses) == predicted[wires]
    for rises in witnesses:
        assert {a for r, p, a in legal if r == rises} == {wires, wires[::-1]}
    if len(witnesses) == 1:
        chain = wires if wires[0] == "LM" else wires[::-1]
        assert {p for r, p, a in legal} == {chain}
        assert set(releases) == {chain}
    return {
        "tried": failures.total() + legal.total(),
        "first_obstruction": dict(failures),
        "legal": legal.total(),
        "release_orders": {" ".join(pair): n for pair, n in releases.items()},
        "receipts_opposite_passages": sum(n for (r, p, a), n in legal.items() if p != a),
        "counts_by_rises_passages_receipts": {
            f"{r} / {' '.join(p)} / {' '.join(a)}": n
            for (r, p, a), n in sorted(legal.items())
        },
        "opposite_receipt_examples_by_rises": witnesses,
    }


def matched_histories():
    """Use actual wire names in each schedule. Project only at the inlets."""
    common = {"LM": "LM", "MR": "MR"}
    split = {"LX": "LM", "YR": "MR"}
    reversed_input = {"ML": "LM", "MR": "MR"}
    cases = [
        ("ordinary", common, "+L !LM >LM +M !MR >MR +R"),
        ("reset", common, "+M !MR >MR +R -M +L !LM >LM +M"),
        ("split", split, "+Y !YR >YR +R +L !LX >LX +X"),
        # With intact direction coding the first receipt would instead be ML.
        ("first_inlet_reversed", reversed_input, "+M !MR >MR +R !ML >ML +L"),
    ]
    records = {}
    for name, ports, prefix in cases:
        left, right = ports
        events = (prefix + f" !L1 !R3 @L1 @R3 @{left} @{right} @T2").split()
        switches = "LXYR" if name == "split" else "LMR"
        required = inventory(switches, ports) + "!L1 !R3 @L1 @R3 @T2".split()
        if name == "reset":
            required.extend(("-M", "+M"))
            assert failure(events) == "forbidden drop"
        assert Counter(events) == Counter(required)
        assert failure(events, reset=(name == "reset")) is None
        ends = "".join(x for x in order(events, "+") if x in ("L", "R"))
        received = [ports.get(item, item) for item in order(events, "@")]
        assert ends == ("LR" if name == "ordinary" else "RL")
        assert received == ["L1", "R3", "LM", "MR", "T2"]
        records[name] = {
            "wire_to_inlet": ports,
            "schedule": " ".join(events),
            "end_rises": ends,
            "passages": " ".join(order(events, ">")),
            "delivered": " ".join(received),
        }
    return records


def main():
    print(json.dumps({
        "key": "+ rise, - drop, ! release, > passage, @ receipt. XY goes from X to Y.",
        "readings": "L1 and R3 are endpoint strengths. T2 is a separate test.",
        "ordinary_one_pulse_per_wire": {
            " ".join(wires): enumerate_line(wires)
            for wires in product(("LM", "ML"), ("MR", "RM"))
        },
        "matched_histories": matched_histories(),
    }, indent=2))


if __name__ == "__main__":
    main()

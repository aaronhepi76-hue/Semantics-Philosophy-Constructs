"""Independent four-site replay of agenda/returning-use/one-number.md and amendments.

Run python3 -ISB number_reference.py. Only the examiner sees the predictions,
block positions and diagnostic edits. All numerators are three times D.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from typing import NamedTuple


SITES = "ABCS"
PAIRS = tuple(a + b for a, b in combinations(SITES, 2))
PREP = "ABC SC A ?S".split()
WORD = ("C S?A ACS C S?A AC C C?A AS AS AS C S?A "
        "ACS ACS ACS C C?A AS C CS?A C S?B").split()
VARIANT = WORD[:-4] + "C S?A C CS?B".split()
READS = (2, 5, 8, 13, 18, 21, 23)
ROUNDS = 12
THIRD = F(1, 3)
REMOVE = {"AS": F(-1)}
EXCHANGE = {"AS": -THIRD, "AC": THIRD, "BC": -THIRD, "BS": THIRD}


# Exact field. Readouts are recorded separately from the state.
class State(NamedTuple):
    q: dict
    last: str


def total(q, site):
    return sum(v for edge, v in q.items() if site in edge)


def step(state, contact, withhold=()):
    high, _, middle = contact.partition("?")
    q, last = state
    inputs = {}
    for i in middle:
        arrivals = [j for j in last if j != i and (j, i) not in withhold]
        weight = sum((q["".join(sorted((i, j)))] for j in arrivals), F(0))
        inputs[i] = len(arrivals) * total(q, i) - 3 * weight
    pulses = "".join(i for i in SITES if i in high or inputs.get(i, 0) > 0)
    out = q.copy()
    for i, j in combinations(pulses, 2):
        out[i + j] += F(1, len(pulses) - 1)
    return State(out, pulses), inputs


def run(start, contacts):
    history = []
    state = start
    for contact in contacts:
        state, inputs = step(state, contact)
        history.append((state, inputs))
    return history


def adjust(state, delta, sign=1):
    q = {e: v + sign * delta.get(e, 0) for e, v in state.q.items()}
    assert min(q.values()) >= 0
    return State(q, state.last)


# Predictions in half units. Each row gives the six A inputs and the next one.
# The last ordinary row is the new entrance after the changed first block.
ROWS = {
    1: (1, 2, 0, 6, 5, 3, 2),
    2: (2, 3, 1, 3, 2, 0, 0),
    0: (0, -1, -5, 1, 0, 2, 1),
    -1: (-1, -2, -6, 0, -3, -1, -1),
    5: (5, 6, 4, 6, 5, 3, 2),
}
# Keyed by round, counting from one. Each change removes one unit of x.
ALTERED = {
    1: (1, 0, -4, 2, 1, -1, -1),
    2: (2, 1, -1, 5, 4, 2, 1),
    3: (0, -1, -5, 1, -2, 0, 0),
}


def forecast(reached, cancel=None, exchange=False, variant=False):
    x = 1 if "A" in reached else -1
    y = 1 if "B" in reached else -1
    predictions = []
    for r in range(1, ROUNDS + 1):
        a = ROWS[x]
        if r == cancel or (exchange and r == 2):
            a = ALTERED[r]
        if exchange and r == 2:
            y += 2
        assert a[0] == x
        predictions.append(tuple(F(v, 2) for v in (*a[:6], y)))
        x = a[6]
        if variant and r == 1:
            x, y = 5, 0
        elif y > 0:
            y += 2
    return predictions


def check(label, start, history, predictions, variant=False, edit=None):
    """Check every input, pulse and pair increment, including silence and ties."""
    previous = start
    assert len(history) == len(WORD) * ROUNDS
    for r, expected in enumerate(predictions, 1):
        contacts = VARIANT if variant and r == 1 else WORD
        reads = dict(zip(READS, expected))
        for p, contact in enumerate(contacts, 1):
            index = (r - 1) * len(WORD) + p
            current, inputs = history[index - 1]
            high, _, site = contact.partition("?")
            want = {site: reads[p]} if site else {}
            assert inputs == want, (label, r, p, inputs, want)
            assert not site or previous.last == "C"
            active = set(high)
            if site and reads[p] > 0:
                active.add(site)
            assert set(current.last) == active, (label, r, p, current.last, active)
            for edge in PAIRS:
                gain = F(1, len(active) - 1) if set(edge) <= active else 0
                if edit and index == edit[0]:
                    gain += edit[1].get(edge, 0)
                observed = current.q[edge] - previous.q[edge]
                assert observed == gain, (label, r, p, edge, observed, gain)
            previous = current


def totals(state):
    return {i: total(state.q, i) for i in SITES}


def snapshot(state):
    return {"pulses": state.last, "Q": state.q, "T": totals(state),
            "x": total(state.q, "A") - 3 * state.q["AC"],
            "y": total(state.q, "B") - 3 * state.q["BC"]}


def record(history):
    a, b, a_bits, b_bits = [], [], [], []
    for offset in range(0, len(history), len(WORD)):
        block = history[offset:offset + len(WORD)]
        a.append(" ".join(str(v["A"]) for _, v in block if "A" in v))
        b.append(str(block[-1][1]["B"]))
        a_bits.append("".join(str(int("A" in s.last)) for s, v in block if "A" in v))
        b_bits.append(str(int("B" in block[-1][0].last)))
    return {"A": a, "A_pulses": " ".join(a_bits), "A_first": "".join(v[0] for v in a_bits),
            "B": " ".join(b), "B_pulses": "".join(b_bits)}


def main():
    # All forecasts precede any field steps.
    controls = {"intact": "AB", "miss_A": "B", "miss_B": "A", "miss_AB": "",
                "no_SC": ""}
    plans = {name: forecast(reached) for name, reached in controls.items()}
    edits = {
        "cancel_1": ("intact", 1, 2, REMOVE),
        "cancel_2": ("intact", 2, 2, REMOVE),
        "cancel_3": ("intact", 3, 13, REMOVE),
        "exchange": ("intact", 2, 2, EXCHANGE),
        "exchange_miss_B": ("miss_B", 2, 2, EXCHANGE),
    }
    for label, (base, r, _, delta) in edits.items():
        plans[label] = forecast(controls[base], r if delta == REMOVE else None,
                                exchange=(delta == EXCHANGE))
    plans["changed_contacts"] = forecast("AB", variant=True)

    blank = State(dict.fromkeys(PAIRS, F(0)), "")
    contacts = WORD * ROUNDS
    histories, starts, results = {}, {}, {}
    for name, reached in controls.items():
        prep = PREP if name != "no_SC" else ["ABC", "", "A", "?S"]
        prior, sender = run(blank, prep)[-1]
        assert sender == {"S": int(name != "no_SC")}
        assert prior.last == ("" if name == "no_SC" else "S")
        withheld = [("S", i) for i in "AB" if i not in reached and name != "no_SC"]
        start, receipt = step(prior, "S?AB", withheld)
        assert receipt == {i: int(i in reached) for i in "AB"}
        assert start.last == reached + "S"
        for e in PAIRS:
            expected = F(1, len(reached)) if set(e) <= set(start.last) else 0
            assert start.q[e] - prior.q[e] == expected
        starts[name] = start
        histories[name] = run(start, contacts)
        check(name, start, histories[name], plans[name])
        item = {"S_at_preparation": sender["S"], "receipt": receipt,
                "after_receipt": snapshot(start), **record(histories[name])}
        if withheld:
            low = "S?" + reached if reached else "S"
            alternative, _ = step(prior, low)
            assert alternative == start and run(alternative, contacts) == histories[name]
            restored, _ = step(prior, "S?AB")
            assert restored == starts["intact"] and run(restored, contacts) == histories["intact"]
            item.update(low_control=low, low_same_states=True, restored_to="intact")
        if name == "no_SC":
            # Blank in place of SC loses a CS unit. Making S low at ?S
            # instead keeps that unit and matches both interceptions.
            before_sc, _ = step(blank, "ABC")
            restored = run(before_sc, ["SC", "A", "?S", "S?AB"])[-1][0]
            assert restored == starts["intact"] and run(restored, contacts) == histories["intact"]
            low = run(before_sc, ["SC", "A", "", "S?AB"])[-1][0]
            assert low == starts["miss_AB"] and run(low, contacts) == histories["miss_AB"]
            assert adjust(start, {"CS": 1}) == low
            item.update(restored_to="intact", low_S_instead_of_omitting_SC="miss_AB")
        results[name] = item

    for label, (base, r, p, delta) in edits.items():
        n = (r - 1) * len(WORD) + p
        source = histories[base]
        original, inputs = source[n - 1]
        assert original.last == "AS"
        changed = adjust(original, delta)
        branch = source[:n - 1] + [(changed, inputs)] + run(changed, contacts[n:])
        check(label, starts[base], branch, plans[label], edit=(n, delta))
        restored = adjust(changed, delta, -1)
        assert restored == original and run(restored, contacts[n:]) == source[n:]
        if delta == EXCHANGE:
            assert totals(changed) == totals(original)
            assert (2 * (changed.q["AC"] - changed.q["AB"])).denominator != 1
        results[label] = {"round": r, "position": p, "edit_after_pulses": delta,
                          "before": snapshot(original), "after": snapshot(changed),
                          "restored_to": base, **record(branch)}

    changed = run(starts["intact"], VARIANT + contacts[len(WORD):])
    check("changed_contacts", starts["intact"], changed, plans["changed_contacts"], variant=True)
    ordinary = histories["intact"]
    assert all(changed[i][1] == ordinary[i][1] for i in range(len(WORD)))
    end = len(WORD) - 1
    assert totals(changed[end][0]) == totals(ordinary[end][0])
    # The different final pulses of block one are replaced by the same C.
    left, right = changed[end + 1][0], ordinary[end + 1][0]
    assert left.last == right.last == "C" and totals(left) == totals(right) and left.q != right.q
    assert run(changed[end - 4][0], contacts[end - 3:]) == ordinary[end - 3:]
    results["changed_contacts"] = {"first_block": " ".join(VARIANT),
                                   "ordinary_end": snapshot(ordinary[end][0]),
                                   "changed_end": snapshot(changed[end][0]),
                                   "restored_to": "intact", **record(changed)}
    print(json.dumps({"preparation": " ".join(PREP + ["S?AB"]), "block": " ".join(WORD),
                      "rounds": ROUNDS, "A_positions": READS[:-1], "B_position": READS[-1],
                      "histories": results}, indent=2, default=str))


if __name__ == "__main__":
    main()

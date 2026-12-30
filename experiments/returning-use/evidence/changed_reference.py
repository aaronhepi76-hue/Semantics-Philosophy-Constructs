"""Independent finite replay of agenda/returning-use/changed-cue.md and amendments.md.

Run python3 -ISB changed_reference.py. Predictions use the reduced changes in the
plan. The simulation uses only the field rule from papers/one-signal-two-uses.md.
All history alterations are external to that rule. A missing read is JSON null.
"""
import json
from fractions import Fraction
from itertools import combinations
from typing import NamedTuple

SITES = "ABCDS"
PREP = "BC BD AC AC AC AD SC CD CD".split()
BLOCK = "D ?S C?AB D S?A D DS?C C?B D?S".split()
ROUNDS = range(1, 13)
HALF = Fraction(1, 2)
READS = ((2, "S"), (3, "A"), (3, "B"), (5, "A"), (7, "C"), (8, "B"), (9, "S"))
SWAP = {"BC": -1, "DS": -1, "BS": 1, "CD": 1}
GAINS = {
    "-": {}, "D": {}, "C": {}, "S": {},
    "AC": {"AC": 1}, "BC": {"BC": 1}, "AS": {"AS": 1},
    "DS": {"DS": 1}, "BS": {"BS": 1}, "CD": {"CD": 1},
    "ABC": {"AB": HALF, "AC": HALF, "BC": HALF},
    "CDS": {"CD": HALF, "CS": HALF, "DS": HALF},
}


# Each state is a fresh table of unordered pairs and the last active sites.
class Step(NamedTuple):
    prior: tuple
    inputs: dict
    d: dict
    gain: dict
    result: tuple


def pair(i, j):
    return "".join(sorted((i, j)))


def row(q, i):
    return {j: q[pair(i, j)] for j in SITES if j != i}


def add(state, change):
    q, last = state
    updated = q.copy()
    for key, amount in change.items():
        updated[key] += amount
        if updated[key] < 0:
            raise ValueError((key, amount, q))
    return updated, last


def step(state, contact, withheld=()):
    q, last = state
    high, _, intermediate = contact.partition("?")
    inputs, d = {}, {}
    for i in intermediate:
        incoming = "".join(j for j in last if j != i and (j, i) not in withheld)
        inputs[i] = incoming
        weights = row(q, i)
        mean = sum(weights.values()) / len(weights)
        d[i] = 4 * sum(mean - weights[j] for j in incoming)
    active = "".join(sorted(high + "".join(i for i in d if d[i] > 0)))
    gain = {i + j: Fraction(1, len(active) - 1) for i, j in combinations(active, 2)}
    return Step(state, inputs, d, gain, add((q, active), gain))


# This forecast is computed before the first field step. No table is evolved here.
def predict(receipt, edit):
    a, b = int("A" in receipt), int("B" in receipt)
    t = sc = int(receipt != "absent")
    sd = sb = 0
    z = sc - 2 + int(bool(a or b))
    u, v = 2*b, -2 + b*(2*a - 1)  # B on DS and DSC just after receipt
    expected = {}
    for r in ROUNDS:
        first = t - 4*sd
        gate = z
        c = int(z > 0)
        t += a + 1
        sd += 1 - c*HALF
        sc += c*HALF
        z -= c
        eighth = v if c else u
        if r == 2:
            if edit in ("omit_C", "omit_C_cancel_BC", "omit_C_restore_BC"):
                eighth = u
            if edit in ("omit_D", "omit_S") or edit.endswith("low_B"):
                eighth = {"omit_D": -2, "omit_S": -6}.get(edit)
            if edit == "cancel_CD":
                z += 3*HALF
            if edit == "cancel_SC":
                z -= HALF
                t -= HALF
                sc -= HALF
        fired = int(eighth is not None and eighth > 0)
        if fired and not ((r == 1 and edit == "cancel_BC") or
                          (r == 2 and edit == "omit_C_cancel_BC")):
            z, u, v = z + 1, u + 2, v - 1
        ninth = t - 4*sc + fired*(t - 4*sb)
        if ninth > 0:
            sd += 1
            t += 1
        if r == 3 and edit in ("exchange", "ordinary"):
            z -= 4
            u -= 4
            sd -= 1
            sb += 1
            if edit == "ordinary":
                ninth = None  # CD forced. Same table predicted as for exchange.
        expected[r] = [first, 4*a if r == 1 else 0, 2*b if r == 1 else 0,
                       a*r, gate, eighth, ninth]
    return expected


def predicted_groups(values):
    first, a, b, use, gate, eighth, ninth = values
    receipt = ("A" if a > 0 else "") + ("B" if b > 0 else "") + "C"
    pair8 = ("B" if eighth is not None and eighth > 0 else "") + ("S" if ninth is None else "C")
    pair9 = "CD" if ninth is None else ("DS" if ninth > 0 else "D")
    return ["D", "S" if first > 0 else "-", receipt, "D", "AS" if use > 0 else "S",
            "D", "CDS" if gate > 0 else "DS", pair8, pair9]


def simulate(receipt="AB", edit="", low=False):
    state = ({"".join(p): Fraction(0) for p in combinations(SITES, 2)}, "")
    for word in PREP:
        if receipt == "absent" and word == "SC":
            word = ""
        state = step(state, word).result
    history = {}
    for r in ROUNDS:
        for k, word in enumerate(BLOCK, 1):
            here = r, k
            cut = ()
            if here == (1, 3) and receipt != "absent":
                if low:
                    word = "C?" + receipt if receipt else "C"
                else:
                    cut = [("S", i) for i in "AB" if i not in receipt]
            if here == (2, 7) and edit == "restore_BC":
                state = add(state, {"BC": 1})
            if here == (2, 8):
                if edit.startswith("omit_"):
                    cut = [(edit[5], "B")]
                if edit.endswith("low_B"):
                    word = "C"
            if here == (2, 9) and edit == "restore_SC":
                state = add(state, {"CS": HALF})
            if here == (3, 7) and edit in ("restore_CD", "omit_C_restore_BC"):
                state = add(state, {"CD": HALF} if edit == "restore_CD" else {"BC": 1})
            if r == 3 and k >= 8 and edit == "ordinary":
                word = {8: "S?B", 9: "CD"}[k]
            history[here] = step(state, word, cut)
            state = history[here].result
            if here == (1, 8) and edit in ("cancel_BC", "restore_BC"):
                state = add(state, {"BC": -1})
            if here == (2, 7) and edit in ("cancel_CD", "restore_CD", "cancel_SC", "restore_SC"):
                state = add(state, {"CD" if edit.endswith("CD") else "CS": -HALF})
            if here == (2, 8) and edit in ("omit_C_cancel_BC", "omit_C_restore_BC"):
                state = add(state, {"BC": -1})
            if here == (3, 9) and edit in ("exchange", "undo_exchange"):
                state = add(state, SWAP)
                if edit == "undo_exchange":
                    state = add(state, {key: -delta for key, delta in SWAP.items()})
    return history


def numbers(h, r):
    return [h[r, k].d.get(i) for k, i in READS]


def pulses(h, r):
    return " ".join(h[r, k].result[1] or "-" for k in range(1, 10))


def readings(h, rounds=ROUNDS):
    return [[r, *numbers(h, r), pulses(h, r)] for r in rounds]


def probe(state):
    q, _ = state
    totals = [sum(row(q, i).values()) for i in SITES]
    z = step((q, "D"), "?C").d["C"]
    u, v = [step((q, p), "?B").d["B"] for p in ("DS", "CDS")]
    return dict(table=q, totals=totals, last=state[1], z=z, DS=u, DSC=v)


def replay():
    receipts = ("AB", "A", "B", "", "absent")
    edits = ("cancel_BC", "restore_BC", "omit_C", "omit_C_cancel_BC", "omit_C_restore_BC",
             "omit_D", "omit_S", "low_B", "omit_C_low_B", "omit_D_low_B", "omit_S_low_B",
             "cancel_CD", "restore_CD",
             "cancel_SC", "restore_SC", "exchange", "undo_exchange", "ordinary")
    forecast = {s or "neither": predict(s, "") for s in receipts}
    forecast.update({e: predict("AB", e) for e in edits})
    groups = {(name, r): predicted_groups(values) for name, course in forecast.items()
              for r, values in course.items()}
    primary = {s or "neither": simulate(s) for s in receipts}
    altered = {e: simulate(edit=e) for e in edits}
    base = primary["AB"]
    differences = []

    def check(label, got, expected):
        if got != expected:
            differences.append(dict(test=label, observed=got, predicted=expected))

    gains = {}
    for name, h in {**primary, **altered}.items():
        for r in ROUNDS:
            check([name, r, "signed numerators"], numbers(h, r), forecast[name][r])
            for k, expected in enumerate(groups[name, r], 1):
                record = h[r, k]
                group = record.result[1] or "-"
                check([name, r, k, "pulses"], group, expected)
                check([name, r, k, "gain"], record.gain, GAINS[expected])
                gains[group] = record.gain

    at_receipt = {}
    for name, h in primary.items():
        s = h[1, 3]
        before, after = probe(s.prior), probe(s.result)
        x = [step((q, "D"), "?A").d["A"] for q, _ in (s.prior, s.result)]
        check([name, "before receipt"], [x[0], before["DS"], before["z"]],
              [0, 0, -2 if name == "absent" else -1])
        at_receipt[name] = [x[1], after["z"], after["DS"], after["DSC"]]
    check("immediately after receipt", at_receipt,
          {"AB": [1, 0, 2, -1], "A": [1, 0, 0, -2], "B": [0, 0, 2, -3],
           "neither": [0, -1, 0, -2], "absent": [0, -2, 0, -2]})
    controls = {}
    for s in ("A", "B", ""):
        name = s or "neither"
        h, contact = primary[name], simulate(s, low=True)
        same = all(h[p].result == contact[p].result for p in h)
        state = h[1, 3].prior
        reinstated = True
        for (r, k), reference in base.items():
            if (r, k) >= (1, 3):
                recovered = step(state, BLOCK[k-1])
                reinstated &= recovered == reference
                state = recovered.result
        check([name, "all states with low contact"], same, True)
        check([name, "receipt restored"], reinstated, True)
        controls[name] = dict(low_contact=readings(contact, [1])[0],
                              same_states=same, restored_receipt=reinstated)

    # Opposite incoming set from a neighbouring block at the identical row.
    cues = []
    for r in ROUNDS:
        s = base[r, 8]
        q, actual = s.prior
        neighbour = r+1 if r == 1 or (r % 2 == 0 and r < max(ROUNDS)) else r-1
        other = base[neighbour, 8].prior[1]
        copy = step((q, other), BLOCK[7])
        both = {actual: s.d["B"], other: copy.d["B"]}
        n = r // 2
        check(["DS and DSC", r], both, {"DS": 2+2*n, "CDS": -1-n})
        weights = row(q, "B")
        cues.append([r, sum(weights.values()), weights["D"], weights["S"], weights["C"],
                     actual, s.d["B"], neighbour, other, copy.d["B"]])
    check("B rows 2 and 3", row(base[2, 8].prior[0], "B"), row(base[3, 8].prior[0], "B"))

    consequence = []
    for r in (1, 2, 3):
        s = base[r, 9]
        weights = row(s.prior[0], "S")
        consequence.append([r, sum(weights.values()), weights["C"], weights["B"],
                            s.inputs["S"], s.d["S"], s.gain.get("DS", 0)])
    check("intact step 9", consequence,
          [[1, 3, 1, 0, "BC", 2, 1], [2, 6, 3*HALF, 0, "C", 0, 0],
           [3, 8, 3*HALF, 0, "BC", 10, 1]])

    branches = {}
    for name in ("AB", "omit_C", "omit_C_cancel_BC", "omit_D", "omit_S", "low_B",
                 "omit_C_low_B", "omit_D_low_B", "omit_S_low_B", "cancel_CD", "cancel_SC"):
        h = base if name == "AB" else altered[name]
        eighth, ninth = h[2, 8], h[2, 9]
        branches[name] = [eighth.inputs.get("B"), eighth.d.get("B"), eighth.result[1],
                          eighth.gain.get("BC", 0), ninth.d["S"], ninth.gain.get("DS", 0),
                          h[3, 7].d["C"], h[3, 8].d["B"]]

    continuations = {}
    for name, target, start in [
        ("restore_BC", "AB", (2, 7)), ("restore_CD", "AB", (3, 7)),
        ("restore_SC", "AB", (2, 9)), ("omit_C_restore_BC", "omit_C", (3, 7)),
        ("undo_exchange", "AB", (4, 1)), ("ordinary", "exchange", (4, 1)),
        ("omit_D", "AB", (2, 8)), ("omit_S", "AB", (2, 8)),
        ("low_B", "AB", (2, 8)), ("omit_C_low_B", "AB", (2, 8)),
        ("omit_D_low_B", "AB", (2, 8)), ("omit_S_low_B", "AB", (2, 8))
    ]:
        h = altered[name]
        ref = base if target == "AB" else altered[target]
        same = all(h[p].result == ref[p].result for p in h if p >= start)
        check([name, "states after", start], same, True)
        continuations[name] = [target, *start, same]

    allocation = {"AB": probe(base[4, 1].prior)}
    for name in ("exchange", "ordinary"):
        allocation[name] = probe(altered[name][4, 1].prior)
    check("totals preserved", allocation["exchange"]["totals"], allocation["AB"]["totals"])
    check("allocation", allocation["exchange"]["table"], allocation["ordinary"]["table"])
    check("prior pulses preserved", readings(altered["exchange"], [1, 2, 3]), readings(base, [1, 2, 3]))
    check("before and after exchange", [[item[k] for k in ("z", "DS", "DSC", "last")]
                                       for item in allocation.values()],
          [[1, 6, -3, "DS"], [-3, 2, -3, "DS"], [-3, 2, -3, "CD"]])
    return {
        "round_columns": ["round", *(i+str(k) for k, i in READS), "pulses 1..9 (- silent)"],
        "gain_by_pulse_set_before_edits": gains,
        "after_receipt_columns": ["A on D", "C on D", "B on DS", "B on DSC"],
        "after_receipt": at_receipt,
        "receipt": {name: readings(h) for name, h in primary.items()},
        "initial_contact_controls": controls,
        "B8_cue_columns": ["round", "T_B", "BD", "BS", "BC", "actual", "d", "neighbour",
                           "substitute", "d on same row"],
        "B8_cues": cues,
        "S9_columns": ["round", "T_S", "SC", "SB", "input", "S9", "DS gained at 9"],
        "intact_S9": consequence,
        "branch_columns": ["B8 input", "B8", "pulses 8", "BC gained before edit", "S9",
                           "DS gained at 9", "next C7", "next B8"],
        "round_2_branches": branches,
        "edited_courses": {name: readings(altered[name]) for name in
                           ("cancel_BC", "omit_C", "omit_C_cancel_BC", "cancel_CD",
                            "cancel_SC", "exchange")},
        "ordinary_substitution": readings(altered["ordinary"], [3, 4]),
        "after_round_3_totals_in_ABCDS_order": allocation,
        "continuation_columns": ["reference", "round", "step", "all resulting states equal from here"],
        "continuations": continuations,
        "discrepancies": differences,
    }


def render(data, depth=0):
    """Keep each short row on one line. Nonintegral rationals are strings."""
    if isinstance(data, Fraction):
        data = data.numerator if data.denominator == 1 else str(data)
    if not isinstance(data, (list, tuple, dict)):
        return json.dumps(data)
    if isinstance(data, dict):
        left, right = "{", "}"
        items = [json.dumps(k) + ": " + render(v, depth+1) for k, v in data.items()]
    else:
        left, right = "[", "]"
        items = [render(v, depth+1) for v in data]
    line = left + ", ".join(items) + right
    if len(line) <= 110 and "\n" not in line:
        return line
    indent = "\n" + "  "*depth
    return left + indent + "  " + ("," + indent + "  ").join(items) + indent + right


if __name__ == "__main__":
    result = replay()
    print(render(result))
    if result["discrepancies"]:
        raise SystemExit(1)

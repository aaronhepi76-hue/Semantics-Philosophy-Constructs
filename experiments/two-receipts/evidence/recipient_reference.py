"""Independent four-site replay of coupled.md and another-consequence.md.

Only contact() computes pulses. The caller supplies the contacts, any
interceptions and diagnostic changes on copies. Each saved d is three
times the field input, in the unscaled units of the plans at 2497f61.
"""
from fractions import Fraction
from itertools import combinations
import json
from typing import NamedTuple


SITES = "ABCS"
EDGES = tuple(a + b for a, b in combinations(SITES, 2))
GROUP = ("AB", "AC", "BC")
HALF = Fraction(1, 2)
OTHER = {"A": "B", "B": "A"}
PACKAGE = {"P": ("BS", "AC"), "Q": ("AS", "BC")}
BRIDGE = ("AB", "AB", "AB", "AS", "AS", "BS", "BS", "ABC", "B")
TAIL = "AB" + "B" * 31 + "A" * 30 + "BA"
SKEW = "B" + "A" * 100 + "B"


class State(NamedTuple):
    pulses: str
    q: dict

    def total(self, i):
        return sum(v for pair, v in self.q.items() if i in pair)

    def input3(self, i):
        # Each previously active neighbour contributes row mean minus
        # the strength to that neighbour. Do not include a self signal.
        total = self.total(i)
        return sum(total - 3 * self.q["".join(sorted((i, j)))]
                   for j in self.pulses if j != i)

    def contact(self, frame, *, cut="", view=None):
        high, _, middle = frame.partition("?")
        assert len(set(high + middle)) == len(high + middle)
        assert set(high + middle) <= set(SITES)
        assert not cut or (set(cut) <= set(middle) and len(self.pulses) == 1)
        # A diagnostic view changes only the B calculation on this frame.
        assert view is None or middle == "B"
        source = self if view is None else State(self.pulses, self.q | view)
        d = {i: 0 if i in cut else source.input3(i) for i in middle}
        active = "".join(sorted(high + "".join(i for i in middle if d[i] > 0)))
        q = self.q.copy()
        for a, b in combinations(active, 2):
            q[a + b] += Fraction(1, len(active) - 1)
        return State(active, q), d

    def force(self, *frames):
        state = self
        for frame in frames:
            assert "?" not in frame
            state, _ = state.contact(frame)
        return state

    def substitute(self, donor, pairs):
        """Keep all pulses. Copy just the named pair values after writing."""
        return State(self.pulses, self.q | {pair: donor.q[pair] for pair in pairs})


def changes(before, after):
    return [after.q[e] - before.q[e] for e in GROUP]


def relevant(state):
    # A and B numerators if the next cue were S. No write or probe.
    cue = State("S", state.q)
    return [cue.input3(i) for i in "AB"]


def read(state, i):
    cue = state.force("S")
    frame = OTHER[i] + "C?" + i
    outcome, d = cue.contact(frame)
    quiet, tie = cue.contact(frame, cut=i)
    assert tie[i] == 0 and i not in quiet.pulses
    assert outcome == cue.contact(frame)[0]  # restore the present arrival
    return outcome, [d[i], int(i in outcome.pulses)]


def compensate(state, i, count=2):
    return state.force(*([i + "SC"] * count))


def exercise(state, i):
    after, response = read(state, i)
    return compensate(after, OTHER[i]), response


def series(state, word):
    readings = []
    for i in word:
        state, response = exercise(state, i)
        readings.append(response)
    return state, readings


def continuation(state, word=TAIL):
    """Run on one history, checking complete-word slopes on separate copies."""
    start = relevant(state)
    slope = []
    for i in "AB":
        after, (d, pulse) = exercise(state, i)
        assert d == start["AB".index(i)]
        delta = [a - b for a, b in zip(relevant(after), start)]
        assert delta == [pulse if j == i else 0 for j in "AB"]
        slope.append(delta)
    end, observed = series(state, word)
    # Check the initial signs and additive prediction only after the run.
    predicted = start.copy()
    for index, (i, response) in enumerate(zip(word, observed)):
        j = "AB".index(i)
        expected = [predicted[j], int(start[j] > 0)]
        assert response == expected, (start, index, i, response, expected)
        predicted = [a + b for a, b in zip(predicted, slope[j])]
    assert relevant(end) == predicted
    return [observed[word.index(i)][1] for i in "AB"]


def prepare(name, *, negative=False, cut="", low_b=False, delete=()):
    state = State("", dict.fromkeys(EDGES, 0))
    before = state.force("SAB", "AB", "AB", "" if negative else "SC", "A")
    source, at_s = before.contact("?S")
    frame = "C?A" if low_b else "C?AB"
    written, at_ab = source.contact(frame, cut=cut)
    receipt = written.substitute(source, delete)
    # Restore each suppressed increase, keeping the actual pulses.
    for pair in delete:
        restored = receipt.substitute(written, [pair])
        remaining = set(delete) - {pair}
        assert restored == written.substitute(source, remaining)
    assert receipt.substitute(written, delete) == written
    for i in cut:
        restored, _ = source.contact(frame, cut=cut.replace(i, ""))
        assert i in restored.pulses
    start = receipt.force("AS", "BS")
    first, a = read(start, "A")
    before_b = compensate(first, "B")
    second, b = read(before_b, "B")
    assert compensate(second, "A") == series(start, "AB")[0]
    change = changes(source, receipt)
    row = [name, at_s["S"], source.pulses, at_ab["A"], at_ab.get("B"),
           receipt.pulses, change, sum(change), relevant(start),
           a, changes(start, first), b, changes(before_b, second),
           continuation(start, SKEW)]
    return start, row


def moved_k(name, start):
    used, _ = series(start, "AB")
    after_a, _ = read(used, "A")
    for count in (2, 1, 0):
        before = compensate(after_a, "B", count)
        ordinary, response = read(before, "B")
        controls = {"ordinary": ordinary}
        if "B" in ordinary.pulses:
            silent = before.force("S", "AC")
            # All three interventions retain the full ABC pulse.
            controls["drop_BC"] = ordinary.substitute(before, ["BC"])
            controls["write_AC_unit"] = ordinary.substitute(silent, GROUP)
            controls["drop_group"] = ordinary.substitute(before, GROUP)
            assert controls["write_AC_unit"].q == silent.q
        for treatment, after in controls.items():
            assert after.pulses == ordinary.pulses
            end = compensate(compensate(after, "B", 2 - count), "A")
            yield [name, count, treatment, response, changes(before, after),
                   relevant(end), continuation(end)]


def recovery(name, start):
    used, _ = series(start, "AB")
    shifted, b = read(compensate(used, "B", 3), "B")
    a1, first = read(compensate(shifted, "A"), "A")
    a2, second = read(a1, "A")
    end = compensate(a2, "B", 1)
    normal, regular = series(used, "BAA")
    return [name, regular, [b, first, second], relevant(normal), relevant(end),
            continuation(normal), continuation(end)]


def extra(end):
    cue = end.force(*BRIDGE)
    assert relevant(cue) == relevant(end)
    result, d = cue.contact("SC?A")
    withheld, tie = cue.contact("SC?A", cut="A")
    assert tie["A"] == 0 and withheld.pulses == "CS"
    assert withheld.q["AC"] == cue.q["AC"]
    assert result == cue.contact("SC?A")[0]
    return [cue.total("A"), cue.q["AB"], d["A"], int("A" in result.pulses),
            result.q["AC"] - cue.q["AC"], relevant(result), continuation(result)]


def paired(name, start, paired_rows, control_rows):
    before, history = series(start, "ABB")
    cues = {p: before.force(*frames, "S") for p, frames in PACKAGE.items()}
    totals = [cues["P"].total(i) for i in SITES]
    assert totals == [cues["Q"].total(i) for i in SITES]
    assert totals == [before.total(i) + 1 for i in SITES]
    terminals = {}
    for p, other in (("P", "Q"), ("Q", "P")):
        cue, donor = cues[p], cues[other]
        natural, d = cue.contact("AC?B")
        high, _ = cue.contact("ABC")
        low, _ = cue.contact("AC")
        no_s, tie = cue.contact("AC?B", cut="B")
        assert no_s == low and tie["B"] == 0
        assert natural == cue.contact("AC?B")[0]
        # Exchange the change, not the actual pulses or the old table.
        opposite = low if "B" in natural.pulses else high
        outcomes = {
            "ordinary": natural,
            "cut_S_at_B": no_s,
            "force_low": low,
            "force_high": high,
            "swap_change": natural.substitute(opposite, GROUP),
            "move_A_half": natural.substitute(opposite, ("AB", "AC")),
            "swap_BC": natural.substitute(opposite, ("BC",)),
        }
        swaps = []
        for pairs in (EDGES, ("AS",), ("BS",), ("BC",)):
            view = {pair: donor.q[pair] for pair in pairs}
            outcome, swapped = cue.contact("AC?B", view=view)
            swaps.append([swapped["B"], int("B" in outcome.pulses)])
            # The substitution only enters B's test. Writes stay local.
            assert outcome == (high if "B" in outcome.pulses else low)
        assert swaps[0][0] == donor.input3("B")
        assert swaps[1][0] == d["B"]

        for label, result in outcomes.items():
            end = compensate(result, "A").force(*PACKAGE[other], "AB")
            terminals[p, label] = end
            added = extra(end)
            if label == "ordinary":
                paired_rows.append([name, p, history, before.total("A"),
                                    before.q["AB"], relevant(before)[1], totals,
                                    cue.q["BS"], [d["B"], int("B" in result.pulses)],
                                    *swaps, relevant(end), continuation(end), *added])
            # Keep the full control table for the principal histories.
            if name in ("intact", "absent", "low_B", "cut_B", "delete_BC"):
                control_rows.append([name, p, label, result.pulses,
                                     changes(cue, result), end.total("A"),
                                     end.q["AB"], *added])
        assert terminals[p, "cut_S_at_B"] == terminals[p, "force_low"]
        alt = "force_low" if "B" in natural.pulses else "force_high"
        assert terminals[p, "swap_change"] == terminals[p, alt]
        # Compare the strengths reaching A, including changes to A's total.
        for label, compare in (("move_A_half", alt), ("swap_BC", "ordinary")):
            left, right = terminals[p, label], terminals[p, compare]
            assert [left.q[e] for e in EDGES if "A" in e] == [
                right.q[e] for e in EDGES if "A" in e]
    for fixed in ("force_high", "force_low", "cut_S_at_B"):
        assert terminals["P", fixed] == terminals["Q", fixed]
    left, right = terminals["P", "ordinary"], terminals["Q", "ordinary"]
    if name == "intact":
        assert left == right
    if name == "absent":
        assert changes(left, right) == [HALF, -HALF, HALF]
        assert all(left.q[e] == right.q[e] for e in EDGES if e not in GROUP)


def report():
    cases = {
        "intact": {},
        "absent": dict(negative=True),
        "cut_A": dict(cut="A"),
        "cut_B": dict(cut="B"),
        "cut_AB": dict(cut="AB"),
        "low_B": dict(low_b=True),
        "low_B_cut_A": dict(low_b=True, cut="A"),
        "low_B_absent": dict(low_b=True, negative=True),
        "delete_AC": dict(delete=("AC",)),
        "delete_BC": dict(delete=("BC",)),
        "delete_AC_BC": dict(delete=("AC", "BC")),
        "delete_AB": dict(delete=("AB",)),
    }
    first, moved, losses, orders, controls = [], [], [], [], []
    starts = {}
    for name, options in cases.items():
        start, row = prepare(name, **options)
        starts[name] = start
        first.append(row)
        moved.extend(moved_k(name, start))
        losses.append(recovery(name, start))
        paired(name, start, orders, controls)
    assert starts["cut_B"] == starts["low_B"]
    assert starts["cut_AB"] == starts["low_B_cut_A"]
    assert starts["absent"] == starts["low_B_absent"]
    assert starts["cut_AB"].substitute(starts["absent"], ["CS"]) == starts["absent"]
    extra_cols = "T_A AB d_A_from_B pulse_A gain_AC d_after_extra later"
    return {
        "guide": [
            "d is three times input. Each read gives [d, pulse]. Null means low.",
            "Each change lists AB, AC, BC. Each d pair lists A, B from S.",
            "Later gives the actual A and B read pulses, constant by site over the indicated suffix.",
            "The skew suffix starts just after preparation. All other suffixes start at the indicated endpoint.",
            "Read swaps alter only B's calculation. Write controls retain ordinary pulses unless forced or cut.",
            "At every R, withholding S at the reader gave [0, 0]. At every extra read, withholding B at A gave [0, 0] and no AC gain. Restoring either arrival reproduced the full ordinary step.",
        ],
        "suffix": [TAIL],
        "skew": [SKEW],
        "receipt": [
            "case d_S sender d_A d_B receipt change sum initial_d R_A change_A R_B change_B skew".split(),
            *first],
        "moved_K": [
            "case early_K_B write R_B change d_after_compensation later".split(), *moved],
        "temporary_loss": [
            "case ordinary_BAA shifted_BAA d_ordinary d_shifted later_ordinary later_shifted".split(),
            *losses],
        "order": [
            ("case first ABB prior_T_A prior_AB prior_d_B totals_ABCS BS R_B "
             "swap_all swap_AS swap_BS swap_BC d_order later_order " + extra_cols).split(), *orders],
        "controls": [
            ("case first treatment pulses change T_A_after_order AB_after_order " + extra_cols).split(),
            *controls],
    }


def encode(x):
    if isinstance(x, Fraction):
        return int(x) if x.denominator == 1 else str(x)
    raise TypeError(x)


if __name__ == "__main__":
    # One record per line, so numerical changes remain easy to compare.
    sections = []
    for key, rows in report().items():
        body = ",\n    ".join(json.dumps(row, default=encode) for row in rows)
        sections.append(f'  "{key}": [\n    {body}\n  ]')
    print("{\n" + ",\n".join(sections) + "\n}")

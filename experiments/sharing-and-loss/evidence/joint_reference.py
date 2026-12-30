"""Direct reconstruction of agenda/coexisting-uses/{theory,joint,repairs}.md.

The examiner fixes the high and intermediate sets in each frame, all else low.
The field computes pulses and writes. The optional omissions are examiner
controls on symmetric increments only. No pulse is supplied to a later probe
in place of the one the field actually produced.
"""

import json
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import ceil


class Field:
    def __init__(self, sites="1234"):
        self.sites = sites
        self.last = ""
        self.q = {(i, j): Fraction() for i in sites for j in sites if i != j}

    def copy(self):
        other = Field(self.sites)
        other.last = self.last
        other.q = self.q.copy()
        return other

    def drive(self, i, previous):
        # Return the drive multiplied by n-1, leaving out the diagonal.
        cue = previous.replace(i, "")
        total = sum(self.q[i, j] for j in self.sites if i != j)
        selected = sum(self.q[i, j] for j in cue)
        return len(cue) * total - (len(self.sites) - 1) * selected

    def step(self, high, middle="", omit=()):
        drives = {i: self.drive(i, self.last) for i in middle}
        self.last = "".join(i for i in self.sites if i in high or drives.get(i, 0) > 0)
        if len(self.last) >= 2:
            share = Fraction(1, len(self.last) - 1)
            for i, j in combinations(self.last, 2):
                if i + j not in omit:
                    self.q[i, j] += share
                    self.q[j, i] += share
        return self.last, drives

    def run(self, block, omit=()):
        return [self.step(h, m, omit) for h, m in block]


def force(*groups):
    return tuple((g, "") for g in groups)


def pulses(trace):
    return tuple(mask for mask, drives in trace)


PREPARATIONS = (force("", "", "13", "13", "23", "23"),
                force("123", "13", "13", "13", "23", "23"))
TEST = (("12", ""), ("4", "12"))
READ = (("3", ""), ("", "4"))
CHANGE = force("23", "123")
BALANCE = force("13", "13", "23", "23")
SINGLES = (("1", ""), ("", "4"), ("2", ""), ("", "4"))
PROBES = (("13", ""), ("", "4"), ("43", ""), ("43", ""), ("23", ""), ("", "4"))
HALF = Fraction(1, 2)


def prepare(history):
    state = Field()
    state.run(history)
    return state


def fixed_insertions():
    """Also ask whether every separate split reaches 4 after a forced 3.

    The two worked examples in joint.md predict a transmission. For other
    insertions a shared load at 4 may keep both drives on the same side of
    zero. One different response followed by equal readouts would suffice.
    """
    starts = [prepare(h) for h in PREPARATIONS]
    groups = ["".join(g) for size in (2, 3) for g in combinations("1234", size)]
    counts = {"neither": 0, "1": 0, "2": 0, "both": 0}
    received = {"1": 0, "2": 0}
    for length in range(7):
        for word in combinations_with_replacement(groups, length):
            results = []
            at_four = []
            for start in starts:
                state = start.copy()
                state.run(force(*word))
                results.append(state.run(TEST)[1])
                at_four.append(state.run(READ)[1][0])
            (s, ds), (t, dt) = results
            h1, h2 = ds["1"], ds["2"]
            assert dt == {"1": h1 + HALF, "2": h2 - HALF}
            assert (2 * h1).denominator == (2 * h2).denominator == 1
            assert (h1 - h2).denominator == 1
            split = "".join(i for i in "12" if (i in s) != (i in t))
            counts[{"": "neither", "12": "both"}.get(split, split)] += 1
            if at_four[0] != at_four[1]:
                assert split in received
                received[split] += 1
    assert sum(counts.values()) == 8008 and counts["both"] == 0
    for insertion, response, at_four in [
        ((), ("4", "14"), ("", "4")),
        (CHANGE, ("24", "4"), ("4", "")),
        (force("34"), ("4", "14"), ("", "")),
    ]:
        for start, expected, readout in zip(starts, response, at_four):
            trace = start.copy().run(insertion + TEST + READ)
            assert pulses(trace)[-4:] == ("12", expected, "3", readout)
            if insertion == force("34"):
                assert trace[-1][1]["4"] == (-2 if expected == "4" else -1)
    return {"response": counts, "also_split_at_4_after_3": received}


def conditional_start(history, omit=(), common=False):
    state = prepare(history)
    state.run(TEST, omit)
    state.run(READ)
    if common:
        state.step("14")
    state.run(BALANCE + CHANGE)
    return state


def conditional_controls():
    result = {}
    for name, omit, common, expected in [
        ("ordinary", (), False, ["24", "14"]),
        ("omit_14", ("14",), False, ["24", "4"]),
        ("replace_by_common_14", ("14",), True, ["124", "14"]),
    ]:
        starts = [conditional_start(h, omit, common) for h in PREPARATIONS]
        result[name] = [state.run(TEST)[1][0] for state in starts]
        assert result[name] == expected
    return result


def forecast(start, block, trace, omit=()):
    """First departure from one observed block, counting repeats and frames from 1.

    A forced first frame erases the previous mask. For each later decision the
    proposed mask fixes the cue. Evaluate its slope on the net change in loads.
    """
    assert not block[0][1]
    delta = Field(start.sites)
    for mask, _ in trace:
        delta.step(mask, omit=omit)
    failures = []
    for frame, (_, drives) in enumerate(trace, 1):
        for i, a in drives.items():
            b = delta.drive(i, trace[frame - 2][0])
            if a > 0 and b < 0:
                failures.append((1 + ceil(a / -b), frame))
            elif a <= 0 and b > 0:
                failures.append((2 + (-a // b), frame))
    return min(failures, default=None)


def singletons():
    for index, history in enumerate(PREPARATIONS):
        start = conditional_start(history)
        expected = [("12", "24", "1", "4", "2", ""),
                    ("12", "14", "1", "", "2", "4")][index]
        unbalanced = TEST + SINGLES
        trial = start.copy()
        first = trial.run(unbalanced)
        assert pulses(first) == expected
        assert first[1][1] == [{"1": -HALF, "2": HALF}, {"1": 1, "2": 0}][index]
        assert forecast(start, unbalanced, first) == (2, 2)
        second = trial.run(unbalanced)
        assert pulses(second)[:2] == ("12", "4")
        assert second[1][1] == [{"1": -5*HALF, "2": -HALF}, {"1": 0, "2": -2}][index]

        block = unbalanced + BALANCE
        ordinary = start.copy()
        trace = ordinary.run(block)
        assert forecast(start, block, trace) is None
        assert pulses(trace) == expected + ("13", "13", "23", "23")
        frozen = ordinary.copy()
        omit = ("14", "24")
        frozen_trace = frozen.copy().run(block, omit)
        assert forecast(frozen, block, frozen_trace, omit) is None
        for _ in range(20):
            assert pulses(ordinary.run(block)) == pulses(trace)
            assert pulses(frozen.run(block, omit)) == pulses(trace)
        assert (frozen.q["4", "1"], frozen.q["4", "2"]) == [(0, 1), (2, 0)][index]
        # On round one, skipping 24 removes S's signal. T has an older 14.
        fork = start.run(unbalanced, omit)
        assert pulses(fork)[3::2] == [("", ""), ("", "4")][index]
    return {"balanced_repeats": 20, "frozen_repeats": 20,
            "unbalanced_failure": {"repeat_including_first_split": 2, "frame": 2}}


def fresh_writes():
    block = TEST + PROBES + force("13", "23")
    for index, history in enumerate(PREPARATIONS):
        state = conditional_start(history)
        for r in range(1, 21):
            before = state.copy()
            trace = state.run(block)
            if r == 1:
                assert forecast(before, block, trace) is None
            split, first, last = [("24", "4", ""), ("14", "", "4")][index]
            assert pulses(trace) == ("12", split, "13", first, "34", "34", "23",
                                     last, "13", "23")
            assert state.q["4", "3"] == 2 * r
            assert (state.q["4", "1"], state.q["4", "2"]) == [(0, r), (r + 1, 0)][index]
            assert (trace[3][1]["4"], trace[7][1]["4"]) == [(2, -3*r), (1-3*r, 2)][index]
            fork = before.run(block, (split,))
            assert pulses(fork)[:2] == ("12", split)
            assert pulses(fork)[3:8:4] == ("", "")
            assert fork[(3, 7)[index]][1]["4"] == 0
    return {"rounds": 20, "omission_forks": 40, "scaled_drive": [2, 0]}


def short_blocks():
    """Every three-site forced frame followed by two arbitrary frames."""
    sites = "123"
    start = Field(sites)
    start.run(force("12", "23", "23"))
    frames = [("".join(i for i, x in zip(sites, levels) if x == 2),
               "".join(i for i, x in zip(sites, levels) if x == 1))
              for levels in product(range(3), repeat=3)]
    forced = [frame for frame in frames if not frame[1]]
    finite = 0
    for block in product(forced, frames, frames):
        state = start.copy()
        trace = state.run(block)
        prediction = forecast(start, block, trace)
        stop = prediction[0] if prediction else 6
        observed = None
        for repeat in range(2, stop + 1):
            actual = pulses(state.run(block))
            if actual != pulses(trace):
                frame = next(i for i, mask in enumerate(actual, 1) if mask != trace[i-1][0])
                observed = repeat, frame
                break
        assert observed == prediction, (block, observed, prediction)
        finite += observed is not None
    total = len(forced) * len(frames)**2
    return {"blocks": total, "finite_failures": finite, "other_blocks_checked_through": 6}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(json.dumps({"fixed": fixed_insertions(), "conditional": conditional_controls(),
                      "singletons": singletons(), "fresh": fresh_writes(),
                      "drift": short_blocks()}, sort_keys=True))

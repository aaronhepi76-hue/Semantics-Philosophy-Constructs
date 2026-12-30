"""Independent replay of what-remains and the smaller field in amendments.

The examiner chooses contacts, including the point at which to insert B.
The field sees only its table, last pulses and current contacts. An account
using totals and group sizes alone predicts the same reply at matched exposure.
Check that reply, actual writes, and the next ordinary use after resumption.
For m+1 sites a collision of replies after the extra read would defeat the
proposed common test even if the tables themselves were all different.

Run with python3 -ISB. Signed inputs below are multiplied by n-1.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, permutations
import json


def edge(i, j):
    return i + j if i < j else j + i


@dataclass(frozen=True)
class Field:
    sites: str
    q: dict
    pulses: str

    @classmethod
    def blank(cls, sites):
        return cls(sites, {edge(i, j): F(0) for i, j in combinations(sites, 2)}, "")

    def totals(self):
        return {i: sum(v for e, v in self.q.items() if i in e) for i in self.sites}

    def numerator(self, i, incoming):
        # Compare each arriving strength to each entry in this row.
        return sum((self.q[edge(i, h)] - self.q[edge(i, j)]
                    for j in incoming if j != i for h in self.sites if h != i), F(0))

    def contact(self, high, middle, blocked):
        assert set(high + middle) <= set(self.sites)
        assert len(set(high + middle)) == len(high + middle)
        assert not blocked or (len(self.pulses) == 1 and set(blocked) <= set(middle))
        d = {i: self.numerator(i, "" if i in blocked else self.pulses) for i in middle}
        active = "".join(sorted(high + "".join(i for i in middle if d[i] > 0)))
        q = self.q.copy()
        for i, j in combinations(active, 2):
            q[edge(i, j)] += F(1, len(active) - 1)
        return Field(self.sites, q, active), d


class Trial:
    """Keep examiner observations outside the field."""

    def __init__(self, state):
        self.state = state
        self.frames = []

    def give(self, high="", middle="", blocked=""):
        self.state, d = self.state.contact(high, middle, blocked)
        self.frames.append((high, middle, self.state.pulses))
        return d

    def exposure(self):
        return {i: {"high": sum(i in h for h, _, _ in self.frames),
                    "middle": sum(i in m for _, m, _ in self.frames),
                    "groups": dict(Counter(len(p) for _, _, p in self.frames if i in p))}
                for i in self.state.sites}


def receive(t, partner, recipients, chosen, intercept):
    missed = "".join(i for i in recipients if i not in chosen)
    d = t.give(partner, recipients, missed) if intercept else t.give(partner, chosen)
    assert t.state.pulses == "".join(sorted(partner + chosen))
    assert all(d[i] == 0 for i in missed if intercept)
    return d


R = "ABDE"
BASE = F(15, 4)


def begin(t, chosen, intercept=False):
    t.give("C")
    z = t.give("", "S")["S"]
    d = receive(t, "C", R, chosen, intercept)
    for i in R:
        t.give("S" + i)
    return z, d


def use(t, i, partners="CCCS"):
    reads, pulses = [], []
    for j in partners:
        t.give("S")
        old = t.state
        reads.append(t.give(j, i)[i])
        pulses.append(int(i in t.state.pulses))
        e = edge(i, j)
        assert t.state.q[e] - old.q[e] == pulses[-1]
    return reads, "".join(map(str, pulses))


def close(t):
    for _ in R:
        t.give(R)
    t.give("SC")
    return {i: t.state.numerator(i, "S") - BASE for i in R}


def complete(t, chosen, intercept=False):
    z, d = begin(t, chosen, intercept)
    uses = {i: use(t, i) for i in R}
    return z, d, uses, close(t)


SUCCESS = ([F(3, 4) + j for j in range(4)], "1111")
SILENCE = ([F(-1, 4)] * 4, "0000")
ZERO = dict.fromkeys(R, 0)


def prepare(order, intercept):
    t = Trial(Field.blank("S" + R + "C"))
    t.give("S" + R)
    for _ in R:
        t.give(R)
    t.give()
    for k, chosen in enumerate(order):
        z, d, uses, r = complete(t, chosen, intercept)
        assert z == 1 + 2 * k and r == ZERO
        assert all(d[i] == BASE for i in chosen)
        assert uses == {i: SUCCESS if i in chosen else SILENCE for i in R}
    return t


def third_prefix(state):
    t = Trial(state)
    z, d = begin(t, R)
    assert z == 5 and d == dict.fromkeys(R, BASE)
    first = use(t, "A", "C")
    assert first == ([F(3, 4)], "1")
    return t.state


def resume(state):
    t = Trial(state)
    t.give("S")
    back = t.state
    a = [t.give("C", "A")["A"]]
    assert t.state.pulses == "AC" and t.state.q["AC"] == back.q["AC"] + 1
    rest, pulses = use(t, "A", "CS")
    assert pulses == "11"
    for i in R[1:]:
        other = use(t, i)
        assert other == SUCCESS
    r = close(t)
    end = t.state
    z, _, uses, after = complete(t, "")
    assert after == ZERO and z == 9
    # An additional cycle tests for further successes without replenishment.
    _, _, later, after = complete(t, "")
    assert after == ZERO and later == dict.fromkeys(R, SILENCE)
    return back, end, a + rest, r, uses, t.state


def changes(old, new):
    return {e: new.q[e] - v for e, v in old.q.items() if new.q[e] != v}


def probe(prefix, together):
    ordinary = resume(prefix)
    t = Trial(prefix)
    t.give("B")
    before = t.state
    assert before.q == prefix.q
    totals = before.totals()
    assert totals["A"] == 23 and before.q["AB"] == (5 if together else F(9, 2))
    assert before.numerator("A", "S") == F(7, 4)
    outcomes = {}
    for partner in ("", "C"):
        read, d = before.contact(partner, "A", "")
        assert d["A"] == (-2 if together else F(1, 2))
        assert ("A" in read.pulses) == (not together)
        write = bool(partner) and not together
        delta = {"AC": 1} if write else {}
        assert changes(before, read) == delta
        result = resume(read)
        back, end, a, r, uses, _ = result
        assert back.pulses == "S" and changes(ordinary[0], back) == delta
        assert end.pulses == "CS" and changes(ordinary[1], end) == delta
        assert a == [F(7, 4) + j + write for j in range(3)]
        assert r == {**ZERO, "A": int(write)}
        assert uses == {i: SUCCESS if write and i == "A" else SILENCE for i in R}
        controls = {}
        if not write:
            assert result == ordinary
        else:
            # Keep the actual pulses and remove only the new increase.
            deleted = Field(read.sites, before.q, read.pulses)
            controls["delete_AC"] = deleted.pulses
            assert resume(deleted) == ordinary
        # No B pulse, interception of B at A, or A low with B still present.
        no_b, _ = prefix.contact("", "", "")
        for label, source, mid, blocked in (("B_low", no_b, "A", ""),
                                            ("B_blocked_at_A", before, "A", "A"),
                                            ("A_low", before, "", "")):
            quiet, inputs = source.contact(partner, mid, blocked)
            assert inputs.get("A", 0) == 0 and quiet.pulses == partner
            assert resume(quiet) == ordinary
            controls[label] = quiet.pulses
        outcomes[partner + "?A"] = {
            "pulses": read.pulses, "change": changes(before, read),
            "control_pulses_restoring_ordinary_course": controls,
            "ordinary_state_on_resumption": back == ordinary[0],
            "remaining_A_inputs": a, "r_after_cycle_3": r,
            "cycle_4_first_inputs": {i: u[0][0] for i, u in uses.items()},
            "cycle_4_pulses": {i: u[1] for i, u in uses.items()},
        }
    return before, {"T_A": totals["A"], "AB": before.q["AB"], "d_A_B": d["A"],
                    "trials": outcomes}


def substitutions(cases):
    counts, examples = Counter(), {}
    for (name, old), (other, new) in permutations(cases.items(), 2):
        diff = changes(old, new)
        if not diff:
            assert old == new
            continue
        assert len(diff) == 4 and set(map(abs, diff.values())) == {F(1, 2)}
        assert old.pulses == new.pulses == "B"
        sample = {}
        for size in range(5):
            for chosen in combinations(sorted(diff), size):
                counts[size] += 1
                q = {**old.q, **{e: new.q[e] for e in chosen}}
                edited = Field(old.sites, q, old.pulses)
                assert (edited.totals() == old.totals()) == (size in (0, 4))
                result, d = edited.contact("", "A", "")
                assert d["A"] == edited.totals()["A"] - 5 * q["AB"]
                if size == 1:
                    e, = chosen
                    effect = -4 if e == "AB" else int("A" in e)
                    assert d["A"] == old.numerator("A", "B") + effect * diff[e]
                if size == 4:
                    assert edited == new and (result, d) == new.contact("", "A", "")
                if size in (1, 4):
                    sample[" ".join(chosen)] = [edited.totals()["A"], d["A"], result.pulses]
        if {name, other} == {"AB DE", "AD BE"}:
            examples[name + " to " + other] = sample
    assert counts == {0: 24, 1: 96, 2: 144, 3: 96, 4: 24}
    return {"copies_by_edges_moved": dict(counts), "columns": ["T_A", "d_A_B", "pulses"],
            "examples": examples}


def pairing():
    boundaries, before, details = {}, {}, {}
    exposure = None
    for pair in combinations(R, 2):
        order = ("".join(pair), "".join(i for i in R if i not in pair))
        name = " ".join(order)
        t = prepare(order, False)
        copy = prepare(order, True)
        assert copy.state == t.state and [f[2] for f in copy.frames] == [f[2] for f in t.frames]
        if exposure is None:
            exposure = t.exposure()
        assert t.exposure() == exposure
        assert t.state.totals() == {**dict.fromkeys(R, 20), "S": 15, "C": 16}
        partition = tuple(sorted(order))
        first = boundaries.setdefault(partition, t.state)
        assert first == t.state
        together = "AB" in order
        assert t.state.q["AB"] == (F(19, 4) if together else F(17, 4))
        prefix = third_prefix(t.state)
        before[name], trial = probe(prefix, together)
        label = "together" if together else "apart"
        example = details.setdefault(label, trial)
        assert example == trial
    assert len(boundaries) == 3 and len(before) == 6
    return {"at_end_of_two": {"totals": t.state.totals(), "exposure": exposure,
                              "mask": t.state.pulses, "contacts": len(t.frames),
                              "tables_by_unordered_partition":
                                  {" ".join(k): s.q for k, s in boundaries.items()}},
            "orders_at_B": {k: v.numerator("A", "B") for k, v in before.items()},
            "probes": details, "substitutions": substitutions(before)}


def fixed_test(state, recipients, b):
    t = Trial(state)
    replies = []
    for i in recipients:
        t.give(i)
        replies.append(t.give("", "S")["S"])
    assert t.state.q == state.q
    for _ in range(b):
        t.give("SA")
    t.give("S")
    final = t.give("", "A")["A"]
    bits = "".join(str(int(bool(p))) for _, mid, p in t.frames if mid)
    return replies, final, bits


def smaller(m):
    recipients, b = "ABDEF"[:m], m + 2
    t = Trial(Field.blank("S" + recipients))
    for _ in range((m - 1) * b):
        t.give(recipients)
    t.give("S")
    assert all(v == (0 if "S" in e else b) for e, v in t.state.q.items())
    summary = {}
    for sender, extra in (("", False), ("S", False), ("S", True)):
        tables, codes = defaultdict(list), defaultdict(list)
        answers, second = {}, {}
        for k in range(m + 1):
            for subset in combinations(recipients, k):
                chosen = "".join(subset)
                low, cut = Trial(t.state), Trial(t.state)
                receive(low, sender, recipients, chosen, False)
                receive(cut, sender, recipients, chosen, True)
                assert low.state == cut.state
                if extra:
                    d = low.give("", recipients)
                    for i in recipients:
                        expected = (m - k) * (b - 1) if i in chosen else (m - 1 - k) * b
                        assert d[i] == expected
                    second[chosen] = low.state.pulses
                old = low.state
                low.give("S")
                assert low.state.q == old.q and low.state.pulses == "S"
                q = low.state.q
                offset = min(q.values())
                tables[tuple(q[e] - offset for e in sorted(q))].append(chosen)
                replies, last, bits = fixed_test(low.state, recipients, b)
                if sender and k:
                    assert replies == [1 - F(m, k) if i in chosen else 1 for i in recipients]
                else:
                    assert replies == [0] * m
                if k in (0, m):
                    expected = int(extra and k == 0) if sender else int(k == m)
                    assert last == expected
                codes[bits].append(chosen)
                answers[chosen] = bits
        duplicates = [u for u in tables.values() if len(u) > 1]
        if extra:
            assert len(codes) == len(tables) == 2 ** m
        elif sender:
            assert duplicates == [["", recipients]] and len(codes) == len(tables)
        else:
            assert duplicates == [["", *recipients]]
        kind = "extra_read" if extra else ("immediate_S_high" if sender else "immediate_S_low")
        summary[kind] = {"table_classes": len(tables), "matched_tables_mod_uniform": duplicates,
                         "distinct_reply_strings": len(codes)}
        if extra:
            summary[kind].update({"extra_pulses": second, "common_test": answers})
    return summary


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps({"six_sites": pairing(), "m_plus_one": {m: smaller(m) for m in range(2, 6)}},
                     default=str, sort_keys=True, indent=2))

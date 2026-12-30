"""Reconstruct 19/12 from the contacts in reports/automatic-suppression/destination.md
and papers/when-a-lost-change-protects.md. Predictions in same-pulses.md and
qualifications.md are tested after the steps. Only pulses and strengths carry over.
"""

import json
from fractions import Fraction
from itertools import combinations, product


SITES = "123456789ohjl"
EDGES = tuple(a + b for a, b in combinations(SITES, 2))
ROW = {a: {e.replace(a, ""): e for e in EDGES if a in e} for a in SITES}
UNIT = 30  # exact denominator for the groups here, including the preparation
TRIANGLE = ("25", "28", "58")
PICTURE = {"A": "19", "B": "12"}
G = "235678j"


def show(x):
    return str(Fraction(x, UNIT))


class Field:
    def __init__(self):
        self.q = dict.fromkeys(EDGES, 0)
        self.on = ""

    def copy(self):
        other = Field()
        other.on, other.q = self.on, self.q.copy()
        return other

    def offer(self, site, arrivals):
        """Return 12 D in thirtieths. A pulse from the site itself is excluded."""
        row = ROW[site]
        total = sum(self.q[e] for e in row.values())
        return sum(total - 12 * self.q[row[x]] for x in arrivals if x != site)

    def contact(self, high, middle="", *, replace=None):
        drives = {x: self.offer(x, (replace or {}).get(x, self.on)) for x in middle}
        self.on = "".join(x for x in SITES if x in high or drives.get(x, 0) > 0)
        if len(self.on) > 1:
            share, remainder = divmod(UNIT, len(self.on) - 1)
            assert remainder == 0
            for a, b in combinations(self.on, 2):
                self.q[a + b] += share
        return drives


def prepare():
    f = Field()
    choices = [[""] + [a + b for a, b in combinations(c, 2)]
               for c in ("147", "258", "369")]
    for selection in product(*choices):
        f.contact("".join(selection))
    for _ in range(5):
        for a, b in product("hjl", "123456789"):
            f.contact(a + b)
    for group in ("oh", "", "13"):
        f.contact(group)
    f.contact("", SITES)
    assert f.on == "258o"
    for group in ("45", "46", "6j"):
        f.contact(group)
    return f


def block(f, letter, history, *, replace=None, offset=0):
    """Edits to delivery are confined to the picture receipt, after step 2."""
    def step(high, middle="", **kwargs):
        result = f.contact(high, middle, **kwargs)
        history.append(("j" in f.on, tuple(f.q[e] for e in ROW["j"].values())))
        return result

    step(PICTURE[letter])
    source = step("58", "2o")
    senders = f.on
    for e in ROW["j"].values():
        f.q[e] += offset
    receipt = step("", "4j", replace=replace)
    p = int("j" in f.on)
    for e in ROW["j"].values():
        f.q[e] -= offset
    step("134h")
    second = step("6", "j")["j"]
    g = int("j" in f.on)
    for group in ("456", G, G):
        step(group)
    return source["2"], source["o"], senders, receipt["4"], receipt["j"], p, second, g


def run(word):
    """Check the predictions against the physical trajectory, including quiet As."""
    f = prepare()
    history, records = [], []
    i = u = s = w = r = m = 0  # s and w count actual 2 pulses on A and B
    for t, letter in enumerate(word):
        assert sum(f.q[e] for e in ROW["2"].values()) == UNIT*(48 + 2*i + s + 3*u + w)
        row = block(f, letter, history)
        d2, do, senders, d4, dj, p, dg, g = row
        a = letter == "A"
        expected2 = (Fraction(32, 5) + 4*i + 2*s - 6*u + 2*w if a else
                     -Fraction(39, 5) + 2*i + s - 9*u + w)
        assert d2 == UNIT * expected2 and do == UNIT * (4 + 2*i if a else 2*i - 4*s)
        assert ("o" in senders) == a
        visual = 2 + int("2" in senders)
        assert d4 == UNIT * (len(senders)*(49 + 2*t + r)
                             - 12*(visual*Fraction(56, 15) + 1) - 6*t)
        assert dj == UNIT * (visual*(r + m - 2*t - 14) + a*(46 + r + m + 2*t))
        assert dg == UNIT * 4*(1 + t - 2*r + m - 2*p)
        assert (p, g) == (dj > 0, dg > 0)
        if a:
            assert d4 > 0
            i += 1
            s += "2" in senders
        else:
            assert not p
            u += 1
            w += "2" in senders
        r += p
        m += g
        assert f.q["4j"] == UNIT * (5 + r)
        assert f.q["6j"] == UNIT * (6 + m) + (t+1)*UNIT//3
        records.append(row)
    return f, history, records, w


def check_difference(left, right, count):
    assert left.on == right.on == G
    actual = {e: right.q[e] - left.q[e] for e in EDGES if right.q[e] != left.q[e]}
    half = count * UNIT // 2
    assert actual == {"25": half, "28": half, "58": -half}
    return {e: show(x) for e, x in actual.items()}


def trial(base, donor, edges=(), extra=0, **edit):
    f = base.copy()
    for e in edges:
        f.q[e] = donor.q[e]
    f.q["27"] += extra
    result = block(f, "A", [], **edit)
    return result, f.q, f.on


def controls(low, high):
    transfers, local = [], []
    for label, base, donor, direction in (("low", low, high, 1), ("high", high, low, -1)):
        ordinary = trial(base, donor)
        other = trial(donor, base)
        assert trial(base, donor, TRIANGLE) == other
        assert trial(base, donor, ROW["j"].values()) == ordinary
        # A common physical offset also changes the reverse 4j edge during
        # this contact. Check the 4 pulse and the complete restored boundary.
        shifted = trial(base, donor, offset=UNIT)
        assert shifted[0][3] == ordinary[0][3] + len(ordinary[0][2])*UNIT > 0
        assert shifted[0][4:] == ordinary[0][4:] and shifted[1:] == ordinary[1:]
        for k in range(4):
            for edges in combinations(TRIANGLE, k):
                row, _, _ = trial(base, donor, edges)
                d2, _, senders, d4, dj, p, _, g = row
                n = len(set(edges) & {"25", "28"})
                assert d2 == ordinary[0][0] + n*direction*UNIT
                if n == 1:
                    assert row[1:] == (ordinary if direction > 0 else other)[0][1:]
                else:
                    assert row == (other if n == 2 else ordinary)[0]
                assert (senders, dj, p, g) == (("258o", 0, 0, 1) if d2 > 0 else
                                               ("58o", 30*UNIT, 1, 1))
                assert d4 > 0
                transfers.append([label, "+".join(edges) or "-", show(d2), senders, p])
        # Change one incoming set only, after the ordinary coactivation.
        original, alternate = ordinary[0][2], other[0][2]
        for site in "j4":
            changed = trial(base, donor, replace={site: alternate})
            restored = trial(base, donor, replace={site: original})
            assert restored == ordinary
            row = changed[0]
            assert row[:3] == ordinary[0][:3]
            assert row[3] == (other if site == "4" else ordinary)[0][3] > 0
            assert row[4:] == (other if site == "j" else ordinary)[0][4:]
            assert all(changed[1][e] == ordinary[1][e] for e in EDGES if e != "4j")
            assert changed[1]["4j"] - ordinary[1]["4j"] == UNIT*(row[5]-ordinary[0][5])
            local.append([label, site, alternate, show(row[3]), show(row[4]), row[5], row[7]])
    # 7 is also absent from 19. Test both sizes of increase.
    for n in (1, 2):
        assert trial(low, high, extra=n*UNIT//2)[0] == trial(low, high, TRIANGLE[:n])[0]
    return {"transfer_columns": ["recipient", "edges", "12D2", "senders", "p"],
            "transfers": transfers,
            "delivery_columns": ["copy", "site", "arrival", "12D4", "12Dj", "p", "g"],
            "deliveries": local,
            "restored_each_delivery": True, "equal_j_row_transfers": 2,
            "common_j_offset": 1, "matched_increases_to_Q27": ["1/2", "1"]}


def hand():
    words = ("AABBAAAA", "AABAAAAB")
    left, right = (run(word)[0] for word in words)
    delta = check_difference(left, right, 1)
    past = [run(word + "B"*6 + "A") for word in words]
    low, high = (item[0] for item in past)
    assert past[0][1] == past[1][1] and check_difference(low, high, 1) == delta
    assert [item[3] for item in past] == [0, 1]
    pair = [run(word + "B"*6 + "AA")[2] for word in words]
    for rows, last in zip(pair, (1, 0)):
        assert [r[5] for r in rows] == [1]*2 + [0]*12 + [1, last]
        assert [r[7] for r in rows] == [0]*4 + [1]*12
    assert [[show(r[0]) for r in rows[-2:]] for rows in pair] == [
        ["-28/5", "-8/5"], ["-18/5", "2/5"]]

    def first(index, start=0):
        return next(t+1 for t in range(start, 16) if pair[0][t][index] != pair[1][t][index])

    assert (first(2), first(4), first(0, 8), first(2, 8), first(5)) == (4, 4, 9, 16, 16)
    return {"prefixes": words, "suffix": "B"*6 + "AA", "equal_j_contacts": len(past[0][1]),
            "Q_high_minus_low_at_8_and_15": delta,
            "first_unequal_block": {"senders": first(2), "12Dj": first(4),
                                    "12D2_in_suffix": first(0, 8), "p": first(5)},
            "block_4_senders_and_12Dj": [[rows[3][2], show(rows[3][4])] for rows in pair],
            "block_9_12D2": [show(rows[8][0]) for rows in pair],
            "last_two_columns": ["12D2", "senders", "12Dj", "p", "g"],
            "last_two": [[[show(r[0]), r[2], show(r[4]), r[5], r[7]] for r in rows[-2:]]
                         for rows in pair],
            **controls(low, high)}


def family(h):
    t, length = 22*h + 1, 3*h + 1
    counts, waits = [], []
    for d in range(h+1):
        word = "A"*(4*h) + "B" + "A"*(6*d) + "B"*(4*h-1) + "A"*(6*(h-d)) + "B"*(8*h+1)
        assert len(word) == t
        f, history, rows, w = run(word)
        assert all("2" in row[2] for c, row in zip(word, rows) if c == "A")
        assert w == 3*(4*h + 6*d)//8
        assert [r[2] for c, r in zip(word, rows) if c == "B"] == ["258"]*w + ["58"]*(12*h+1-w)
        assert [r[5] for r in rows] == [1]*(4*h) + [0]*(t-4*h)
        assert [r[7] for r in rows] == [0]*(8*h) + [1]*(t-8*h)
        if d == 0:
            baseline, common = f.copy(), history
        else:
            assert history == common and w >= counts[-1] + 2
            check_difference(baseline, f, w - counts[0])
        counts.append(w)
        future = [block(f, "A", []) for _ in range(length)]
        quiet = next(i for i, row in enumerate(future) if "2" in row[2])
        assert quiet == (60*h - 2 - 10*w + 19)//20 and 1 <= quiet <= 3*h
        for k, (d2, do, senders, d4, dj, p, _, g) in enumerate(future):
            assert d2 == UNIT * (Fraction(2, 5) - 12*h + 2*w + 4*k + 2*max(0, k-quiet))
            assert do > 0 and d4 > 0 and g
            assert senders == ("58o" if k < quiet else "258o")
            assert dj == UNIT * (18 + t - 12*h + 4*k if k < quiet else 4*(1 - 4*h + quiet))
            assert p == (k < quiet)
        waits.append(quiet)
    assert len(set(waits)) == h+1
    return {"h": h, "age": t, "suffix_length": length, "w_by_d": counts, "L_by_d": waits}


if __name__ == "__main__":
    print(json.dumps({"pictures": PICTURE, "units": "Q in strengths, drives as 12 D",
                      "hand": hand(), "family": [family(h) for h in (1, 2, 3, 8, 17, 32)]},
                     separators=(",", ":")))

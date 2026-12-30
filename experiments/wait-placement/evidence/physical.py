"""Four-site replay from a blank table. Run python3 -ISB physical.py >physical.json.

Test the supplied ten contacts with S low at 6 in the first round, against
the intact first round and S low at 9. The examiner fixes the contacts, the
single local interruption at receipt, and the common factors between rounds.
Only previous pulses and pair strengths carry over. The hand predictions
concern all pulses, signed inputs and retained strengths. One discrepancy,
including an unreported zero, defeats the corresponding finite prediction.
Comparisons, alternative continuations and classification are external.
"""
from fractions import Fraction as F
from itertools import combinations, product
import json

SITES = "SABC"
PAIRS = ("AB", "AC", "AS", "BC", "BS", "CS")
PREP = ("ABC", "SC", "A", "?S", "S?AB")
ROUND = ("C", "C?B", "C", "S?A", "BC", "SAB", "A", "S?B", "SAB", "AC")
RECEIPTS = ("AB", "A", "B", "")
HALF = F(1, 2)


class Field:
    """Simultaneous contacts. Numbers returned for intermediate sites are 3D."""

    def __init__(self):
        self.previous = ""
        self.q = {i: {j: F(0) for j in SITES if j != i} for i in SITES}

    def table(self):
        return tuple(self.q[i][j] for i, j in PAIRS)

    def contact(self, word, blocked=()):
        high, _, intermediate = word.partition("?")
        inputs = {}
        for i in intermediate:
            row = self.q[i]
            cue = [j for j in self.previous if j != i and (j, i) not in blocked]
            mean = sum(row.values()) / 3
            inputs[i] = 3 * sum((mean - row[j] for j in cue), F(0))
        active = "".join(i for i in SITES if i in high or inputs.get(i, 0) > 0)
        for i, j in combinations(active, 2):
            self.q[i][j] += F(1, len(active) - 1)
            self.q[j][i] = self.q[i][j]
        self.previous = active
        return active, inputs

    def retain(self, c):
        c = F(c)
        if not 0 < c <= 1:
            raise ValueError("A retention must be in (0,1].")
        for i, j in PAIRS:
            self.q[i][j] *= c
            self.q[j][i] = self.q[i][j]


def prepare(received, low=False, negative=False):
    if received not in RECEIPTS:
        raise ValueError(received)
    field = Field()
    prep = list(PREP)
    if negative:
        prep[1] = ""
    if low:
        prep[4] = "S?" + received
    record = [field.contact(word) for word in prep[:4]]
    blocked = () if low else tuple(("S", i) for i in "AB" if i not in received)
    record.append(field.contact(prep[4], blocked))
    return field, record


def physical(received, factors, change=6):
    """One round per factor, including the first round. Retain after contact 10.

    Each return item has ten pulse strings, the retained table in PAIRS order,
    and the three signed numerators at 2B, 4A and 8B in that round.
    """
    if change not in (None, 6, 9):
        raise ValueError(change)
    field, _ = prepare(received)
    rounds = []
    for n, c in enumerate(factors, 1):
        pulses, inputs = [], []
        for pos, word in enumerate(ROUND, 1):
            if n == 1 and pos == change:
                word = "AB"
            active, reads = field.contact(word)
            pulses.append(active)
            inputs.extend(reads.values())
        field.retain(c)
        rounds.append((tuple(pulses), field.table(), tuple(inputs)))
    return rounds


def contrasts(table):
    """Examiner's singleton numerators, keyed by recipient then sender."""
    q = dict(zip(PAIRS, table, strict=True))
    return {i+j: sum(q[pair] for pair in PAIRS if i in pair)
            - 3*q["".join(sorted((i, j)))] for i in SITES for j in SITES if i != j}


def triple(table):
    d = contrasts(table)
    return d["BC"], d["BA"], d["AC"]


def check_preparation():
    cases = {}
    for rec in RECEIPTS:
        field, record = prepare(rec)
        other, replacement = prepare(rec, low=True)
        assert record[:4] == [("ABC", {}), ("SC", {}), ("A", {}), ("S", {"S": 1})]
        assert record[4] == ("S" + rec, {i: int(i in rec) for i in "AB"})
        assert field.previous == other.previous == replacement[4][0]
        assert field.table() == other.table()
        cases[rec] = dict(receipt=record[4], table=field.table(), xza=triple(field.table()))
    blank, record = prepare("AB", negative=True)
    assert record[3:] == [("", {"S": 0}), ("S", {"A": 0, "B": 0})]
    return dict(preparation=PREP, deliveries=cases, without_SC=record)


def check_first():
    cases = {}
    for change in (None, 9, 6):
        entries = {}
        for rec in RECEIPTS:
            pulses, table, inputs = physical(rec, [1], change)[0]
            x, z, a = triple(table)
            i, j = int("A" in rec), int("B" in rec)
            assert inputs[:2] == (j-HALF, i-HALF)
            assert a == 2*i-HALF
            if change == 6:
                assert inputs[2] == (-1, -3*HALF, HALF, -3*HALF)[RECEIPTS.index(rec)]
                assert x == -HALF - i*j
                assert z == (-3*HALF, -2, 1, -2)[RECEIPTS.index(rec)]
                assert all(inputs)
            else:
                assert inputs[2] == (HALF, 0, 2, 0)[RECEIPTS.index(rec)]
                assert x == -HALF
                assert z == (1, -HALF, 5*HALF, -HALF)[RECEIPTS.index(rec)] - 3*HALF*(change == 9)
            entries[rec] = dict(pulses=pulses, inputs=inputs, table=table, xza=(x,z,a))
        cases[str(change)] = entries
    assert cases["6"]["AB"]["table"] == (5*HALF, 3*HALF, 2, 5*HALF, 1, 1)
    return cases


def check_rounds(received, factors, change=6):
    """Check every contact and each pair gain independently of the update loop."""
    rounds = physical(received, factors, change)
    preceding = prepare(received)[0].table()
    for n, (c, (pulses, table, inputs)) in enumerate(zip(factors, rounds, strict=True), 1):
        x, z, a = triple(preceding)
        b, u = int(x > 0), int(a > 0)
        early, late = int(n == 1 and change == 6), int(n == 1 and change == 9)
        g = int(z + b + HALF - 3*HALF*early > 0)
        assert inputs == (x, a, z + b + HALF - 3*HALF*early)
        assert u == int("A" in received)
        assert pulses == ("C", "BC" if b else "C", "C", "SA" if u else "S", "BC",
                          "AB" if early else "SAB", "A", "SB" if g else "S",
                          "AB" if late else "SAB", "AC")
        shift = HALF * (early + late)
        gain = (1+shift, 1, 1+u-shift, 1+b, 1+g-shift, 0)
        assert table == tuple(c*(old+add) for old, add in zip(preceding, gain))
        preceding = table
    return rounds


def bits(rounds, pos):
    return "".join("1" if inputs[pos] > 0 else "0" for _, _, inputs in rounds)


def releases(rounds):
    """First positive g among ordinary rounds following the transition."""
    return next((n for n, (_, _, d) in enumerate(rounds[1:], 2) if d[2] > 0), None)


def check_thresholds():
    # Both exact thresholds, nearby values and a delayed departure from unity.
    tiny = F(1, 10000)
    alphabet = (1,) + tuple(c+s for c in (F(1,3), F(1,4)) for s in (-tiny, 0, tiny))
    prefixes = list(product(alphabet, repeat=2))
    prefixes += [(1,)*k + (F(1,3), 1, F(3,4), 1, F(9,10)) for k in range(12)]
    prefixes += [(1,)*10]
    total = 0
    examples = {}
    for change, prefix, rec in product((None, 9, 6), prefixes, RECEIPTS):
        factors = prefix + (1,)*5
        rounds = check_rounds(rec, factors, change)
        total += len(rounds)
        if rec == "B" or (change is None and rec == "AB"):
            limit = 2  # already released
        elif change is None or (change == 9 and rec == "AB"):
            limit = 1
        else:
            limit = F(1,3) if rec == "AB" else F(1,4)
        cumulative = F(1)
        first = None
        for n, c in enumerate(factors[:-1], 2):
            cumulative *= c
            if cumulative < limit:
                first = n
                break
            if cumulative == limit:
                assert rounds[n-1][2][2] == 0
        assert releases(rounds) == first
        for n, (_, _, (x, a, dg)) in enumerate(rounds[1:], 2):
            assert (dg > 0) == (first is not None and n >= first)
            assert (x > 0) == (first is not None and n > first and (n-first) % 2 == 1)
            assert x and a
        if prefix == (1,1,F(1,3),1,F(3,4),1,F(9,10)) and rec in ("AB","A"):
            examples[str(change)+" "+rec] = dict(factors=factors,
                first_g=first, b=bits(rounds,0), g=bits(rounds,2),
                signed_g=[d[2] for _, _, d in rounds])
    return dict(prefixes=len(prefixes), rounds_checked=total, delayed=examples)


def probe(table, pulses, contacts, c=1):
    field = Field()
    for (i, j), value in zip(PAIRS, table, strict=True):
        field.q[i][j] = field.q[j][i] = value
    field.previous = pulses
    field.retain(c)
    return [field.contact(word) for word in contacts]


def compare(left, right, *, change=6, equal=True, first=(2,3), strict=True):
    """Same two continuations on every delivery history. Use the first for display."""
    n = len(left)
    assert len(right) == n
    report = dict(left=left, right=right, deliveries={})
    for tail in ((1,)*8, (F(2,3), 1, F(9,10), F(7,8))*2):
        histories = {}
        for rec in RECEIPTS:
            pair = [check_rounds(rec, factors+tail, change) for factors in (left, right)]
            if strict:
                assert all(all(d) for rounds in pair for _, _, d in rounds)
            histories[rec] = pair
        a, b = histories["AB"]
        assert [p for p, _, _ in a] == [p for p, _, _ in b]
        assert (a[n-1][1] == b[n-1][1]) == equal
        if equal:
            assert a[n:] == b[n:]
        missed = histories["A"]
        assert tuple(map(releases, missed)) == first
        for j in range(n, n+len(tail)):
            assert (missed[0][j][0][1] != missed[1][j][0][1]) == bool((first[1]-first[0]) % 2)
        for k in range(2):
            assert all((r[2][0],r[2][2]) == (s[2][0],s[2][2])
                       for r,s in zip(histories["A"][k], histories[""][k]))
        if tail[0] == 1:
            report["tail"] = tail
            for rec, pair in histories.items():
                report["deliveries"][rec] = [dict(b=bits(rounds,0), u=bits(rounds,1),
                    g=bits(rounds,2), first_ordinary_g=releases(rounds),
                    table=rounds[n-1][1], xza=triple(rounds[n-1][1])) for rounds in pair]
    return report


def make_record():
    p, q, s, t = F(1,5), F(3,10), HALF, F(10,21)
    left, right = (p,q,s,t), (q,p,t,s)
    data = dict(pairs=PAIRS, pulse_order=SITES, ordinary=ROUND, input_order=("2B","4A","8B"),
                preparation=check_preparation(), transition=check_first(), thresholds=check_thresholds())
    main = compare(left, right)
    data["strict"] = main
    data["through_reunion"] = {rec: [physical(rec, row) for row in (left, right)]
                                 for rec in RECEIPTS}
    assert [entry["xza"][0] for entry in main["deliveries"]["A"]] == [F(127,420), -F(113,420)]
    delayed = compare((F(9,10),)+left, (F(9,10),)+right, first=(3,4))
    for result, same in ((main, True), (delayed, False)):
        for h in range(2):
            ab = result["deliveries"]["AB"][h]
            only_b = result["deliveries"]["B"][h]
            assert ab["g"][0] == "0" and only_b["g"][0] == "1"
            assert all((x == y) == same for x,y in zip(ab["b"][2:], only_b["b"][2:]))
    data["delayed_strict"] = delayed
    data["with_unity"] = compare((p,q,1,F(10,11)), (q,p,F(10,11),1))
    data["equal_product"] = compare((p,1,1,F(3,4)), (q,F(2,3),F(3,4),1))
    data["change_9"] = compare(left, right, change=9, strict=False)
    original = compare((1,HALF,HALF,F(2,3)), (HALF,1,F(2,3),HALF),
                       change=None, first=(3,2), strict=False)
    data["unmodified"] = original
    durations = ((3,0,0,0,0,1,1,0,0,0), (3,1,0,0,0,0,0,0,1,0))
    data["rational_rate"] = compare(*(tuple(HALF**d for d in row) for row in durations),
                                    first=(2,2))
    k = F(9,10)
    v = q/(1-k*(q-p))
    w = q/(1-v*(q-p))
    temporary = compare((p,k,v,w,q), (q,k,p,v,w), first=(2,4))
    a, b = temporary["deliveries"]["A"]
    assert [j for j, (u,r) in enumerate(zip(a["b"],b["b"]), 1) if u != r] == [3]
    data["temporary"] = temporary
    short = compare((p,q,F(5,9)), (q,p,F(5,9)), equal=False)
    words = ("CS", "S", "S?C")
    tests = [probe(entry["table"], "AC", words) for entry in short["deliveries"]["AB"]]
    assert [test[-1][1]["C"] for test in tests] == [F(1,15), -F(2,45)]
    short["probe"] = dict(words=words, records=tests)
    data["short"] = short
    perturbations = {}
    base = contrasts(main["deliveries"]["AB"][0]["table"])
    assert all((2*x).denominator != 1 for x in base.values())
    for e in (-F(1,10000), F(1,10000)):
        trial = compare((p,q,s,t+e), (q,p,t+e,s), equal=False)
        tables = [entry["table"] for entry in trial["deliveries"]["AB"]]
        assert tuple(x-y for x,y in zip(*tables)) == tuple(e*F(21,20)*d for d in (1,1,2,1,2,0))
        values = list(map(contrasts, tables))
        for d in values:
            for key,x in d.items():
                assert (2*x).denominator != 1 and (2*x)//1 == (2*base[key])//1
        # A common wait chosen on the copy can put the mean input at 1.
        # Two SAB groups then make the opposite signs observable directly.
        words = ("SAB", "SAB", "A", "?B")
        midpoint = 2/(values[0]["BA"]+values[1]["BA"])
        tests = [probe(table, "AC", words, midpoint) for table in tables]
        i, j = (test[-1][1]["B"] for test in tests)
        assert i == -j and i*e > 0
        perturbations[str(e)] = dict(tables=tables, d=values,
            midpoint_probe=dict(factor=midpoint, words=words, records=tests))
        if e > 0:
            factor = F(394,395)
            tests = [probe(table, "AC", words, factor) for table in tables]
            assert tests[0][-1][0] != tests[1][-1][0]
            perturbations["probe"] = dict(factor=factor, words=words, records=tests)
    # The crossing indices are determined before the variable factor.
    # Hence both intact tables, and all 24 contrasts, are affine in e.
    # Locate the closest half-unit boundary in each direction.
    cutoffs = []
    for side, values in enumerate(perturbations["1/10000"]["d"]):
        for key, initial in base.items():
            slope = 10000*(values[key] - initial)
            if slope:
                lo = (2*initial//1)*HALF
                for target in (lo, lo+HALF):
                    cutoffs.append(((target-initial)/slope, side, key, target))
    lower = max(row for row in cutoffs if row[0] < 0)
    upper = min(row for row in cutoffs if row[0] > 0)
    assert lower == (-F(10,8841), 0, "BA", 1)
    assert upper == (F(170,4053), 0, "CS", 2)
    for (e, _, key, _), words, expected in [
            (lower, ("SAB","SAB","A","?B"), F(1,842)),
            (upper, ("CS","AB","?C"), F(17,193))]:
        trial = compare((p,q,s,t+e), (q,p,t+e,s), equal=False)
        tests = [probe(entry["table"], "AC", words) for entry in trial["deliveries"]["AB"]]
        assert [test[-1][1][key[0]] for test in tests] == [0, expected]
        perturbations[str(e)] = dict(words=words, records=tests)
    data["stability"] = dict(base=base, lower=lower, upper=upper, **perturbations)
    return data


if __name__ == "__main__":
    print(json.dumps(make_record(), indent=2, default=str))

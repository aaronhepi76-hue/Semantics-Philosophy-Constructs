"""Four sites, literal contacts. Run with python3 -ISB tiny.py.

Comparison recorded before the run, from agenda/reading-a-use/small-actual.md
and papers/{one-signal-two-uses,what-the-recipients-retain}.md at ea0ac7e.
Use every 1, 2 and 3 cycle positive prefix with receipt subsets and at most
one offered activity per recipient per cycle (A before J). Stop just before
last restoration. Separate out histories with zero uses left at J.

The designer gives contacts and timing, including J's earlier opportunities.
At 22 J should see S alone and answer 1-x, then x after either a named real
loss at S or blocking A at all four S reads. A change to J without the stated
S response and changed joint gain would not establish the proposed route.
Compare both real losses separately, block S at the two earlier intermediate
J reads, and exchange just the changed gain. Test the direct opening AJ
gain too. Its loss could prevent a switch despite a good intermediate copy.
Check the common gains at 27, 38 and 66, allowing pulse differences at 27.
After forced resumption compare against no insertion. A changed later pulse
would refute preservation. Also try one case outside the count condition.
Only the examiner uses the counts, labels, intervention rules and traces.

Follow-up after seeing unequal final gains on some extra diagnostic copies.
Do these numerical differences lead to different ordinary responses? Use
the same three further cycles for all such controls, offering both activities
each time and a receipt at J in the second cycle only. Record the first
pulse discrepancy or its absence. This is additional to the comparisons
of all sixteen next cycles for the original four A-delivery trials.
"""

from collections import Counter
from itertools import combinations, product
import json
from typing import NamedTuple


SITES = "SAJC"
PAIRS = tuple(a+b for a, b in combinations(SITES, 2))
ROW = {i: {j: k for k, edge in enumerate(PAIRS) if i in edge
           for j in edge if j != i} for i in SITES}
SUBSETS = ("", "A", "J", "AJ")
CHOICES = tuple(product(SUBSETS, repeat=2))
RESTORE = ["AJ", "AJ", "SC"]
FOLLOW = (("", "AJ"), ("J", "AJ"), ("", "AJ"))
PARTS = {"I": 7, "II": 11, "III": 14, "IV": 18}
SELECT = {(0, 1): "I", (1, 1): "II", (1, 0): "III", (0, 0): "IV"}
GAIN = {"I": (8, "JC"), "II": (11, "SJ"), "III": (15, "JC"), "IV": (18, "SJ")}
J_TESTS = (8, 15, 22, 25, 27, 38)

# One list, irrespective of which sites pulse.
WORD = (
    ["S", "J?A"] * 2
    + ["JC", "?A", "?S", "C?J"]
    + ["S", "?A", "J?S"]
    + ["S", "JC?A", "?S", "C?J"]
    + ["JC", "JC?A", "J?S"]
    + ["SJ", "SJ", "S", "S?J", "JC", "S", "C?J", "S", "S?J"]
    + ["AS", "AC", "JC", "J?A"] * 2 + ["SJ", "S", "S?J"]
    + ["AJC"] + ["AS"] * 6 + ["SJ"] * 3 + ["SC"] * 8
    + ["AJ"] * 5 + ["AC"] * 5
)
assert len(WORD) == 66
assert tuple(i for i, w in enumerate(WORD, 1) if "?J" in w) == J_TESTS


class Frame(NamedTuple):
    q: tuple[int, ...]                    # Twice each strength
    pulses: str                           # The new pulses, in S A J C order
    reads: dict[str, tuple[str, int]]     # Arrivals and twice the signed numerator


def signed(q, site, arrivals):
    row = ROW[site]
    return len(arrivals) * sum(q[e] for e in row.values()) - 3 * sum(
        q[row[j]] for j in arrivals)


def difference(after, before):
    return tuple(b - a for b, a in zip(after.q, before.q, strict=True))


def contact(before, word, blocked=(), edit=None):
    high, _, intermediate = word.partition("?")
    active = set(high)
    reads = {}
    for i in intermediate:
        arrivals = "".join(j for j in before.pulses if j != i and j+i not in blocked)
        d = signed(before.q, i, arrivals)
        reads[i] = arrivals, d
        if d > 0:
            active.add(i)
    pulses = "".join(i for i in SITES if i in active)
    q = list(before.q)
    if len(active) >= 2:
        # No group of four occurs here. All quantities are exact half units.
        assert len(active) in (2, 3)
        for a, b in combinations(pulses, 2):
            q[ROW[a][b]] += 2 // (len(active) - 1)
    if edit:
        # Examiner changes one increase AFTER all responses on this contact.
        pair, amount = edit
        e = PAIRS.index(pair)
        q[e] += amount
        assert q[e] >= before.q[e]
    return Frame(tuple(q), pulses, reads)


def insert(start, a_losses=(), s_losses=(), edits=None):
    blocked = {i: ("AS",) for i in a_losses}
    blocked.update({i: ("SJ",) for i in s_losses})
    edits = edits or {}
    frames = [start]
    for i, word in enumerate(WORD, 1):
        frames.append(contact(frames[-1], word, blocked.get(i, ()), edits.get(i)))
    return frames


def force(frame, words):
    for word in words:
        assert "?" not in word
        frame = contact(frame, word)
    return frame


PREPARED = force(Frame((0,) * 6, "", {}), ["SAJ", "AJ", "AJ", ""])


def cycle(start, received, offered):
    # No forced restoration at the end. Realise subsets by delivery alone.
    words = ["C", "?S", "C?AJ", "SA", "SJ"]
    for site in offered:
        words.extend(["S", "C?"+site, "S", "S?"+site])
    missed = tuple("S"+i for i in "AJ" if i not in received)
    frames = []
    for n, word in enumerate(words, 1):
        start = contact(start, word, missed if n == 3 else ())
        frames.append(start)
    return frames


def earlier(history):
    frame = PREPARED
    remaining = Counter()
    successes = Counter()
    for k, (received, offered) in enumerate(history):
        if k:
            frame = force(frame, RESTORE)
        steps = cycle(frame, received, offered)
        assert steps[1].pulses == "S" and steps[2].pulses == received+"C"
        remaining.update(received)
        for j, site in enumerate(offered):
            answer = int(remaining[site] > 0)
            assert all((site in steps[6+4*j+h].pulses) == answer for h in (0, 2))
            successes[site] += answer
            remaining[site] -= answer
        frame = steps[-1]
        for site in "AJ":
            assert signed(frame.q, site, "S") == 2*remaining[site] - 1
        assert signed(frame.q, "S", "A") == 2*(successes["J"] - 2*successes["A"]) - 3
    return frame, remaining, successes


def resume(start, end):
    # Compare no insertion with the common end of the four A-delivery trials.
    # Every future contact with common previous pulses preserves a uniform shift.
    def same(a, b):
        assert (a.pulses, a.reads) == (b.pulses, b.reads)
        assert difference(b, a) == (16,) * 6

    a, b = start, end
    for word in RESTORE:
        a, b = contact(a, word), contact(b, word)
        same(a, b)
    for choice in CHOICES:
        one = cycle(a, *choice)
        two = cycle(b, *choice)
        for plain, inserted in zip(one, two, strict=True):
            same(plain, inserted)
        same(force(one[-1], RESTORE), force(two[-1], RESTORE))
    return a, b


def later_difference(start, end):
    """Earliest ordinary pulse difference on FOLLOW, relative to no insertion."""
    a, b = start, end
    for k, choice in enumerate(FOLLOW, 1):
        one = cycle(force(a, RESTORE), *choice)
        two = cycle(force(b, RESTORE), *choice)
        for n, (a, b) in enumerate(zip(one, two, strict=True), 1):
            if a.pulses != b.pulses:
                return {"cycle": k, "contact": n, "plain": a.pulses, "altered": b.pulses}
    return None


def bits(t, positions, site):
    return "".join("1" if site in t[i].pulses else "0" for i in positions)


def read(t, i):
    return t[i].reads["J"][1]


def verify(t, x, p, changed):
    # These checks use the proposed predictions only after the literal replay.
    assert bits(t, (2, 4), "A") == str(x)*2
    assert bits(t, (6, 10, 13, 17), "A") == ("0110" if x else "1001")
    expected = ((1-x)*p, x*p, (1-x)*(1-p), x*(1-p))
    if changed:
        expected = (0, 0, 1-p, 1-p)
    assert bits(t, PARTS.values(), "S") == "".join(map(str, expected))
    for i in (8, 15):
        assert t[i].reads["J"][0] == t[i-1].pulses
        assert ("J" in t[i].pulses) == ("S" in t[i-1].pulses)
    u = sum(t[i].pulses == "SJ" for i in (11, 18))
    v = sum(t[i].pulses == "JC" for i in (8, 15))
    assert (u, v) == ((1-p, 1-p) if changed else (x, 1-x))
    assert t[21].pulses == "S" and t[22].reads["J"] == ("S", 4*x + 2*v - 4*u - 1)
    assert ("J" in t[22].pulses) == (x if changed else 1-x)
    assert (read(t, 25), read(t, 27)) == (1-2*v, 3-4*v)
    assert signed(t[27].q, "J", "S") == -1
    assert bits(t, (31, 35), "A") == str(1-x)*2
    assert read(t, 38) == 3-4*x
    assert difference(t[38], t[0]) == (4, 10, 0, 5, 5, 15)
    assert difference(t[66], t[0]) == (16,) * 6


def brief(t):
    return {
        "A": bits(t, (6, 10, 13, 17), "A"),
        "S": bits(t, PARTS.values(), "S"),
        "J": bits(t, J_TESTS, "J"),
        "J_input2": [read(t, n) for n in J_TESTS],
        "gain2_at_22": difference(t[21], t[0]),
        "gain2_end": difference(t[66], t[0]),
        "later_difference": later_difference(t[0], t[-1]),
    }


def rows(t):
    out = []
    for i, word in enumerate(WORD, 1):
        f = t[i]
        seen, d = next(iter(f.reads.values()), (None, None))
        out.append({"n": i, "contact": word, "previous": t[i-1].pulses, "seen": seen,
                    "input2": d, "pulses": f.pulses, "q2": f.q,
                    "gain2": difference(f, t[i-1]), "jS2": signed(f.q, "J", "S")})
    return out


def routes(start, x, p, keep=False):
    part = SELECT[x, p]
    chosen = PARTS[part]
    ordinary = insert(start)
    actual = [n for n in PARTS.values() if "A" in ordinary[n].reads["S"][0]]
    assert len(actual) == 2 and chosen in actual
    other = next(n for n in actual if n != chosen)
    trials = {
        "intact": ordinary, "single": insert(start, [chosen]),
        "other": insert(start, [other]), "fixed": insert(start, PARTS.values())
    }
    single = trials["single"]
    for name, t in trials.items():
        effective = name in ("single", "fixed")
        verify(t, x, p, effective)
        # Nonselected loss may change the local input without changing a pulse.
        ref = single if effective else ordinary
        assert all(t[i][:2] == ref[i][:2] for i in range(67))
        assert t[27].q == ordinary[27].q and t[28:] == ordinary[28:]
    assert ordinary[:chosen] == single[:chosen]
    assert single[chosen].reads["S"][0] == ordinary[chosen].reads["S"][0].replace("A", "")
    assert ("S" in ordinary[chosen].pulses) != ("S" in single[chosen].pulses)
    assert (ordinary[27].pulses != single[27].pulses) == (x != p)
    common_at = 22 if x == p else 27
    assert all(ordinary[i].q != single[i].q for i in range(GAIN[part][0], common_at))
    assert ordinary[common_at].q == single[common_at].q
    assert ordinary[common_at+1:] == single[common_at+1:]

    tests = {name: brief(t) for name, t in trials.items()} if keep else {}
    pos, edge = GAIN[part]
    change = -2 if p else 2
    diffs = tuple(change if pair == edge else 0 for pair in PAIRS)
    assert all(difference(single[i], ordinary[i]) == diffs for i in range(pos, 22))
    assert all(single[i].pulses == ordinary[i].pulses for i in range(pos+1, 22))
    for name, base, rival, cuts, adjustment in (
            ("intact", ordinary, single, (), change),
            ("single", single, ordinary, (chosen,), -change)):
        # Exchange the increase alone. The responding sites at pos stay fixed.
        swap = insert(start, cuts, edits={pos: (edge, adjustment)})
        assert swap[:pos] == base[:pos]
        assert swap[pos][1:] == base[pos][1:] and swap[pos].q == rival[pos].q
        assert swap[pos+1:] == rival[pos+1:]
        if keep:
            tests[name+"_exchange_gain"] = brief(swap)

        for stops in ((8,), (15,), (8, 15)):
            blocked = insert(start, cuts, stops)
            lost = sum("S" in base[n-1].pulses for n in stops)
            assert all(blocked[n].reads["J"] == ("", 0) for n in stops)
            assert all(blocked[n].pulses == "C" for n in stops)
            assert read(blocked, 22) == read(base, 22) - 2*lost
            assert difference(blocked[21], base[21]) == (0, 0, 0, 0, 0, -2*lost)
            if len(set(difference(blocked[-1], start))) > 1:
                assert later_difference(start, blocked[-1]) is not None
            if keep:
                tests[name+"_block_S_at_"+"_".join(map(str, stops))] = brief(blocked)

        if x:
            for n in (2, 4):
                direct = insert(start, cuts, edits={n: ("AJ", -2)})
                assert direct[n].pulses == base[n].pulses == "AJ"
                assert all(direct[i].pulses == base[i].pulses for i in range(1, 22))
                assert difference(direct[21], base[21]) == (0, 0, 0, -2, 0, 0)
                assert read(direct, 22) == read(base, 22) - 2
                assert ("J" in direct[22].pulses) == (name == "single" and p == 1)
                assert later_difference(start, direct[-1]) is not None
                if keep:
                    tests[name+"_lose_AJ_at_"+str(n)] = brief(direct)
    if keep:
        return tests, ordinary, single, actual, common_at
    return ordinary[-1]


def label(history):
    return " ".join((received or "-")+"/"+(offered or "-") for received, offered in history)


def pack(f):
    return {"q2": f.q, "pulses": f.pulses}


def example(x, p):
    history = [("J" if p else "", "J")] * 2 + [("A" if x else "", "")]
    start, counts, successes = earlier(history)
    assert counts["A"] == x and not counts["J"] and successes["J"] == 2*p
    assert int(signed(start.q, "S", "A") > 0) == p
    tests, ordinary, single, actual, common = routes(start, x, p, True)
    plain, inserted = resume(start, ordinary[-1])
    part = SELECT[x, p]
    pos, edge = GAIN[part]
    return {
        "x": x, "P": p, "history": label(history), "start": pack(start),
        "a2": signed(start.q, "A", "S"), "y2": signed(start.q, "S", "A"),
        "actual": actual, "part": part, "cut": PARTS[part],
        "gain_contact": pos, "pair": edge, "gain_change2": -2 if p else 2,
        "Q_equal_again": common, "state_equal_again": common+1,
        "intact": rows(ordinary), "single": rows(single), "tests": tests,
        "restored_plain": pack(plain), "restored_inserted": pack(inserted),
    }


def enumerate_histories():
    # Include the actual words under each case. No deduplication by final state.
    histories = {str(x)+str(p): [] for x, p in product((0, 1), repeat=2)}
    lengths = []
    gain_losses = Counter()
    totals = Counter()
    for k in (1, 2, 3):
        counts = Counter()
        total = 0
        for hist in product(CHOICES, repeat=k):
            total += 1
            start, remaining, successes = earlier(hist)
            if remaining["J"]:
                continue
            x = int(remaining["A"] > 0)
            p = int(signed(start.q, "S", "A") > 0)
            key = str(x)+str(p)
            counts[key] += 1
            histories[key].append(label(hist))
            if x:
                gain_losses["switch_survives" if p else "switch_lost"] += 1
            if successes["J"]:
                totals["prior_J_success"] += 1
            end = routes(start, x, p)
            resume(start, end)
        assert total == 16**k
        assert sum(counts.values()) == 4**k * {1: 3, 2: 10, 3: 35}[k]
        lengths.append({"cycles": k, "all": total, "eligible": sum(counts.values()),
                        "xP": {key: counts[key] for key in histories}})
        totals["all"] += total
        totals["eligible"] += sum(counts.values())
    return {"by_length": lengths, "totals": totals, "xP": {key: len(v) for key, v in histories.items()},
            "lose_one_AJ_for_x1": gain_losses, "histories": histories}


def controls():
    # The one-cycle controls isolate opening interference and the count premise.
    start, remaining, _ = earlier([("A", "")])
    assert remaining["A"] == 1 and remaining["J"] == 0
    tests = routes(start, 1, 0, True)[0]
    names = ["intact", "single", "intact_lose_AJ_at_2", "single_lose_AJ_at_2"]
    assert [tests[n]["J_input2"][2] for n in names] == [-1, 1, -3, -1]
    off, remaining, _ = earlier([("AJ", "")])
    assert remaining["A"] == remaining["J"] == 1
    wrong = insert(off)
    assert wrong[21].pulses == "S" and wrong[22].reads["J"] == ("S", 1)
    assert wrong[22].pulses == "SJ"
    return {
        "opening": {"history": "A/-", "x": 1, "P": 0, "rJ": 0, "cut": 14,
                    "tests": {n: tests[n] for n in names}},
        "outside": {"history": "AJ/-", "x": 1, "P": 0, "rJ": 1, "intact": brief(wrong)}
    }


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep the checks enabled.")
    report = {
        "schema": {
            "sites": SITES, "pairs": PAIRS,
            "units": "All q2, input2, jS2, a2, y2, change2 and gain2 values use half units.",
            "history": "Each cycle is receipts/offers, '-' empty. Offer A before J. Keys xP give x then P.",
            "rows": "1-based. previous precedes the contact. seen excludes self and cuts. "
                    "input2 is twice the numerator for the intermediate site, null at forced steps. "
                    "pulses, q2 and jS2 (J on S) are after the contact. gain2 is this step only.",
            "tests": "A, S, J bits in contact orders below. gain2_at_22 is cumulative before 22. "
                     "gain2_end is cumulative after 66. single cuts one actual A delivery at S. "
                     "other cuts the remaining actual delivery instead. fixed blocks all four positions. "
                     "exchange_gain exchanges only the named pair gain with the other copy. "
                     "later_difference gives the first pulse difference from no insertion on follow, "
                     "numbering each cycle from C after restoration. Null means none in these cycles.",
            "A": [6, 10, 13, 17], "S": PARTS, "J": J_TESTS, "restore": RESTORE,
            "continuation": "All 16 next receipt and opportunity subset pairs after restoration.",
            "follow": label(FOLLOW)
        },
        "examples": [example(x, p) for x, p in product((0, 1), repeat=2)],
        "controls": controls(),
        "coverage": enumerate_histories(),
    }
    print(json.dumps(report, separators=(",", ":")))


if __name__ == "__main__":
    main()

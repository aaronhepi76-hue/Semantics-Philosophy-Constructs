"""Three sites. Run from the study root with python3 -ISB evidence/receipt_reference.py.

The supplied contacts and interventions follow agenda/gaps/{recipient,limits}.md.
Compare actual responses at 2 with those on copies given 1 or silence. A second
schedule removes optional writes. Identical sampled pulses there would defeat
an inference of dependence on a write from those pulses alone. The separate
position trial reads 3. The field receives no labels or predicted responses.
"""
import json
from fractions import Fraction as F
from typing import NamedTuple


EDGES = ("12", "13", "23")
ZERO = (F(0),) * 3
HALF = F(1, 2)
EPS = F(1, 2**64)
FACTORS = (F(1, 4), HALF - EPS, HALF, HALF + EPS, F(3, 4), F(1))
INTERRUPT = (1, 2, 30)
FOLLOW = 30
BLOCKS = max(INTERRUPT) + FOLLOW


def contact(q, previous, high, middle, unit):
    """The ordinary rule with at most one intermediate site, before any edit."""
    drive = None
    active = high
    if middle:
        row = {e.replace(middle, ""): w for e, w in zip(EDGES, q) if middle in e}
        cue = set(previous) - {middle}
        drive = len(cue) * sum(row.values()) / len(row) - sum(row[j] for j in cue)
        if drive > 0:
            active = "".join(sorted(high + middle))
    if len(active) >= 2:
        amount = unit / (len(active) - 1)
        q = tuple(w + amount if set(e) <= set(active) else w for e, w in zip(EDGES, q))
    return q, active, drive


class State(NamedTuple):
    q: tuple = ZERO
    mask: str = ""
    other: tuple = ZERO  # no decay, subsequent increases weighted by 1/C
    C: F = F(1)

    def gap(self, c):
        assert 0 < c <= 1
        result = self._replace(q=tuple(c * w for w in self.q), C=c * self.C)
        assert result.mask == self.mask
        assert result.q == tuple(result.C * w for w in result.other)
        return result

    def step(self, high="", middle="", intercept=False):
        p = self.mask
        if intercept:  # withhold 1 at the sole intermediate site after emission
            p = p.replace("1", "")
        q, mask, drive = contact(self.q, p, high, middle, F(1))
        other, match, d = contact(self.other, p, high, middle, 1 / self.C)
        assert mask == match and q == tuple(self.C * w for w in other)
        assert drive is None or drive == self.C * d
        return State(q, mask, other, self.C), drive

    def force(self, *groups):
        s = self
        for group in groups:
            s, _ = s.step(group)
        return s


def probes(cue, sent, partner, target, native):
    """Change only the arrival on separate copies. Return the two forced results."""
    silent, supplied = [], []
    for arrival, results in (("", silent), ("1", supplied)):
        # Replace the sender opportunity, or insert a step after the sender acted.
        for start in (cue, sent):
            copy = start.force(arrival)
            assert copy.q == sent.q == cue.q and copy.mask == arrival
            results.append(copy.step(partner, target))
        assert results[0] == results[1]
    blocked = sent.step(partner, target, intercept=True)
    restored = sent.step(partner, target)
    assert blocked == silent[0] and restored == native
    assert native == (supplied if sent.mask else silent)[0]
    (off, d0), (on, d1) = silent[0], supplied[0]
    assert d0 == 0 and off.mask == partner and off.q == sent.q
    return on, d1


class Reading(NamedTuple):
    sender_drive: F
    sent: str
    y: F
    drive: F
    mask: str
    added: F
    if_supplied: bool | None

    def received(self):
        return "2" in self.mask


def receipt(start, edit="", probe=False):
    cue = start.force("3")
    sent, d1 = cue.step(middle="1")
    high = "" if edit in ("no high", "restore high") else "3"
    out, d2 = sent.step(high, "2")
    y = sent.q[2] - sent.q[0]
    possible = None
    if probe:
        on, d = probes(cue, sent, high, "2", (out, d2))
        possible = "2" in on.mask
        assert d == y / 2 and possible == (y > 0)
        assert on.q[2] - sent.q[2] == int(possible and high == "3")
    if edit in ("erase", "restore write"):
        # Undo only the table change, keeping the pulse set actually formed.
        out = out._replace(q=sent.q, other=sent.other)
    if edit in ("restore high", "restore write"):
        # Reinsert the missing 23 increase without overwriting the actual mask.
        assert out.q == sent.q
        replacement = sent.force("23") if "2" in out.mask else sent
        out = out._replace(q=replacement.q, other=replacement.other)
    assert out.q[:2] == sent.q[:2]
    return out, Reading(d1, sent.mask, y, d2, out.mask, out.q[2] - sent.q[2], possible)


def block(start, edit="", probe=False):
    simple = edit == "no optional writes"
    s, first = receipt(start, "no high" if simple else edit, probe)
    s = s.force("12", "13")
    if not simple:
        s = s.force("12", "13")
    s, second = receipt(s, "no high" if simple else "", probe)
    return s.force("23"), first, second


def check_block(result, a, c, y, simple=False, omit=False):
    """Hand recurrence and strict threshold predictions used only after simulation."""
    end, first, second = result
    for index, r in enumerate((first, second)):
        assert r.sender_drive == (c if a else -c) and r.sent == ("1" if a else "")
        assert r.y == y and r.drive == (y / 2 if a else 0)
        assert r.received() == (a and y > 0)
        write = r.received() and not simple and not (omit and index == 0)
        assert r.added == int(write)
        y += write
        if index == 0:
            y -= 1 if simple else 2
    assert end.q[2] - end.q[0] == y + 1
    return y + 1


def bits(*readings):
    return "".join(str(int(r.received())) for r in readings)


def interruption(start, intact, a, c, k):
    dropped = block(start, "no high", True)
    erased = block(start, "erase", True)
    assert block(start, "restore write", True) == intact
    repaired = block(start, "restore high", True)
    # Dropping high 3 and editing only the increase disagree on that mask.
    # The next forced 12 overwrites the difference in both matched comparisons.
    assert dropped[1].mask + "3" == erased[1].mask == intact[1].mask
    assert repaired[1].mask == dropped[1].mask
    assert dropped[1].drive == erased[1].drive == intact[1].drive
    assert dropped[0] == erased[0] and dropped[2] == erased[2]
    assert repaired[0] == intact[0] and repaired[2] == intact[2]
    y = check_block(erased, a, c, intact[1].y, omit=True)
    end, first, second = erased
    tail = set()
    for _ in range(FOLLOW):
        later = block(end)
        y = check_block(later, a, c, y)
        end = later[0]
        tail.add(bits(*later[1:]))
    assert len(tail) == 1
    if not a:
        assert erased == intact and tail == {"00"}
    elif c <= HALF:
        assert bits(first, second) == "10" and tail == {"00"}
    elif k == 1:
        assert bits(first, second) == "10" and tail == {"10"}
    else:
        assert bits(first, second) == "11" and tail == {"11"}
    return [bits(first, second), tail.pop()]


def repeat(a, c):
    last = "" if a else "13"
    prepared = State().force("12", "12", *("23",) * 4, *(last,) * 4)
    normal = simple = prepared.force("").gap(c)
    assert normal.q == (2*c, 0 if a else 4*c, 4*c) and not normal.mask
    assert block(prepared.gap(c)) == block(prepared.force("3").gap(c)) == block(normal)
    possible = [0, 0]
    interrupted = {}
    for k in range(1, BLOCKS + 1):
        intact = block(normal, probe=True)
        control = block(simple, "no optional writes", True)
        initial = 2*c + (k - 1) * ((c > HALF) if a else -1)
        check_block(intact, a, c, initial)
        check_block(control, a, c, 2*c, simple=True)
        assert bits(*intact[1:]) == bits(*control[1:])
        assert all(r.sent == t.sent and r.mask == t.mask + "3"
                   for r, t in zip(intact[1:], control[1:]))
        assert control[0].q == tuple(w + 1 for w in simple.q)
        for i, reading in enumerate(intact[1:]):
            if reading.if_supplied:
                assert possible[i] == k - 1  # eligible blocks form a prefix
            possible[i] += reading.if_supplied
        if k in INTERRUPT:
            interrupted[k] = interruption(normal, intact, a, c, k)
        if k == 1:
            second_y = [str(intact[2].y), str(control[2].y)]
            supplied = [int(intact[2].if_supplied), int(control[2].if_supplied)]
        normal, simple = intact[0], control[0]
    expected = [BLOCKS, BLOCKS * (c > HALF)] if a else [1 + (c > HALF), 0]
    assert possible == expected
    return dict(native=bits(*intact[1:]), supplied_prefix_lengths=possible,
                second_y=second_y, second_supplied=supplied, omissions=interrupted)


def persistence(c):
    held = State().force("12", "12", "3").gap(c)
    reads = [held.force(*frames).step(middle="1")
             for frames in ((), ("",), ("3",), ("13",))]
    assert [d for _, d in reads] == [c, 0, c, c - HALF]
    assert [s.mask for s, _ in reads] == ["1", "", "1", "1" if c > HALF else ""]
    return "".join(str(int("1" in s.mask)) for s, _ in reads)


def at_three(start, expected_x):
    """Read 3 after the fixed test. Vary 23 on copies before forcing 13."""
    for count in (0, 1, 2):
        cue = start.force(*("23",) * count, "13")
        sent, d1 = cue.step(middle="1")
        result, d3 = sent.step("2", "3")
        on, d = probes(cue, sent, "2", "3", (result, d3))
        y = sent.q[2] - sent.q[1]
        assert d1 == expected_x / 2 and (sent.mask == "1") == (d1 > 0)
        assert d == y / 2 and d3 == (d if sent.mask else 0)
        assert ("3" in on.mask) == (count == 2)
        assert result.q[2] - sent.q[2] == int("3" in result.mask) == int(d3 > 0)
    return str(int("3" in result.mask)), y


def prepare(n):
    return State().force("" if n == 1 else "12", "12", "")


def position(w):
    """Move one common 12 while keeping the overall factor fixed."""
    C = F(1, 4)
    masks = []
    for n in (1, 2):
        first = prepare(n).gap(C / w).force("12")
        positioned = first.gap(w)
        assert first.mask == positioned.mask == "12" and positioned.C == C
        assert positioned.q == (n*C + w, 0, 0)
        pulse, y = at_three(positioned, n*C + w - 1)
        assert y == 1
        masks.append(pulse)
    return "".join(masks)


def further_gaps():
    """Separate recipient control from intervals.md, cases 1, 3 and 4."""
    rows = {}
    for order in ((F(3, 4),), (F(3, 4), F(2, 3)), (F(2, 3), F(3, 4))):
        masks = []
        for n in (1, 2):
            if len(order) == 1:
                start = prepare(n).gap(F(1, 4)).force("12").gap(order[0])
                x = (F(n, 4) + 1)*order[0] - 1
            else:
                first, last = order
                start = prepare(n).gap(F(1, 5)).force("13", "").gap(first)
                start = start.force("12", "12", "").gap(last)
                x = (F(n, 5) - 1)*first*last + 2*last - 1
            pulse, y = at_three(start, x)
            assert y == (1 if len(order) == 1 else HALF)
            masks.append(pulse)
        rows[",".join(map(str, order))] = {"site_3": "".join(masks), "y": str(y)}
    return rows


def main():
    weights = (F(1, 4), HALF, F(5, 8), F(3, 4), F(1))
    print(json.dumps({
        "blocks": BLOCKS, "after_omission": FOLLOW,
        "half_offset": str(EPS),
        "reading_order": "first,second",
        "second_comparison": "block 1 with optional writes, without optional writes",
        "omissions": "block of omitted first increase, each following block",
        "retained_3": "immediate, low, 3, 13",
        "repetitions": {str(c): {"A": repeat(True, c), "B": repeat(False, c),
                                 "retained_3": persistence(c)} for c in FACTORS},
        "position_site_3_one_then_two": {str(w): position(w) for w in weights},
        "further_gaps_one_then_two": further_gaps()
    }, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()

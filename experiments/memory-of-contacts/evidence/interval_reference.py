"""Independent replay of two-recipients.md and qualifications.md at 9440666.

The C preparation, pulse rule and schedule are supplied (destination.md in
reports/automatic-suppression and papers/when-a-lost-change-protects.md).
Use undirected edges in thirtieths. The only field state is the strengths
and preceding group. The examiner counts blocks, singles out j's arrival
and tests replacements against pulses *after* computing them in the field.
An altered ordinary read, unmatched increment, wrong tie or different
first miss would defeat the corresponding prediction. No between-contact
evolution is specified. All-low contacts are actual steps.
"""
import json
from functools import cache
from itertools import combinations, product
from typing import NamedTuple


SITES = "123456789hjlo"
UNIT = 30
EDGE = {(a, b): min(a, b) + max(a, b) for a in SITES for b in SITES if a != b}
ROW = {a: tuple(EDGE[a, b] for b in SITES if b != a) for a in SITES}


@cache
def changes(group):
    if len(group) < 2:
        return ()
    share, remainder = divmod(UNIT, len(group) - 1)
    assert not remainder and len(group) == len(set(group))
    return tuple((a + b, share) for a, b in combinations(group, 2))


class Field:
    def __init__(self):
        self.q = dict.fromkeys(EDGE.values(), 0)
        self.last = ""

    def signed(self, site, previous):
        total = sum(map(self.q.__getitem__, ROW[site]))
        return sum(total - 12 * self.q[EDGE[site, x]] for x in previous if x != site)

    def contact(self, high="", intermediate="", *, visible=None, hold=False):
        inputs = self.last if visible is None else visible
        d = tuple(self.signed(i, inputs) for i in intermediate)
        fired = "".join(i for i, value in zip(intermediate, d) if value > 0)
        self.last = "".join(sorted(high + fired))
        if not hold:
            for pair, amount in changes(self.last):
                self.q[pair] += amount
        return self.last, d


def prepare():
    f = Field()
    columns = [("", a+b, a+c, b+c) for a, b, c in ("147", "258", "369")]
    for group in product(*columns):
        f.contact("".join(group))
    for x, y, _ in product("hjl", "123456789", range(5)):
        f.contact(x+y)
    f.contact("oh")
    f.contact()
    f.contact("13")
    group, _ = f.contact("", SITES)
    assert group == "258o"
    for pair in ("45", "46", "6j"):
        f.contact(pair)
    for x, total in (("l", 45), ("h", 46)):
        assert sum(map(f.q.__getitem__, ROW[x])) == total * UNIT
        assert f.q["6"+x] == 5 * UNIT and f.q[EDGE[x, "j"]] == 0
    return f.q.copy(), f.last


class Receipt(NamedTuple):
    g: int
    seen: int
    d: int
    pulse: int
    change: int
    c: int  # before this contact


def run(word, receiver="", *, replace=(), hide=(), singleton=False,
        hold=(), restore=False, lows=0):
    """Replace W's fourth member, intercept j locally, or withhold the 6l change."""
    f = Field()
    f.q, f.last = INITIAL[0].copy(), INITIAL[1]
    ordinary, receipts = [], []
    c = w = g_count = 0
    for k, picture in enumerate(word, 1):
        if k > 1 and lows:
            before = f.q.copy()
            for _ in range(lows):
                f.contact()
            assert not f.last and f.q == before
        f.contact(picture)
        senders = f.contact("58", "2o")
        old = f.q["4j"]
        first = f.contact("", "4j")
        assert f.q["4j"] - old == UNIT * ("j" in first[0])
        f.contact("134l" if k in replace else "134h")
        w += k not in replace
        old = f.q["6j"]
        second = f.contact("6", "j")
        g = int("j" in second[0])
        g_count += g
        assert f.q["6j"] - old == g * UNIT
        ordinary.append((senders, first, second))

        if k in hide:
            assert g
            if singleton:
                f.contact("6")
        visible = f.last
        if k in hide and not singleton:
            visible = visible.replace("j", "")
            if restore:
                visible = f.last
        seen = int("j" in visible)
        if receiver:
            pair = "6" + receiver
            old = f.q[pair]
            group, (raw,) = f.contact("6", receiver, visible=visible, hold=k in hold)
            if k in hold:
                assert group == "6l" and f.q[pair] == old
                if restore:
                    f.q[pair] += UNIT
            pulse = int(receiver in group)
            delta = f.q[pair] - old
            assert delta == UNIT * pulse * (k not in hold or restore)
            d, rem = divmod(raw, UNIT)
            alone, both = ((-15, 30) if receiver == "l" else (-14+w, 32+2*w))
            assert not rem and d == (both - 10*c if seen else alone - 11*c)
            receipts.append(Receipt(g, seen, d, pulse, delta // UNIT, c))
            c += delta // UNIT
        else:
            f.contact("6")
        if singleton and k not in hide:
            f.contact("6")
        for high in ("456", "235678j", "235678j"):
            f.contact(high)
        assert f.q["6j"] == UNIT * (6 + g_count) + k*(UNIT // 3)
    return ordinary, receipts, f.q


def compare(word):
    """Match all intermediate reads and check the net change of every edge."""
    baseline, _, q = run(word)
    n = word.index("15") if "15" in word else len(word)
    for k, (senders, _, second) in enumerate(baseline, 1):
        assert senders[0] == ("258o" if word[k-1] == "13" else "58")
        assert ("j" in second[0]) == (k > 2*n)

    def trial(receiver, **options):
        reads, receipts, final = run(word, receiver, **options)
        assert reads == baseline
        expected = q.copy()
        for x in "134":
            shift = len(options.get("replace", ())) * (UNIT // 3)
            expected[x+"h"] -= shift
            expected[x+"l"] += shift
        expected["6"+receiver] += UNIT * sum(r.change for r in receipts)
        assert expected == final
        return receipts

    return trial


def source(n, length):
    return ("13",)*n + ("15",) + ("13",)*(length-n-1)


def ell():
    # Every shorter word is a prefix. Both replacements take g only.
    for word in product(("13", "15"), repeat=10):
        trial = compare(word)
        trial("h")
        count, state = 0, "empty"
        for k, r in enumerate(trial("l"), 1):
            assert r.pulse == (r.g and count < 3) == (r.g and state != "full")
            if r.g:
                count = min(count+1, 3)
                if state == "empty":
                    state = "partial"
                elif state == "partial" and k % 2:
                    state = "full"
            assert count == {"empty": 0, "partial": 2-k%2, "full": 3}[state]
    immediate = compare(source(0, 7))("l")
    remaining = [sum(r.pulse for r in immediate[t:]) for t in range(4)]
    assert remaining == [3, 2, 1, 0]
    age4 = []
    for n in (2, 1, 0):
        future = compare(source(n, 8))("l")[4:]
        assert all(r.g for r in future)
        age4.append([future[0].c, sum(r.pulse for r in future)])
    assert age4 == [[0, 3], [2, 1], [3, 0]]
    return {"nonempty_prefixes": 2**11-2, "all_ones_left_at_counts_0_to_3": remaining,
            "age4_c_and_successes_on_1111": age4}


def local_tests(n):
    s = 2*n+1
    trial = compare(source(n, s+5))
    l, h = trial("l"), trial("h")
    without_w = trial("h", replace=range(1, s+6))
    assert [r.change for r in without_w] == [0]*(s-1) + [1]*4 + [0]*2
    for lows in range(1, 5):
        assert trial("l", lows=lows) == l
        assert trial("h", lows=lows) == h
    arrival_drives = []
    for k in (s, s+2):
        masked = trial("l", hide=(k,))
        restored = trial("l", hide=(k,), restore=True)
        assert restored == l
        arrival_drives.append([a[k-1].d for a in (l, masked, restored)])
        assert masked[k-1].pulse == 0 and masked[s+2].pulse == 1
        assert masked[k-1].d == -15-11*(k-s)
    skipped = trial("l", hold=(s+2,))
    assert trial("l", hold=(s+2,), restore=True) == l
    assert skipped[s+1].pulse == 1 and skipped[s+1].change == 0
    assert skipped[s+2:] == masked[s+2:]
    assert [r.d for r in l[s-1:]] == [30, 20, 10, 0, 0, 0]
    assert [r.change for r in h[:s+4]] == [0]*(s-1) + [1]*5
    blocked = trial("h", hide=(s+5,))
    restored = trial("h", hide=(s+5,), restore=True)
    assert restored == h
    assert [h[-1].d, blocked[-1].d] == ([-2, -61] if n == 1 else [2, -59])
    return {"first_g_block": s, "l_changes": [r.change for r in l],
            "h_changes": [r.change for r in h],
            "l_first_and_third_d_received_masked_restored": arrival_drives,
            "l_third_pulse_and_change_then_fourth_d": [
                [a[s+1].pulse, a[s+1].change, a[s+2].d] for a in (l, masked, skipped)],
            "h_sixth_d_received_masked_restored": [a[-1].d for a in (h, blocked, restored)]}


def timing():
    trial = compare(source(2, 10))
    sixth = []
    for size in (1, 2):
        outcomes = set()
        for removed in combinations(range(1, 11), size):
            readings = trial("h", replace=removed)
            assert [r.pulse for r in readings[4:9]] == [1]*5
            outcomes.add(readings[9].d)
        assert outcomes == {2 - 2*size}
        sixth.append(outcomes.pop())
    # k=5 is the first g. Vary participation in W on either side.
    windows = {"always": (), "only_before_g": range(5, 11),
               "only_from_g": range(1, 5), "never": range(1, 11)}
    drives = {label: [x.d for x in trial("h", replace=removed)[4:]]
              for label, removed in windows.items()}
    # At some onsets the pulse at j is dispensable.
    trial = compare(source(7, 15))
    alone = [trial("h")[-1], trial("h", hide=(15,))[-1]]
    assert [r.d for r in alone] == [62, 1] and all(r.change for r in alone)
    trial = compare(source(1, 11))
    orders = []
    for when in ((9, 10), (3, 4)):
        local = trial("h", hide=when)
        assert trial("h", hide=when, singleton=True) == local
        assert sum(r.seen for r in local) == 7
        orders.append([local[-1].c, local[-1].d])
    assert orders == [[5, 4], [6, -6]]
    return {"lows_between_blocks": [0, 1, 2, 3, 4],
            "n2_h_d_from_g_by_W_participation": drives,
            "n2_sixth_d_removing_any_one_or_two_W": sixth,
            "n7_block15_d_with_and_without_j": [r.d for r in alone],
            "block11_c_d_masking_9_10_then_3_4": orders}


def family(r, end):
    s, miss = 5+22*r, 11+25*r
    trial = compare(source(2+11*r, end))
    a = trial("h")
    assert [k for k, x in enumerate(trial("l"), 1) if x.change] == [s, s+1, s+2]
    quiet = [k for k in range(1, s) if a[k-1].pulse]
    assert quiet == list(range(15, s, 11)) and a[s-1].c == 2*r
    assert all(x.g and x.d == 42+24*r-8*i for i, x in enumerate(a[s-1:miss]))
    assert next(k for k, x in enumerate(a, 1) if x.g and not x.pulse) == miss
    assert miss-s+1 == 7+3*r
    for k in range(miss, end+1):
        x = a[k-1]
        assert x.g and x.d == (-6, -4, -2, 0, 2)[(k-miss) % 5]
        assert 10*x.c == 32+2*k-x.d
    for removed, initial, fall in ((range(1, s), 34, 8),
                                   (range(s, end+1), 40+24*r, 10),
                                   (range(1, end+1), 32, 10)):
        b = trial("h", replace=removed)[s-1:]
        stop = next(i for i, x in enumerate(b) if not x.pulse)
        assert all(x.d == initial-fall*i for i, x in enumerate(b[:stop+1]))
        if initial == 32:
            assert stop == 4 and not any(x.pulse for x in b[4:])
    return a


def equal_age(m):
    age = 550*m+5
    last = 11+625*m
    rows, tails = [], set()
    for r in range(22*m, 25*m+1):
        a = family(r, last+10)
        assert a[age-1].g and a[age-1].pulse and all(x.g for x in a[age:])
        miss = next(k for k, x in enumerate(a, 1) if x.g and not x.pulse)
        assert age < miss <= last
        rows.append([a[age].c, miss])
        tails.add(tuple(a[last-1:]))
    assert len({miss for _, miss in rows}) == len({c for c, _ in rows}) == 3*m+1
    assert len(tails) == 1
    return {"age": age, "c_after_age_and_first_miss": rows,
            "shared_c_entering_latest_first_miss": tails.pop()[0].c}


def main():
    samples = []
    for r in (0, 1, 2, 5):
        a = family(r, 21+25*r)
        start = next(k for k, x in enumerate(a, 1) if x.g)
        miss = next(k for k, x in enumerate(a, 1) if x.g and not x.pulse)
        samples.append([r, start, a[start-1].c, miss])
    return {
        "units": "d = 12 times signed drive. Blocks start at 1. c counts prior 6h or 6l increases.",
        "l": ell(),
        "n1": local_tests(1), "n2": local_tests(2),
        "l_third_order": ["ordinary", "hide j", "withhold 6l increase"],
        "time_controls": timing(),
        "h_r_onset_prior_c_first_miss": samples,
        "h_cycle_d_from_first_miss": [x.d for x in a[miss-1:miss+4]],
        "h_equal_age": [equal_age(m) for m in (1, 2)]}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    INITIAL = prepare()
    print(json.dumps(main(), indent=2))

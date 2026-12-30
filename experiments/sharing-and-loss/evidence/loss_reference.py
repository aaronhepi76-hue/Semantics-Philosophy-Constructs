"""Direct replay of the five-site proposals in loss.md and repairs.md.

The field has only the directed row entries and the previous pulse set.
All parameters referring to a history or a fork belong to the examiner.
"""

import json
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import permutations, product


SITES = range(1, 6)
STARTS = tuple(product((0, 1), (4, 5)))
REPETITIONS = (0, 1, 2, 3, 10)


@dataclass(frozen=True)
class Field:
    q: dict
    pulses: frozenset

    def drive(self, i, intercept=()):
        cue = self.pulses.difference((i,), intercept)
        mean = sum(self.q[i, j] for j in SITES if i != j) / 4
        return len(cue) * mean - sum(self.q[i, j] for j in cue)

    def frame(self, high=(), mid=(), *, intercept=(), omit=()):
        assert set(high).isdisjoint(mid)
        active = frozenset(high).union(i for i in mid if self.drive(i, intercept) > 0)
        q = self.q.copy()
        for i, j in permutations(active, 2):
            if (min(i, j), max(i, j)) not in omit:
                q[i, j] += F(1, len(active) - 1)
        return Field(q, active)

    def edit(self, i, j, value, *, one_way=False):
        q = self.q.copy()
        q[i, j] = F(value)
        if not one_way:
            q[j, i] = F(value)
        return Field(q, self.pulses)


def prepare(p, s, copy=False):
    x = Field({ij: F(0) for ij in permutations(SITES, 2)}, frozenset())
    for pair, n in [((2, 3), 2), ((2, 4), 2), ((3, 4), 2), ((3, 5), 1),
                    ((1, 4), s), ((1, 2), 1 + p), ((1, 3), 2 - p), ((), 5 - s)]:
        for _ in range(n):
            x = x.frame(pair)
    if copy:
        x = x.frame((2, 5) if p else ())
    return x.frame()


def relay(x, sender, cue=2):
    ready = x.frame((cue,))
    d = ready.drive(sender)
    sent = ready.frame(mid=(sender,))
    cut = sent.frame(mid=(5,), intercept=(sender,))
    assert not cut.pulses and cut.q == x.q
    received = sent.frame(mid=(5,))
    assert received.q == x.q and bool(received.pulses) == bool(sent.pulses)
    assert (sent.drive(5) > 0) == bool(sent.pulses)
    assert sent.drive(5) >= 0
    return received, d


def separate(x):
    first, d1 = relay(x, 1)
    last, d4 = relay(first, 4)
    bits = (int(5 in first.pulses), int(5 in last.pulses))
    return last, bits, (d1, d4)


def test_shared(x, s):
    original = separate(x)
    _, bits, _ = original
    for i, j, expected in [(1, 4, (0, bits[1])), (4, 1, (bits[0], 0))]:
        cut = x.edit(i, j, 0, one_way=True)
        assert separate(cut)[1] == expected
        assert separate(cut.edit(i, j, s, one_way=True)) == original
    assert separate(x.edit(1, 4, 0))[1] == (0, 0)
    return original


def test_early(x, p, s):
    used, bits, drives = test_shared(x, s)
    assert bits == (1 - p, s - 4) and drives == (F(s + 3, 4) - 1 - p, F(s - 4, 4))
    return used, bits


def joint_receiver(x, old):
    ready = x.frame((2,))
    both = ready.frame(mid=(1, 4))
    four = ready.frame(mid=(4,))
    assert both.pulses == {i for i, bit in zip((1, 4), old) if bit}
    assert four.q == x.q and both.q == x.edit(1, 4, x.q[1, 4] + all(old)).q
    ordinary = both.frame(mid=(5,))
    cut_one = both.frame(mid=(5,), intercept=(1,))
    assert both.frame(mid=(5,)) == ordinary
    cut_four = both.frame(mid=(5,), intercept=(4,))
    low_one = four.frame(mid=(5,))
    assert ordinary.q == cut_one.q == cut_four.q == both.q
    assert low_one.q == x.q
    forks = (ordinary, cut_one, cut_four, low_one)
    bits = tuple(int(5 in y.pulses) for y in forks)
    assert bits == (max(old), old[1], old[0], old[1])
    assert all(separate(y)[1] == old for y in forks)
    return bits


def trigger(x, p, copy=False):
    ready = x.frame((1,))
    assert ready.drive(2) == F(1 - (2 if copy else 3) * p, 4)
    assert ready.drive(3) == F(-1 + 3 * p, 4)
    changed = ready.frame((1,), (2, 3))
    assert changed.pulses == {1, 2 + p}
    assert changed.q == ready.edit(1, 2 + p, 2).q
    assert changed.q[1, 2] == changed.q[1, 3] == 2
    return changed


def test_change(x, p, s):
    y = trigger(x, p)
    old, new = (1 - p, s - 4), (s - 4, s - 4)
    after, bits, drives = test_shared(y, s)
    assert bits == new and drives == (F(s - 4, 4),) * 2
    assert separate(after) == (after, bits, drives)
    ready = x.frame((1,))
    unwritten = ready.frame((1,), (2, 3), omit=((1, 2 + p),))
    assert unwritten.pulses == y.pulses and unwritten.q == ready.q
    restored = unwritten.edit(1, 2 + p, unwritten.q[1, 2 + p] + 1)
    assert restored == y and separate(restored)[1] == new
    contrast = y.edit(1, 2, F(3, 2) + p).edit(1, 3, F(5, 2) - p)
    equal_old_total = y.edit(1, 2, F(3, 2)).edit(1, 3, F(3, 2))
    triple = ready.frame((1, 2, 3))
    no23 = ready.frame((1, 2, 3), omit=((2, 3),))
    assert triple.q[2, 3] == no23.q[2, 3] + F(1, 2)
    assert no23.q == contrast.q and no23.pulses == triple.pulses
    redirected = no23.edit(1, 2, 2).edit(1, 3, 2)
    assert redirected.pulses == {1, 2, 3} and redirected.q == y.q
    controls = (unwritten, contrast, equal_old_total, triple, no23, redirected)
    results = tuple(separate(z)[1] for z in controls)
    assert results == (old, old, (1, s - 4), old, old, new)
    for z in (y, *controls):
        a, b = z.q[1, 2], z.q[1, 3]
        assert 4 * z.frame((2,)).drive(1) == s - (a + b) - 2 * (a - b)
    return y, bits, tuple(r[0] for r in results)


def read_two(x):
    return int(5 in x.frame((2,)).frame(mid=(5,)).pulses)


def rescues(y, p, s):
    new = (s - 4,) * 2
    overwritten = y.frame((2,))
    early = y.frame((2,), (5,)).frame((2,))
    late = overwritten.frame((2,), (5,)).frame((2,))
    assert early.q == y.edit(2, 5, 1 - p).q and late.q == y.edit(2, 5, 1).q
    after, bits, _ = separate(early)
    assert bits == new and separate(late)[1] == new
    answer25 = read_two(after)
    assert answer25 == p and read_two(separate(late)[0]) == 0

    first = y.frame((1, 3), (5,))
    assert first.pulses == ({1, 3, 5} if p == 0 else {1, 3})
    mixed = first.frame((1, 2, 3)).frame((3, 5))
    assert tuple(mixed.q[1, j] for j in (2, 3, 5)) == (
        F(5, 2), 3 + F(p, 2), F(1 - p, 2))
    after, bits, _ = separate(mixed)
    assert bits == new
    for _ in range(3):
        after = after.frame((1, 2))
    end, d = relay(after, 1, cue=3)
    assert d == F(s + 9, 4) - mixed.q[1, 3]
    answer13 = int(5 in end.pulses)
    assert answer13 == 1 - p
    return late, (answer25, answer13)


def history(x, p, s, a, mode):
    # Both schedules use four frames, two forced 2s and one opportunity per sender.
    start = x
    for r in range(a):
        ready = x.frame((2,))
        assert 4 * ready.drive(1) == x.q[1, 4] - 1 - 4 * p
        assert 4 * ready.drive(4) == x.q[1, 4] - 4
        if mode == "separate":
            x = ready.frame(mid=(1,)).frame((2,)).frame(mid=(4,))
        else:
            joint = ready.frame(mid=(1, 4))
            assert joint.pulses == {i for i, b in ((1, 1 - p), (4, s - 4)) if b}
            if mode == "omit":
                omitted = ready.frame(mid=(1, 4), omit=((1, 4),))
                assert omitted.pulses == joint.pulses
                joint = omitted
            x = joint.frame((2,)).frame()
        gain = (r + 1) * (1 - p) * (s - 4) if mode == "joint" else 0
        assert x.q == start.edit(1, 4, s + gain).q

    changed = trigger(x, p)
    at_two = changed.frame((2,))
    after, bits, _ = separate(changed)
    assert bits == (s - 4,) * 2
    later = after.frame((1, 2)).frame((1, 3)).frame((1, 3))
    _, recovered, drives = separate(later)
    assert 4 * drives[0] == changed.q[1, 4] - 5
    assert recovered == (int(mode == "joint" and a > 0 and not p and s == 5), s - 4)
    return at_two, recovered[0]


def main():
    rows, at_trigger, at_two, delayed = [], {}, {}, {}
    for p, s in STARTS:
        used, old = test_early(prepare(p, s), p, s)
        joint5 = joint_receiver(used, old)
        changed, new, controls = test_change(used, p, s)
        at_trigger[p, s] = changed
        positive = [i for i in SITES if changed.drive(i) > 0]
        assert changed.drive(5) == F(1 - 2 * p, 2)
        assert positive == ([1] if s == 5 else []) + ([5] if p == 0 else [])
        delayed[p, s], rescued = rescues(changed, p, s)
        copied, _ = test_early(prepare(p, s, copy=True), p, s)
        after, bits, _ = separate(trigger(copied, p, copy=True))
        copy_bit = read_two(after)
        assert bits == new and copy_bit == 1 - p
        recovered = []
        for a in REPETITIONS:
            ordinary = history(used, p, s, a, "joint")
            separate_run = history(used, p, s, a, "separate")
            assert history(used, p, s, a, "omit") == separate_run
            assert separate_run[0] == changed.frame((2,))
            at_two[p, s, a] = ordinary[0]
            recovered.append(ordinary[1])
        rows.append([old, joint5, new, controls, positive, copy_bit, rescued, recovered])
    for s in (4, 5):
        left, right = at_trigger[0, s], at_trigger[1, s]
        assert left.q == right.q and left.pulses != right.pulses
        assert left.frame((2,)) == right.frame((2,))
        assert delayed[0, s] == delayed[1, s]
        for a in REPETITIONS:
            assert (at_two[0, s, a] == at_two[1, s, a]) == (s == 4 or a == 0)
    print(json.dumps({
        "starts_p_s": STARTS,
        "columns": ["before_1_4", "joint5_full_cut1_cut4_low1", "after_1_4",
                    "route1_skip_contrast_equal_triple_no23_redirect", "positive_sites",
                    "copy25", "rescue25_13", "recovered_by_a"],
        "a": REPETITIONS,
        "rows": rows,
    }, separators=(",", ":")))


if __name__ == "__main__":
    main()

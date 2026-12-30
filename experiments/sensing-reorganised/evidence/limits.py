"""Follow-up boundary comparisons, e4dbb18 with decisions at 303e25f."""
import json
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import State, blank, scale
from world import D, common, experience, exposure, full, give, mask, name, partitions, sites


def altered():
    base = Counter(experience(8, (15, 240), 1))
    change = Counter()
    for core, sign in [('347', 1), ('3478', -1)]:
        for pair in ('12', '56'):
            change[mask(core + pair)] += sign
        for pair in ('15', '26'):
            change[mask(core + pair)] -= sign
    results = []
    for t in range(9):
        counts = Counter({x: v+t*change[x] for x, v in base.items()})
        assert min(counts.values()) > 0 and counts.keys() == base.keys()
        assert sum((base-counts).values()) == sum((counts-base).values()) == 4*t
        frames = list(counts.elements())
        assert len(frames) == 840 and set(counts) == set(frames)
        for i in range(8):
            assert Counter(x.bit_count() for x in frames if x >> i & 1) == {5: 350, 6: 210}
        for i, j in combinations(range(8), 2):
            assert Counter((x >> i & 1, x >> j & 1) for x in frames) == {
                (0, 0): 70, (1, 0): 210, (0, 1): 210, (1, 1): 350}
        base_state = exposure(8, frames)
        relation = {}
        for i in range(8):
            onset = give(base_state, 1 << i)
            seen = common(onset).pulses
            wanted = (15 if i < 4 else 240) ^ (1 << i)
            for minimum, pairs in ((7, ('15', '26')), (8, ('12', '56'))):
                for pair in pairs:
                    if t >= minimum and mask(pair) >> i & 1:
                        wanted ^= mask(pair) ^ (1 << i)
            assert seen == wanted
            relation[str(i+1)] = name(seen)
        one = give(base_state, 1)
        double = give(base_state, mask('27'))
        assert D(one, 1) == F(8-t, 20) and D(one, 4) == F(t-6, 20)
        assert D(double, 0) == F(2-t, 20)
        assert bool(common(double).pulses & 1) == (t < 2)
        results.append(dict(replacements=4*t, responses=relation,
                            from_1_to_2=str(D(one, 1)), from_1_to_5=str(D(one, 4)),
                            from_27_to_1=str(D(double, 0))))
    return results


def removal(before, within, first, special=None):
    n = len(before.loads)
    first_step = give(before, first)
    auto = common(first_step)
    second = within ^ first
    assert auto.pulses == second
    without = State(auto.pulses, first_step.loads)
    restored = State(without.pulses, auto.loads)
    assert restored == auto and auto != without
    off = [give(s) for s in (auto, without, restored)]
    assert off[1] == give(give(first_step))  # prevent second response, clear as usual
    assert off[0] == off[2] != off[1]
    row_sums = [sum(r)//scale(n) for r in off[0].loads]
    assert all(sum(row) % scale(n) == 0 for row in off[0].loads)
    if n == 4:
        assert row_sums == [1 if 1 << i == special else 2 for i in range(4)]
    examples = {}
    altered_cues = 0
    for k in sites(within):
        cue = 1 << k
        ready = [give(s, cue) for s in off]
        found = [common(s).pulses for s in ready]
        if cue & first:
            want = second
            less = 0 if n == 4 and cue != special else second
        else:
            # In the four-site case the initial triple had already loaded
            # the other member's edge above its mean. See the recorded miss.
            want, less = first, (first if n == 4 else within ^ cue)
        assert found == [want, less, want]
        altered_cues += found[0] != found[1]
        examples[name(cue)] = dict(outputs=list(map(name, found)),
                                   D=[[str(D(s, j)) for j in sites(within)] for s in ready[:2]])
    return dict(first=name(first), auto=name(second), row_sums=row_sums, later=examples), altered_cues


def omissions():
    four, eight = {}, {}
    counts = Counter()
    for x in range(16):
        assert common(give(blank(4), x)).pulses == 0
    for c in range(4):
        special = 1 << c
        before = give(blank(4), full(4) ^ special)
        for i in range(4):
            if i == c:
                continue
            pair = (1 << i) | special
            example, changed = removal(before, 15, pair, special)
            counts['four_cases'] += 4
            counts['four_changed'] += changed
            if c == 3 and i in (0, 1):
                four[name(pair)] = example
    for groups in partitions(8):
        before = exposure(8, experience(8, groups, 1))
        for g in groups:
            for i, j in combinations(sites(g), 2):
                pair = (1 << i) | (1 << j)
                example, changed = removal(before, g, pair)
                counts['eight_cases'] += 4
                counts['eight_changed'] += changed
                if g == 15 and name(pair) in ('12', '13'):
                    eight[name(pair)] = example
    return dict(counts=dict(counts), four=four, eight=eight)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable checks')
    print(json.dumps(dict(altered=altered(), omissions=omissions()), indent=2))

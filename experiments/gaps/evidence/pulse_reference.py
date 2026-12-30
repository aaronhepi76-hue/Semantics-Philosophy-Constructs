"""Compare the three-site prediction with bounded trees of actual labelled pulses.

The investigator supplies equal-length preparations, all common choices of L/M/H
and the ordered gap lists in agenda/gaps/intervals.md. Only incoming pulses and
the table affect an intermediate decision. Neither the prediction nor the search
for a separator is part of the field. A split inside a predicted class refutes
it. A missing split at this radius alone would leave the longer futures open.
"""

from fractions import Fraction as F
from functools import cache
from itertools import product
import json
from math import ceil, comb, lcm, prod


DEPTH = 5
HALF, TWO, THREE = F(1, 2), F(2, 3), F(3, 4)
SCHEDULES = ((), (HALF,), (TWO,), (THREE,), (THREE, TWO), (TWO, THREE),
             (HALF, HALF), (TWO, TWO), (THREE, THREE))
PREP = {F(1, 8): 2, F(1, 5): 4, F(1, 4): 4, F(1, 3): 2, HALF: 2, THREE: 2}
PAIRS = ("HHL", "HLH", "LHH")  # 12, 13, 23

# Q12, Q13, Q23 are integer numerators over one common denominator. Even a
# half-unit triple followed by every division in a history fits exactly.
UNIT = 2 * lcm(*(c.denominator for c in PREP)) * lcm(*(
    prod(c.denominator for c in gaps) for gaps in SCHEDULES))
BLANK = ((0, 0, 0), 0)
CONTACTS = tuple(map("".join, product("LMH", repeat=3)))
MASKS = range(8)
PULSES = tuple(tuple(
    sum(1 << i for i, level in enumerate(frame)
        if level == "H" or (level == "M" and ready & (1 << i)))
    for frame in CONTACTS) for ready in MASKS)
WRITES = tuple(tuple(
    UNIT // (g.bit_count() - 1) if g & edge == edge else 0
    for edge in (3, 5, 6)) for g in MASKS)


def responses(q):
    """Return the 27 pulse outputs for each of the eight previous sets."""
    a, b, c = q
    ready = [0] * 8
    for i, row in enumerate(((0, a, b), (a, 0, c), (b, c, 0))):
        # Empty and full neighbour sets tie. With just neighbour j, twice
        # the drive is sum(row) - 2*Qij even if i itself was active.
        for j, weight in enumerate(row):
            if i != j and sum(row) - 2 * weight > 0:
                ready[1 << j] |= 1 << i
                ready[(1 << j) | (1 << i)] |= 1 << i
    return tuple(PULSES[r] for r in ready)


def write(q, g):
    a, b, c = WRITES[g]
    return q[0] + a, q[1] + b, q[2] + c


def scale(q, factor):
    assert all(x % factor.denominator == 0 for x in q)
    return tuple(x // factor.denominator * factor.numerator for x in q)


def play(state, word):
    q, p = state
    pulses = []
    for op in word:
        if isinstance(op, F):
            q = scale(q, op)
        else:
            p = responses(q)[p][CONTACTS.index(op)]
            pulses.append(p)
            q = write(q, p)
    return (q, p), pulses


def preparations():
    # Five ordinary frames, including the final clear, then one preparatory gap.
    states = {}
    for edge, (c, count) in product(PAIRS, PREP.items()):
        for k in range(1, count + 1):
            word = ["LLL"] * (4 - k) + [edge] * k + ["LLL", c]
            state, _ = play(BLANK, word)
            assert state == (tuple(k * c * UNIT if e == edge else 0 for e in PAIRS), 0)
            states[edge, c, k] = state
    # Equal, uniform-shifted, mixed-edge and incoming-set controls. The last
    # two singleton endings deliberately depart from the common clear.
    for name, tail in (("blank", ["LLL"]), ("uniform", ["HHH", "LLL"]),
                       ("mixed", ["HHL", "HLH", "LLL"]),
                       ("inactive", ["HHL", "HLL"]), ("active", ["HHL", "LLH"])):
        states[name] = play(BLANK, ["LLL"] * (5 - len(tail)) + tail + [F(1, 4)])[0]
    return states


def grid(gaps):
    weight, h = F(1), 1
    for c in gaps:
        weight *= c
        h = lcm(h, weight.numerator)
    return h


def predict(state, h):
    # Both orientations matter at grid endpoints. Calculate present positivity
    # separately from the full previous set by the unabridged drive formula.
    (a, b, c), p = state
    cells = tuple(ceil(F(h * x, UNIT)) for d in (a - b, a - c, b - c) for x in (d, -d))
    present = []
    for i, row in enumerate(((0, a, b), (a, 0, c), (b, c, 0))):
        cue = [j for j in range(3) if i != j and p & (1 << j)]
        present.append(len(cue) * sum(row) > 2 * sum(row[j] for j in cue))
    return cells, tuple(present)


def partition(labels):
    """Canonical labels allow comparing the entire partition across methods."""
    ids = {}
    return {key: ids.setdefault(value, len(ids)) for key, value in labels.items()}


def measure(states, schedule, predicted, pairs):
    ids = {}

    @cache
    def tree(q, gaps, depth):
        # One id per previous mask. An equal pulse on a contact writes the
        # same group in both copies. Every group is attainable by a forced
        # contact, so all eight successors are necessary and sufficient once
        # the 27 labelled outputs agree. No predicted equivalence prunes Q.
        if depth == 0:
            return (0,) * 8
        children = (0,) * 8 if depth == 1 else tuple(
            tree(write(q, g), gaps, depth - 1)[g] for g in MASKS)
        later = tree(scale(q, gaps[0]), gaps[1:], depth) if gaps else (None,) * 8
        return tuple(ids.setdefault((row, children, after), len(ids) + 1)
                     for row, after in zip(responses(q), later))

    def different(u, v, gaps, depth):
        return tree(u[0], gaps, depth)[u[1]] != tree(v[0], gaps, depth)[v[1]]

    def witness(u, v, gaps, depth):
        # Choose the earliest available gap on a shortest separating path.
        for op in gaps[:1] + CONTACTS:
            x, a = play(u, [op])
            y, b = play(v, [op])
            if a != b:
                return (op,) + gaps  # finish the mandatory list with no contacts
            rest = gaps[1:] if not a else gaps
            left = depth - len(a)
            if different(x, y, rest, left):
                return (op,) + witness(x, y, rest, left)
        raise AssertionError("different pulse trees without a differing continuation")

    levels = [partition({key: tree(q, schedule, t)[p] for key, (q, p) in states.items()})
              for t in range(1, DEPTH + 1)]
    assert levels[-1] == predicted, (schedule, levels[-1], predicted)
    words = {}
    for label, (i, j) in pairs.items():
        depth = next((t for t, part in enumerate(levels, 1) if part[i] != part[j]), None)
        if depth is None:
            continue
        word = witness(states[i], states[j], schedule, depth)
        assert tuple(op for op in word if isinstance(op, F)) == schedule
        a, b = (play(states[k], word)[1] for k in (i, j))
        assert len(a) == len(b) == depth and a[:-1] == b[:-1] and a[-1] != b[-1]
        words[label] = " ".join(map(str, word))
    tree.cache_clear()
    return levels[-1], dict(classes=[len(set(part.values())) for part in levels],
                            shortest=words)


def hand_checks(states, pairs):
    assert states["blank"] == BLANK and states["uniform"] == ((UNIT // 8,) * 3, 0)
    assert play(states["active"], (TWO, THREE, "MMM"))[1] == [3]
    assert play(states["inactive"], (TWO, THREE, "MMM"))[1] == [0]
    # Negative, tied and positive endings. Both cues are given on fresh copies
    # of the same ending. At one endpoint only the complementary cue separates.
    for pair, gap, expected in (
            ("1/4 vs 1/2", THREE, [(F(-1, 16), 1, 0), (F(1, 8), 0, 1)]),
            ("1/4 vs 1/2", TWO, [(F(-1, 6), 1, 0), (0, 0, 0)]),
            ("1/2 vs 3/4", TWO, [(0, 0, 0), (F(1, 6), 0, 1)])):
        readings = []
        for key in pairs[pair]:
            s, _ = play(states[key], ("HHL", gap, "HLH"))
            (a, b, _), _ = s
            readings.append((F(a - b, UNIT), play(s, ("LHL", "MLL"))[1][-1],
                             play(s, ("LLH", "MLL"))[1][-1]))
        assert readings == expected
    # Identical contacts in all three segments. Read the actual ending Q and
    # the pulse of site 1, including the reversed-order negative control.
    for first, second, expected in ((THREE, TWO, [(F(-1, 15), 0), (F(1, 30), 1)]),
                                     (TWO, THREE, [(F(1, 10), 1), (F(1, 5), 1)])):
        word = ("HLH", "LLL", first, "HHL", "HHL", "LLL", second, "HLH", "MLL")
        endings = [play(states[k], word)[0] for k in pairs["1/5 vs 2/5"]]
        assert [(F(a - b, UNIT), p) for (a, b, _), p in endings] == expected


def main():
    states = preparations()
    pairs = {f"{c} vs {2*c}": (("HHL", c, 1), ("HHL", c, 2))
             for c in (F(1, 8), F(1, 5), F(1, 4))}
    pairs["1/2 vs 3/4"] = (("HHL", F(1, 4), 2), ("HHL", F(1, 4), 3))
    predictions = {gaps: partition({k: predict(s, grid(gaps)) for k, s in states.items()})
                   for gaps in SCHEDULES}
    alternatives = ((TWO,), (THREE,))

    def either(parts):
        return partition({k: tuple(parts[gaps][k] for gaps in alternatives) for k in states})

    exclusive = either(predictions)
    i, j = pairs["1/8 vs 1/4"]
    assert exclusive[i] == exclusive[j] and predict(states[i], 6) != predict(states[j], 6)
    assert predictions[THREE, TWO] != predictions[TWO, THREE]
    assert predictions[()] == predictions[(HALF,)] == predictions[HALF, HALF]
    hand_checks(states, pairs)
    observed, results = {}, {}
    for gaps in SCHEDULES:
        observed[gaps], data = measure(states, gaps, predictions[gaps], pairs)
        results[" ".join(map(str, gaps)) or "ordinary"] = dict(h=grid(gaps), **data)
    assert either(observed) == exclusive
    print(json.dumps(dict(histories=len(states), distinct_states=len(set(states.values())),
                          ordinary_depth=DEPTH,
                          words_by_gap_count=[
                              sum(comb(t + k, k) * 27**t for t in range(DEPTH + 1))
                              for k in range(3)],
                          either_single_classes=len(set(exclusive.values())),
                          schedules=results), sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()

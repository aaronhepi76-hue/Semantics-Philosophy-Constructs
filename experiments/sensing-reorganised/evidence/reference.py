"""Exact checks on canonical contiguous groups. Run with python3 -ISB reference.py."""

from fractions import Fraction as F
from itertools import product
import json
from math import prod


def require(condition, *details):
    if not condition:
        raise AssertionError(details)


def sharing(k):
    return F(1, k - 1)


def rival(k):
    return {5: F(1, 20), 6: F(0)}.get(k, sharing(k))


def step(state, x, rule=sharing):
    """Compute every response from the old field, then share the new load."""
    p, q = state
    sites = range(len(p))
    d, y = [], []
    for i in sites:
        total = sum(q[i][j] for j in sites if j != i)
        mean = total / (len(p) - 1)
        d.append(sum(p[j] * (mean - q[i][j]) for j in sites if j != i))
        y.append(int(x[i] + d[i] / (1 + total) > 0))
    k = sum(y)
    if k >= 2:
        w = rule(k)
        q = tuple(tuple(q[i][j] + w if i != j and y[i] and y[j] else q[i][j]
                        for j in sites) for i in sites)
    return (tuple(y), q), tuple(d)


def repetitions(x, bias):
    if len(x) == 8:
        mixed = -1 in x[:4] and -1 in x[4:]
        if x.count(1) == 5:
            return 10 + bias * (1 if mixed else -6)
        if x.count(1) == 6:
            return 10 + bias * (-6 if mixed else 8)
        return 0
    return prod(2 - bias * (-1) ** x[i:i + 3].count(1)
                for i in range(0, len(x), 3))


def expose(n, bias, rule=sharing, reverse=False):
    state = (0,) * n, ((F(0),) * n,) * n
    count = [0] * (n + 1)
    patterns = 0
    for x in product((1, -1) if reverse else (-1, 1), repeat=n):
        copies = repetitions(x, bias)
        count[x.count(1)] += copies
        patterns += int(copies > 0)
        for _ in range(copies):
            state, _ = step(state, x, rule)
            require(state[0] == tuple(int(a > 0) for a in x), "exposure", n, bias, x)
    if n == 8:
        require(patterns == 84 and count[5:7] == [560, 280], "joint law", count)
    else:
        require(patterns == 2**n and sum(count) == 16**(n // 3), "triples", count)
    return state


def formation(n, bias):
    state = expose(n, bias)
    if n != 9:
        require(expose(n, bias, reverse=True)[1] == state[1], "order", n, bias)
    m = 4 if n == 8 else 3
    # At nine sites the integral gives 16d (19/10 - 7d/60), d = 2 lambda.
    gap = {6: F(16, 3), 8: F(7, 10), 9: 16 * (F(19, 10) - F(7 * bias, 60))}[n] * bias
    # Each active site gains a unit except when it fires alone.
    g = n // m
    total = 560 if n == 8 else 16**g // 2 - (2 + bias) * (2 - bias)**(g - 1)
    within = (total - (n - m) * gap) / (n - 1)
    for i, row in enumerate(state[1]):
        for j, q in enumerate(row):
            target = 0 if i == j else within + gap * (i // m != j // m)
            require(q == target, "load", n, bias, i, j, q, target)
    return state, str(gap)


# The examiner uses one-based site numbers.
def strong(n, sites):
    return tuple(1 if i in sites else -1 for i in range(1, n + 1))


def lit(state):
    return tuple(i for i, y in enumerate(state[0], 1) if y)


def interrupts(n, paths, agreement):
    separated = []
    for t in agreement:
        answers = []
        for peer, path in zip((2, 1), paths):
            state = path[t]
            for level in (-1, 0):
                state, _ = step(state, (level,) * n)
                require(not lit(state) and state[1] == path[t][1], "pause", n, t)
            state, _ = step(state, strong(n, (3,)))
            state, d = step(state, (0,) * n)
            if n == 6 and t - 1 == 8:
                require(d[peer - 1] == 0 and peer not in lit(state), "threshold tie", t, d)
            answers.append(lit(state))
        if answers[0] != answers[1]:
            separated.append(t - 1)
    require(separated == {6: [8, 9, 10], 8: [1, 2]}[n], "probe", n, separated)
    return separated


def continuation(n, bias, formed):
    group = tuple(range(1, n // 2 + 1))
    other = tuple(range(n // 2 + 1, n + 1))
    duration = {6: 10, 8: 2}[n]
    paths = []
    for cue in (1, 2):
        peers = tuple(i for i in group if i != cue)
        state, _ = step(formed, strong(n, (cue,)))
        require(lit(state) == (cue,) and state[1] == formed[1], "cue", n, bias, cue)
        path = [state]
        for t in range(1, 33):
            state, _ = step(state, (0,) * n)
            path.append(state)
            if bias == 0:
                expected = ()
            elif bias < 0:
                expected = other if t % 2 else group
            elif 2 <= t <= duration + 1:
                expected = group
            else:
                expected = peers if t % 2 else (cue,)
            require(lit(state) == expected, "response", n, bias, cue, t, lit(state))
        paths.append(path)
    same_p = [t for t, (a, b) in enumerate(zip(*paths)) if a[0] == b[0]]
    same_state = [t for t, (a, b) in enumerate(zip(*paths)) if a == b]
    coalesced = list(range(1, 33))
    require(same_state == ([] if bias > 0 else coalesced), "states", n, bias, same_state)
    if bias > 0:
        require(same_p == list(range(2, duration + 2)), "pulses", n, bias, same_p)
        return {"equal_pulses_steps": [same_p[0], same_p[-1]], "equal_states": False,
                "probe_separates_after_full_responses": interrupts(n, paths, same_p)}
    require(same_p == coalesced, "pulses", n, bias, same_p)
    return {"equal_states_from_step": 1}


def pairing(formed):
    cleared = []
    responses = []
    for first, second in (((1, 2), (3, 4)), ((1, 3), (2, 4))):
        state, _ = step(formed, strong(8, first))
        spontaneous, _ = step(state, (0,) * 8)
        forced, _ = step(state, strong(8, second))
        require(lit(spontaneous) == second and forced == spontaneous, "second", first)
        state, _ = step(spontaneous, (-1,) * 8)
        cleared.append(state)
        state, _ = step(state, strong(8, (1,)))
        require(lit(state) == (1,), "read pulse", first)
        totals = tuple(map(sum, state[1]))
        require(totals == (561,) * 4 + (560,) * 4, "row sums", first, totals)
        state, _ = step(state, (0,) * 8)
        require(lit(state) == second, "read response", first, lit(state))
        responses.append(lit(state))
    a, b = cleared
    require(not lit(a) and not lit(b), "clearing")
    changed = [(i + 1, j + 1) for i in range(8) for j in range(i + 1, 8)
               if a[1][i][j] != b[1][i][j]]
    require(changed == [(1, 2), (1, 3), (2, 4), (3, 4)], "pair edges", changed)
    return {"row_sums_before_response": list(map(int, totals)), "responses": responses}


def active_rows(formed):
    alternative = expose(8, 1, rival)
    for i, row in enumerate(formed[1]):
        for j, q in enumerate(row):
            require(q - alternative[1][i][j] == 70 * (i != j), "rival load", i, j)
    numerators = []
    for start, rule, target, expected in (
        (formed, sharing, F(-8, 35), (4,)),
        (alternative, rival, F(4, 35), (1, 2, 3, 4)),
    ):
        state, _ = step(start, strong(8, (1, 2, 3, 5, 6)), rule)
        state, d = step(state, (0,) * 8, rule)
        require(d[:3] == (target,) * 3 and lit(state) == expected, "active", d, lit(state))
        numerators.append(str(d[0]))
    return numerators


def main():
    result = {"uniform_steps": 32, "cue_sites": [1, 2]}
    for n in (6, 8, 9):
        cases = {}
        for bias, label in ((1, "positive"), (0, "zero"), (-1, "reversed")):
            state, gap = formation(n, bias)
            case = {"cross_minus_within": gap}
            if n == 9:
                state, _ = step(state, strong(n, (1,)))
                state, _ = step(state, (0,) * n)
                require(lit(state) == {1: (2, 3), 0: (), -1: tuple(range(4, 10))}[bias],
                        "three groups", bias, lit(state))
                case["after_cue_1"] = lit(state)
            else:
                case.update(continuation(n, bias, state))
            if n == 8 and bias == 1:
                case["pairing"] = pairing(state)
                case["active_D_sharing_rival"] = active_rows(state)
            cases[label] = case
        result[str(n) if n != 9 else "implementation_check_3x3"] = cases
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()

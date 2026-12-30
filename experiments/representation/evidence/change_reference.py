"""Independent reconstruction from the event lists in growth.md and repairs.md.

Run with python3 -ISB. A table here is a sum of population-conditioned pair
counts. Only frames of size at least two contribute. Probe writes are local
to the probe. Strings list the six sites in g,x,a,b,c,d order on readout.
"""
import json
from collections import Counter, namedtuple
from fractions import Fraction as F
from itertools import combinations, permutations


def loads(events):
    counts = Counter((i, j, len(e)) for e in events for i, j in combinations(sorted(e), 2))
    q = Counter()
    for (i, j, k), n in counts.items():
        q[i, j] += F(n, k - 1)
    return q


def contrasts(sites, q, i):
    row = {j: q[min(i, j), max(i, j)] for j in sites if j != i}
    mean = sum(row.values(), F()) / len(row)
    return {j: mean - w for j, w in row.items()}


def drive(sites, q, i, cue):
    row = contrasts(sites, q, i)
    return sum(row[j] for j in cue if j != i)


def probe(sites, q, cue):
    after = q + loads([cue])
    return tuple(i for i in sites if drive(sites, after, i, cue) > 0)


SIX = "gxabcd"
H, K, DOUBLE = ("bc", "a", "b", "ac"), ("ac", "b", "a", "bc"), ("bc", "ac", "b", "a")
Run = namedtuple("Run", "blocks gates drives probes q")


def blocks(order, rule="field", repeat=2, omit=0):
    written = ["xc"] * repeat
    pulses, decisions, probes = [], [], ["".join(probe(SIX, loads(written), "x"))]
    doubles = len(order[0]) == len(order[1]) == 2
    for k, names in enumerate(order, 1):
        # Preceding g alone. Every earlier joint event contributes its own contrast.
        d = sum(F(1, 5) - F("g" in e, len(e) - 1) for e in written if "x" in e)
        decisions.append(d)
        admit = {"field": d > 0, "borrow": (decisions[1] if k == 3 else d) > 0,
                 "open": True, "first": k <= 2, "sizes": k <= 2 or k == 3 and doubles,
                 "twice": k in (1, 3 if doubles else 2)}[rule]
        pulses.append("g" + names + "x" * admit)
        if k != omit:
            written.append(pulses[-1])
        q = loads(written)
        probes.append("".join(probe(SIX, q, "x")))
    return Run(pulses, "".join(str(int("x" in p)) for p in pulses), decisions, probes, q)


def windows(events, pad, sites=None):
    # Each variable frame follows g. The '?' marker denotes external x intermediate.
    gap = [""] * pad
    stream = gap + ["xc", "xc"] + gap
    for e in events:
        stream += ["g", e] + gap
    if sites:
        stream = [tuple(i in e for i in sites) for e in stream]
    for k in range(1, max(2, pad) + 1):
        yield Counter(zip(*(stream[j:] for j in range(k))))


def six():
    h, k = blocks(H), blocks(K)
    for pad in (1, 2, 4, 8):
        def outside(order):
            return list(windows(["g" + e + "?" for e in order], pad))
        assert outside(H) == outside(K)
        for size in (1, 2):
            for sites in combinations(SIX, size):
                assert list(windows(h.blocks, pad, sites)) == list(windows(k.blocks, pad, sites))

    changed = {ij for ij in h.q.keys() | k.q.keys() if h.q[ij] != k.q[ij]}
    assert changed == {tuple(s) for s in ("ac", "ag", "ax", "bc", "bg", "bx")}
    for i in SIX:
        assert sum(w for ij, w in h.q.items() if i in ij) == sum(w for ij, w in k.q.items() if i in ij)
    for order, run, other, answer, reverse in ((H, h, k, "b", "a"), (K, k, h, "a", "b")):
        assert run.drives == [F(2, 5), F(4, 15), F(-1, 30), F(-1, 30)]
        assert run.gates == "1100" and run.probes == ["", "", "", answer, answer]
        assert (run.q[answer, "x"], run.q[reverse, "x"]) == (F(1, 3), F(1, 2))
        assert not probe(SIX, run.q, "")
        swapped = run.q.copy()
        for src, expect in ((other.q, reverse), (run.q, answer)):
            for ij in changed:
                swapped[ij] = src[ij]
            assert swapped == src and probe(SIX, swapped, "x") == (expect,)
        for mode, omit, gates, end in (("borrow", 0, "1110", ""), ("open", 0, "1111", ""),
                                       ("field", 1, "1110", ""), ("field", 2, "1110", reverse)):
            edit = blocks(order, mode, omit=omit)
            assert (edit.gates, edit.probes[-1]) == (gates, end)
        assert blocks(order) == run

    totals = Counter()
    for order in permutations(H):
        field, sizes, twice, first = (blocks(order, m) for m in ("field", "sizes", "twice", "first"))
        assert field == sizes
        assert twice.gates.count("1") == 2 and field.probes[-1] == twice.probes[-1]
        for run in (field, twice):
            assert run.probes[-1] == "".join(i for i in "ab" if run.gates[order.index(i)] == "0")
        assert (field.gates != twice.gates) == (field.probes[-1] != first.probes[-1])
        totals[field.gates, field.probes[-1]] += 1
    assert totals == {("1100", ""): 4, ("1100", "a"): 8, ("1100", "b"): 8,
                      ("1110", "a"): 2, ("1110", "b"): 2}
    ordinary, first, twice = (blocks(DOUBLE, m) for m in ("field", "first", "twice"))
    assert ordinary.drives[2] == F(2, 15) and ordinary.probes[-1] == "a"
    assert first.probes[-1] == "gab"
    assert (ordinary.probes[2], twice.probes[2], twice.gates) == ("", "ga", "1010")
    three, sizes = blocks(H, repeat=3), blocks(H, "sizes", repeat=3)
    assert (three.gates, sizes.gates, three.probes[-1], sizes.probes[-1]) == ("1110", "1100", "", "b")
    return {"H_K": [h.probes, k.probes], "changed_links": ["".join(e) for e in sorted(changed)],
            "orders_by_gates_and_end": [[*key, n] for key, n in sorted(totals.items())],
            "bc_ac_b_a": {r.gates: r.probes for r in (ordinary, first, twice)},
            "three_xc_H": [three.gates, sizes.gates]}


GRID = tuple(range(1, 17))
ROWS = [GRID[j:j+4] for j in range(0, 16, 4)]
COLS = list(zip(*ROWS))
SQUARES = [(1, 2, 5, 6), (11, 12, 15, 16)]


def transpose(cue):
    return tuple(sorted(1 + 4 * ((j - 1) % 4) + (j - 1) // 4 for j in cue))


def prepare(groups, rest, omit=()):
    written = [pair for g in groups for pair in combinations(g, 2)]
    states, pulses = [loads(written)], []
    for k, square in enumerate(SQUARES, 1):
        states.append(loads(written + [square]))
        event = probe(GRID, states[-2], square)
        pulses.append(event)
        written.append(square)
        if k not in omit:
            written.append(event)
        states.append(loads(written))
    written.extend(pair for g in rest for pair in combinations(g, 2))
    states.append(loads(written))
    return states, pulses


def minimum(r, c):
    """At 1..4 hits equal early answers mean both sets of three neighbours
    missed or both hit. Misses give final load <= 1/3 + k/7 < 8k/15.
    Hits give >= 2 + 1/7 > 32/15. The empty cue ties in both preparations.
    """
    # No cue here touches site 1, so no probe write changes its row.
    rows = [contrasts(GRID, q, 1) for q in (r[0], c[0], r[-1], c[-1])]
    counts = Counter()
    for k in range(16):
        for p in combinations(GRID[1:], k):
            a, b, x, y = (sum(row[j] for j in p) > 0 for row in rows)
            counts[k, a != b, x != y] += 1
    assert sum(counts.values()) == 2**15
    acquired = {k: n for (k, old, new), n in counts.items() if new and not old}
    assert acquired == {5: 224, 6: 180, 9: 180, 10: 224}
    return acquired


def sixteen():
    r, bottom_top = prepare(ROWS, COLS)
    c, right_left = prepare(COLS, ROWS)
    assert bottom_top == [GRID[8:], GRID[:8]]
    assert right_left == list(map(transpose, bottom_top))
    assert Counter(sum(bottom_top, ())) == Counter(sum(right_left, ())) == Counter(GRID)
    common = r[0] + c[0] + loads(SQUARES)
    old, new = (3, 11), (3, 6, 7, 9, 11)
    for omit in ((1,), (2,), (1, 2), ()):
        for groups, rest, expected, normal in ((ROWS, COLS, bottom_top, r), (COLS, ROWS, right_left, c)):
            states, actual = prepare(groups, rest, omit)
            assert actual == expected
            assert states[-1] == common + loads(e for k, e in enumerate(actual, 1) if k not in omit)
            for cue in (old, new):
                control = common if 2 in omit else normal[-1]
                assert drive(GRID, states[-1], 1, cue) == drive(GRID, control, 1, cue)
    for original, donor, source, target in ((r, c, bottom_top, right_left), (c, r, right_left, bottom_top)):
        swapped = original[-1] - loads(source) + loads(target)
        assert swapped == donor[-1] and swapped - loads(target) + loads(source) == original[-1]

    traces = {}
    for cue in (old, new):
        trace = []
        for a, b in zip(r, c):
            d = [drive(GRID, q, 1, cue) for q in (a, b)]
            assert d == [drive(GRID, q, 1, transpose(cue)) for q in (b, a)]
            trace.append(d)
        traces[len(cue)] = trace
    assert traces[2][0] == [F(-3, 5), F(2, 5)] and traces[2][-1] == [F(-8, 105), F(1, 15)]
    assert traces[5] == [[0, 0]] * 4 + [[F(-2, 21), F(1, 21)]] * 2
    pairs = Counter()
    for cue in combinations(GRID, 2):
        a, b = (probe(GRID, states[-1], cue) for states in (r, c))
        pairs[a != b, (1 in a) != (1 in b)] += 1
    assert pairs == {(False, False): 44, (True, False): 52, (True, True): 24}
    return {"site_1_drives": traces, "different_pairs": [pairs[True, False] + pairs[True, True],
                                                         pairs[True, True]],
            "new_at_site_1_by_size": minimum(r, c)}


if __name__ == "__main__":
    print(json.dumps({"six": six(), "sixteen": sixteen()}, default=str, separators=(",", ":")))

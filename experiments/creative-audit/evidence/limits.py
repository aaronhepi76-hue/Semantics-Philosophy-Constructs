"""Alternative derivations for joint answers, timing and named receipts."""
from collections import Counter, defaultdict
import csv
from itertools import product
from pathlib import Path
import sys


def habit():
    def readable(offers, b):
        visible = b + offers.replace(".", "")
        return (int(visible[-1] == b), int(len(set(visible)) == 1))

    def both(offers, b):
        words = product(*(".01" if c == "?" else c for c in offers))
        direct = frozenset(readable("".join(w), b) for w in words)
        state = {(1, 1)}
        for c in offers:
            if c == "?":
                state.update({(0, 0)} | {(1, same) for _, same in state})
            elif c != ".":
                state = {(int(c == b), int(same and c == b)) for _, same in state}
        assert state == direct
        return direct

    for bs in ("01", "0", "1"):
        counts = []
        for bound in range(5):
            apart = defaultdict(set)
            for w in product(".01?", repeat=4):
                if w.count("?") > bound:
                    continue
                joint = tuple(both("".join(w), b) for b in bs)
                sep = tuple(frozenset(v) for j in joint for v in zip(*j))
                apart[sep].add(joint)
            counts.append((len(apart), sum(map(len, apart.values()))))
        print("Habit, b =", bs, "max misses 0..4 (separate, joint)", counts)
        assert counts[0] == ((5, 5) if len(bs) == 2 else (3, 3))
        assert counts[1][0] == counts[1][1]
        assert counts[-1] == ((11, 14) if len(bs) == 2 else (6, 7))
        for b in bs:
            assert both("...?", b) == {(0, 0), (1, 1)}
            assert both("..??", b) == {(0, 0), (1, 0), (1, 1)}


def times(folder):
    with (folder / "starts.csv").open(encoding="utf8", newline="") as f:
        # Use external schedule columns, never the stored kept-set column.
        history = []
        for r in csv.DictReader(f):
            d = int(r["d"])
            offset = (-1 if r["source"] == "E" else 1) * int(r["gap"])
            history.append((d, d + offset))
    assert len(history) == 18
    within = {4, 5, 6}
    counts = Counter(a for h in history for a in h)
    assert [counts[i] for i in range(1, 10)] == [1, 2, 3, 8, 8, 8, 3, 2, 1]
    forced = outside = rescued = 0
    for d, a in history:
        same_two = sum(set(h) == {a, d} for h in history)
        # Both earlier examples permit the other age, but at least one excludes d.
        wrong = counts[a] ** 2 - same_two ** 2
        if a in within:
            assert same_two == 2
            forced += wrong
        else:
            outside += wrong
            rescued += same_two ** 2
    print("Timing. Forced under specified constant-history obligation, outside, open to right",
          16 * forced, 16 * outside, 16 * rescued)
    assert (forced, outside, rescued) == (360, 60, 12)
    # Independently check each recorded later link. The crossed design has 16 item pairs per time.
    tally = Counter()
    with (folder / "later.csv").open(encoding="utf8", newline="") as f:
        for r in csv.DictReader(f):
            allowed = set(history[int(r["first"])]) & set(history[int(r["second"])])
            d = int(r["d"])
            gap = int(r["gap"])
            early = d if r["source"] == "E" else d + gap
            at = [early, early - gap]
            consistent = [(i, a) for i, a in enumerate(at) if a in allowed]
            raw = "".join("EL"[i] for i, a in consistent) or "-"
            assert raw == r["links"]
            filtered = [i for i, a in consistent if a in within]
            if len(filtered) == 1 and "EL"[filtered[0]] != r["source"]:
                tally["forced"] += 1
            if not filtered and len(raw) == 1 and raw not in ("-", r["source"]):
                tally["outside"] += 1
            if raw == "EL" and len(filtered) == 1:
                assert "EL"[filtered[0]] == r["source"]
                tally["rescued"] += 1
    assert tally == dict(forced=forced, outside=outside, rescued=rescued)


def unnamed():
    # Represent a relation by two rows of possible y values, one for each x.
    rows = [frozenset(), frozenset((0,)), frozenset((1,)), frozenset((0, 1))]
    rel = {i + 4*j: (x, y) for i, x in enumerate(rows)
           for j, y in enumerate(rows) if (i, j) != (0, 0)}
    def tests(rowpair):
        # All two-bit settings of each side, compared on every admitted edge.
        return tuple(frozenset(t[x] == t[2+y] for x, ys in enumerate(rowpair) for y in ys)
                     for t in product((0, 1), repeat=4))

    def groups(masks, observations):
        classes = defaultdict(list)
        for m in masks:
            classes[tests(rel[m])].append(m)
        # A common zero is always possible. Where this first test leaves alternatives,
        # both x rows are populated in every member. All additional tests used are shared.
        merged = []
        for group in classes.values():
            if len(group) > 1:
                assert all(all(rel[m]) for m in group)
            same = defaultdict(list)
            for m in group:
                signatures = tuple(tests([ys if x == k else () for x, ys in enumerate(rel[m])])
                                   for k in observations)
                same[signatures].append(m)
            merged.extend(same.values())
        return merged

    for family, expected in ((list(rel), [11, 13, 15]), ([7, 8, 10, 12, 15], [4, 5, 5])):
        partitions = [groups(family, obs) for obs in ((), (1,), (0, 1))]
        sizes = [len(p) for p in partitions]
        print("Relations", len(family), "no source data, unnamed, name available", sizes,
              "unnamed mergers", [g for g in partitions[1] if len(g) > 1])
        assert sizes == expected


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run with assertions enabled and path to pairs.")
    habit()
    times(Path(sys.argv[1]))
    unnamed()

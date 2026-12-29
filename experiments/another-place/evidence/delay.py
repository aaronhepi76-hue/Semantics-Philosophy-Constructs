"""Finite test of ordered, arbitrarily delayed samples after a reset.

Run python3 -ISB delay.py.  forecast(events, budget) is a small independent
oracle for moves of P/Q and readings of X/Y. It enumerates queues, never
consults shortages, and is meant for very short records. For n events and
k readings on a line there can be binomial(n+k, k) ways to place samples
among the cuts including a hidden reversal, before checking delivery dates.
There are at most seven distinct placements up to renaming fresh sites and
at most 2(n+1) relevant insertions of a single extra reversal per placement.
"""

from functools import lru_cache
from itertools import product
import json


MOVES = (("move", "P"), ("move", "Q"))
READS = tuple(("read", w, bit) for w in "XY" for bit in (0, 1))
BOUND = 6


@lru_cache(maxsize=4096)
def _samples(schedule):
    """All delivered bit strings on one line. Each character is one event.

    Before each event take any number of samples still needed. Samples never
    delivered in this record can be omitted. Multiple samples at the same
    setting are separate queue entries. Either initial reading is possible.
    """
    total = schedule.count("r")
    words = set()

    def play(i, setting, queue, word):
        if i == len(schedule):
            words.add(word)
            return
        for number in range(total - len(queue) - len(word) + 1):
            waiting = queue + (setting,) * number
            if schedule[i] == "r":
                if waiting:
                    play(i + 1, setting, waiting[1:], word + waiting[:1])
            else:
                play(i + 1, setting ^ (schedule[i] == "t"), waiting, word)

    for initial in (0, 1):
        play(0, initial, (), ())
    return frozenset(words)


def _streams(history, lines, sites):
    # Only order on the same line matters. At fixed delivery slots a tuple of
    # per-line words specifies exactly one interleaved sequence of reports.
    def schedule(line, site):
        return "".join("r" if e == line else "t" if e == site else "."
                       for e in history)

    return product(*(_samples(schedule(w, p)) for w, p in zip(lines, sites)))


@lru_cache(maxsize=1536)
def _worlds(shape):
    """Map each distinct placement to the streams for budgets zero and one."""
    lines = tuple(w for w in "XY" if w in shape)
    familiar = tuple(p for p in "PQ" if p in shape)
    # A private lowercase name represents any unoperated site for that line.
    # Distinct unoperated sites can always be renamed this way.
    choices = [familiar + (w.lower(),) for w in lines]
    worlds = {}
    for sites in product(*choices):
        if len(set(sites)) != len(sites):
            continue
        plain = set(_streams(shape, lines, sites))
        extra = plain.copy()
        # Vary the site AND the cut of a real toggle. An unsampled site's
        # toggle has the same effect on the reports as no extra toggle.
        for site in sites:
            for cut in range(len(shape) + 1):
                history = shape[:cut] + site + shape[cut:]
                extra.update(_streams(history, lines, sites))
        worlds[sites] = plain, extra
    return lines, worlds


def forecast(events, budget):
    """Return each encountered line's forced P/Q, 'open' or 'conflict'.

    events is a tuple of ('move', name) and ('read', line, bit) events.
    budget is zero or one across the entire history.
    """
    if budget not in (0, 1) or any(e not in MOVES + READS for e in events):
        raise ValueError("expected moves P/Q, binary readings X/Y and budget 0/1")
    lines, worlds = _worlds("".join(e[1] for e in events))
    reports = tuple(tuple(e[2] for e in events if e[1] == w) for w in lines)
    fits = [sites for sites, streams in worlds.items() if reports in streams[budget]]
    if not fits:
        return dict.fromkeys(lines, "conflict")
    result = {}
    for i, w in enumerate(lines):
        p = fits[0][i]
        forced = p in "PQ" and all(sites[i] == p for sites in fits)
        result[w] = p if forced else "open"
    return result


def _shortage(shape, line, site, word):
    """Prediction under test. Check every cut even if the site moves later."""
    readings = iter(word)
    last = None
    changes = moves = peak = 0
    for e in shape:
        if e == line:
            bit = next(readings)
            changes += last is not None and bit != last
            last = bit
        moves += e == site
        peak = max(peak, changes - moves)
    return peak


def compare():
    totals = [dict(records=0, placements_tested=0, feasible=[0, 0])
              for _ in range(3)]
    for n in range(BOUND + 1):
        for labels in product("PQXY", repeat=n):
            shape = "".join(labels)
            lines, worlds = _worlds(shape)
            counts = totals[len(lines)]
            words = [product((0, 1), repeat=shape.count(w)) for w in lines]
            for reports in product(*words):
                counts["records"] += 1
                for sites, streams in worlds.items():
                    counts["placements_tested"] += 1
                    cost = sum(_shortage(shape, w, p, bits)
                               for w, p, bits in zip(lines, sites, reports))
                    for budget in (0, 1):
                        actual = reports in streams[budget]
                        assert actual == (cost <= budget), (
                            shape, reports, sites, budget, actual, cost)
                        counts["feasible"][budget] += actual
    assert sum(row["records"] for row in totals) == sum(
        6 ** n for n in range(BOUND + 1))
    return totals


def examples():
    p, _ = MOVES
    x0, x1, y0, y1 = READS
    cases = (
        ("delayed_repeats", (p, x0, x0, x1), ("P", "open")),
        ("second_change", (p, x0, x1, x0), ("conflict", "P")),
        ("late_P", (x0, x1, p, x0), ("conflict", "P")),
        ("two_shortages", (x0, y0, x1, y1), ("conflict", "conflict")),
        ("one_shared_allowance", (x0, y0, x1, p, y1), ("conflict", "open")),
    )
    results = {}
    for name, events, expected_x in cases:
        pair = [forecast(events, budget) for budget in (0, 1)]
        assert tuple(r["X"] for r in pair) == expected_x
        results[name] = pair
    assert results["two_shortages"][1]["Y"] == "conflict"
    assert results["one_shared_allowance"][1]["Y"] == "P"
    assert forecast((x0, x1, p), 1) == {"X": "open"}
    return results


if __name__ == "__main__":
    print(json.dumps(dict(max_visible_events=BOUND, budgets=[0, 1],
                          by_line_count=compare(), examples=examples()),
                     separators=(",", ":"), sort_keys=True))

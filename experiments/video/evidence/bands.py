"""Replay agenda/video/bands.md and the two fourth views in discrimination.md.

Design recorded before trials. Retain only the latest frame and viable
divisions for a new comparison. A longer use also retains the joint alternatives
for the comparison just made. Check both against complete motion histories.
The motion law, candidate bands, arithmetic and probe locations are supplied.
A route can be wrong despite these grants. A full reconstruction can agree
without using any retained division. Neither test identifies a physical object.

Supplementary controls within that law:
* Cross both outer signs separately, both B intensity orders and two payload
  arrays independently for each copy. Change one of the twelve amounts at a time.
* Use a reversal on the fourth view. Also reflect the last B of the late
  selection case to 0103. Exchange the surviving division at the later lookup
  only, with different local payloads, then restore it. This is a second
  intervention, distinct from the exchange immediately before view three.
* Test every word of local shift sets across one to three transitions, including
  empty sets. Require a concrete array witness per row word, compare full
  surviving histories and every routed site on these representatives. This
  covers shift sets, not all four-frame intensity films.

A different source, sign or local amount from that predicted, agreement after
a discriminating swap, a change in the reconstruction upon an unused swap,
or a failed restoration refutes the corresponding implementation claim.
"""

from collections import Counter
from itertools import product
import json
from typing import NamedTuple

D = (-1, 1)
GROUPS = {
    "ABC": ((0, 1, 2),),
    "AB|C": ((0, 1), (2,)),
    "A|BC": ((0,), (1, 2)),
}
ALL = tuple(GROUPS)
ROWS = range(3)
COLUMNS = range(4)
Frame = tuple[str, str, str]
Plan = tuple[str, tuple[int, int, int]]  # one division and a joint displacement


class State(NamedTuple):
    frame: Frame
    live: tuple[str, ...] = ALL


class Reading(NamedTuple):
    source: int
    amount: int
    before: int
    after: int
    sign: int


def local(old, new, bound=1):
    """Possible displacements at the four sites taken together."""
    def fits(d):
        for x in COLUMNS:
            a, b = int(old[x]), int(new[(x + d) % 4])
            if bool(a) != bool(b) or abs(a - b) > bound:
                return False
        return True

    return tuple(d for d in D if fits(d))


def joint(live, shifts, redivide=False):
    """Return all simultaneous assignments. An impossible prefix stays so."""
    plans = []
    survivors = []
    for cut in (ALL if redivide and live else live):
        blocks = GROUPS[cut]
        allowed = [tuple(d for d in D if all(d in shifts[r] for r in band))
                   for band in blocks]
        if all(allowed):
            survivors.append(cut)
        for ds in product(*allowed):
            plans.append((cut, tuple(d for d, band in zip(ds, blocks) for _ in band)))
    return tuple(survivors), tuple(plans)


def advance(state, frame, bound=1, redivide=False):
    shifts = tuple(local(a, b, bound) for a, b in zip(state.frame, frame))
    live, plans = joint(state.live, shifts, redivide)
    return State(frame, live), shifts, plans


def route(old, new, amounts, plans: tuple[Plan, ...]):
    """Read backwards at each destination. Amounts do not enter advance()."""
    def compare(r, x, d):
        y = (x - d) % 4
        a, b = int(old[r][y]), int(new[r][x])
        return Reading(y, amounts[r][y], a, b, (b > a) - (b < a))

    return {(p,): tuple(tuple(compare(r, x, p[1][r]) for x in COLUMNS)
                        for r in ROWS) for p in plans}


def selected(routes, live):
    """Use later division evidence to retrieve earlier comparisons locally."""
    return {path: readings for path, readings in routes.items()
            if path[-1][0] in live}


def carry(routes, plans, redivide=False):
    """Transport the earlier changes, including their signs and payloads."""
    out = {}
    for p in plans:
        cut, ds = p
        previous = routes if redivide else selected(routes, (cut,))
        for path, old in previous.items():
            out[path + (p,)] = tuple(
                tuple(old[r][(x - ds[r]) % 4] for x in COLUMNS) for r in ROWS)
    return out


# Independent reconstruction. No calls to local, joint, advance, route,
# selected or carry. Generate whole histories before inspecting the images.
class Replay(NamedTuple):
    frames: tuple[Frame, ...]
    unused: tuple[str, ...]


def histories(n, redivide=False):
    for cuts in product(("ABC", "A|BC", "AB|C"), repeat=n if redivide else 1):
        options = []
        for cut in (cuts if redivide else cuts * n):
            step = []
            for a, b, c in product((-1, 1), repeat=3):
                if cut != "A|BC" and a != b:
                    continue
                if cut != "AB|C" and b != c:
                    continue
                step.append((cut, (a, b, c)))
            options.append(step)
        yield from product(*options)


# Legal successors indexed by previous reading. Zero can only yield zero.
SUCCESSORS = {1: ("0", "12", "123", "23"), 2: ("0", "123", "123", "123")}


def accepts(before, after, d, bound=1):
    allowed = SUCCESSORS[bound]
    return all(after[x] in allowed[int(before[(x - d) % 4])] for x in COLUMNS)


def consistent(frames, first_bound=1, redivide=False):
    return tuple(h for h in histories(len(frames) - 1, redivide)
                 if all(accepts(frames[t][r], frames[t+1][r], p[1][r],
                                1 if t else first_bound)
                        for t, p in enumerate(h) for r in ROWS))


def forward(frames, amounts, accepted):
    """Move each earlier source forwards. Keep all suffixes from view two
    (view one in a two-view film). Equal suffixes have identical effects.
    """
    start = 0 if len(frames) == 2 else 1
    result = {}
    for h in accepted:
        suffix = h[start:]
        table = [[None] * 4 for _ in ROWS]
        for r, row in enumerate(frames[start]):
            for source, value in enumerate(row):
                x = (source + suffix[0][1][r]) % 4
                new = frames[start + 1][r][x]
                sign = 0 if value == new else (1 if value < new else -1)
                for _, ds in suffix[1:]:
                    x = (x + ds[r]) % 4
                table[r][x] = Reading(source, amounts[r][source],
                                      int(value), int(new), sign)
        result[suffix] = tuple(map(tuple, table))
    return result


def reconstruct(copy, amounts, first_bound=1, redivide=False):
    frames = copy.frames
    return forward(frames, amounts, consistent(frames, first_bound, redivide))


def reconstruct_earlier(copy, amounts):
    """Recompute the view 3 changes with all four frames as evidence."""
    accepted = consistent(copy.frames)
    return forward(copy.frames[:-1], amounts, (h[:-1] for h in accepted))


# Examiner. None of the predictions or interventions goes into either law.
def check(ok, *case):
    if not ok:
        raise AssertionError(case)


PAYLOAD = (
    ((21, 82, 47, 63), (19, 56, 75, 32), (44, 68, 93, 15)),
    ((41, 23, 59, 86), (87, 12, 36, 94), (16, 38, 27, 65)),
)


def arrows(ds):
    return "".join("+" if d == 1 else "-" for d in ds)


def detail(routes, *, source=None):
    """Print the B change at column 2 in view 3 or track a given B source."""
    out = []
    for path, field in sorted(routes.items()):
        if source is None:
            x = (2 + sum(ds[1] for _, ds in path[1:])) % 4
        else:
            x, = [i for i, cell in enumerate(field[1]) if cell.source == source]
        out.append(dict(cuts=[cut for cut, _ in path],
                        steps=[arrows(ds) for _, ds in path],
                        destination=x, **field[1][x]._asdict()))
    return out


def film(a, b, c):
    """Outside entries are indices. Convert to literal sensor readings."""
    def dot(x):
        return "0" * x + "1" + "0" * (3 - x)
    return tuple((dot(x), row, dot(y)) for x, row, y in zip(a, b, c, strict=True))


def starts(a=1, c=-1, invert=False):
    b = ("3010", "0301", "2020") if invert else ("1030", "0103", "2020")
    return tuple(film((x, 2, 2+a), b, (4-x, 2, 2+c)) for x in (1, 3))


def exercise(frames, payload=0, first_bound=1, redivide=False):
    """Observe the two programmes separately on all prefixes of an example."""
    amounts = PAYLOAD[payload]
    state = State(frames[0])
    record = dict(frames=frames, payload=payload, first_bound=first_bound,
                  redivide=redivide, live=[], shifts=[])
    third = None
    for t, frame in enumerate(frames[1:], 1):
        prior = state
        state, masks, plans = advance(prior, frame, first_bound if t == 1 else 1,
                                      redivide)
        record["live"].append(state.live)
        record["shifts"].append(list(map(arrows, masks)))
        full = consistent(frames[:t+1], first_bound, redivide)
        check(set(plans) == {h[-1] for h in full}, "joint plans", record)
        check(set(state.live) == {h[-1][0] for h in full}, "divisions", record)
        if t == 1:
            continue
        if t == 2:
            third = routes = route(prior.frame, frame, amounts, plans)
            record["at_three"] = detail(routes)
        else:
            routes = carry(third, plans, redivide)
            record["at_four"] = detail(routes)
            record["from_B1"] = detail(routes, source=1)
        check(routes == forward(frames[:t+1], amounts, full),
              "reconstruction", record)
    return record, third, routes, state.live


def paired(a, c, invert, loads):
    frames = starts(a, c, invert)
    originals = tuple(advance(State(f[0]), f[1])[0] for f in frames)
    check(tuple(s.live for s in originals) == (("AB|C",), ("A|BC",)), "prefix")
    peers = tuple(Replay(f, s.live) for f, s in zip(frames, originals))
    states, controls = originals, peers
    seen, rows = [], []
    for stage in ("ordinary", "exchanged", "restored"):
        if stage != "ordinary":
            states = tuple(s._replace(live=states[1-i].live)
                           for i, s in enumerate(states))
            controls = tuple(p._replace(unused=controls[1-i].unused)
                             for i, p in enumerate(controls))
        results = []
        for i, s in enumerate(states):
            amounts = PAYLOAD[loads[i]]
            current, _, plans = advance(s, frames[i][2])
            actual = route(s.frame, current.frame, amounts, plans)
            direct = reconstruct(controls[i], amounts)
            if stage == "ordinary":
                check(actual == direct, "ordinary", frames[i])
            k = 1-i if stage == "exchanged" else i
            check(s.live == originals[k].live == controls[i].unused
                  and current.live == s.live, "wrong exchange", stage)
            d = (a, c)[k]
            x = 2 - d
            old = int(frames[i][1][1][x])
            expected = Reading(x, amounts[1][x], old, 2, 2 - old)
            check(len(actual) == 1 and next(iter(actual.values()))[1][2] == expected,
                  "wrong local record", frames[i], stage)
            if stage != "ordinary":
                check(direct == seen[0][i], "unused record had an effect", stage)
                check(actual == reconstruct(peers[k], amounts), "wrong route", stage)
            results.append(actual)
            rows.append(dict(stage=stage, copy=i, live=s.live, routed=detail(actual),
                             direct=detail(direct)))
        seen.append(results)
    check(states == originals and controls == peers and seen[0] == seen[2],
          "restoration")
    for i in (0, 1):
        first, second = (next(iter(turn[i].values()))[1][2] for turn in seen[:2])
        for key in ("source", "amount", "sign"):
            check((getattr(first, key) != getattr(second, key)) == (a != c),
                  "source, amount or sign", a, c, key)
    return dict(frames=frames, payloads=loads, results=rows)


def sensitivity():
    count = 0
    for f in starts():
        s = advance(State(f[0]), f[1])[0]
        _, _, plans = advance(s, f[2])
        original = route(s.frame, f[2], PAYLOAD[0], plans)
        for r, x in product(ROWS, COLUMNS):
            changed = [list(row) for row in PAYLOAD[0]]
            changed[r][x] = PAYLOAD[1][r][x]
            actual = route(s.frame, f[2], changed, plans)
            check(actual == reconstruct(Replay(f, s.live), changed), "single change")
            for path, field in original.items():
                for rr, row in enumerate(field):
                    for y, cell in enumerate(row):
                        new = actual[path][rr][y]
                        expected = cell._replace(amount=changed[r][x]) if (
                            rr == r and cell.source == x) else cell
                        check(new == expected, "payload leakage")
            count += 1
    return count


def late_selection():
    # Both earlier amounts entered increases. Only the later evidence selects one.
    frames = [film((1, 2, 3, 0), ("1010", "0101", "1020", b), (1, 2, 1, 0))
              for b in ("0301", "0103")]
    runs = [exercise(f, i) for i, f in enumerate(frames)]
    for i, (record, earlier, latest, live) in enumerate(runs):
        check(live == (("A|BC",) if i == 0 else ("AB|C",)), "late division")
        check({(d["source"], d["before"], d["sign"]) for d in detail(earlier)}
              == {(1, 1, 1), (3, 1, 1)}, "coincident effect")
        check({d["source"] for d in detail(latest)} == {3 - 2*i}, "late source")

    originals = tuple(run[3] for run in runs)
    installed = originals
    controls = tuple(Replay(f, live) for f, live in zip(frames, originals))
    direct = tuple(reconstruct_earlier(copy, PAYLOAD[i])
                   for i, copy in enumerate(controls))
    outputs = []
    for stage in ("ordinary", "exchanged", "restored"):
        if stage != "ordinary":
            installed = installed[::-1]
            controls = tuple(p._replace(unused=controls[1-i].unused)
                             for i, p in enumerate(controls))
        for i, live in enumerate(installed):
            lookup = selected(runs[i][1], live)
            source = (3 - 2*i) if stage != "exchanged" else (1 + 2*i)
            reading, = lookup.values()
            check(reading[1][2] == Reading(source, PAYLOAD[i][1][source], 1, 2, 1),
                  "late local lookup", i, stage)
            rival = reconstruct_earlier(controls[i], PAYLOAD[i])
            check(controls[i].unused == live and rival == direct[i], "late rival", stage)
            check((lookup != rival) == (stage == "exchanged"), "late exchange", stage)
            outputs.append(dict(stage=stage, copy=i, live=live, lookup=detail(lookup),
                                direct=detail(rival)))
    check(installed == originals and outputs[0]["lookup"] == outputs[4]["lookup"]
          and outputs[1]["lookup"] == outputs[5]["lookup"], "late restoration")
    return dict(films=[run[0] for run in runs], lookup_controls=outputs)


def examples():
    out = {}
    for i, f in enumerate(starts()):
        record, _, _, _ = exercise(f)
        out[f"main_{i}"] = record
        flipped = f + film((2,), ("0202",), (2,))
        record, _, last, _ = exercise(flipped)
        entry, = detail(last)
        check(entry["destination"] == entry["source"] == 1 + 2*i,
              "reversal", entry)
        out[f"reversal_{i}"] = record
        for varying, bound in ((True, 1), (False, 2)):
            rec, third, _, live = exercise(f, first_bound=bound, redivide=varying)
            check(set(live) == {"AB|C", "A|BC"}
                  and {d["source"] for d in detail(third)} == {1, 3}, "rival", rec)
            if bound == 2:
                check(set(rec["live"][0]) == set(live), "first step tolerance")
            out[("varying_" if varying else "loose_first_") + str(i)] = rec

    aligned = film((1, 2, 3, 0), ("1030", "0103", "2020", "0202"), (1, 2, 1, 0))
    rec, third, latest, live = exercise(aligned)
    check(rec["live"] == [ALL, ALL[1:], ALL[1:]], "aligned divisions")
    check({(d["source"], d["sign"]) for d in detail(third)} == {(1, 1), (3, -1)},
          "aligned choice")
    check({tuple(p[1][1] for p in path) for path in latest} == {(-1, -1), (1, 1)}
          and {d["destination"] for d in rec["from_B1"]} == {3}, "fixed cut")
    out["aligned"] = rec
    varying, _, last, _ = exercise(aligned, redivide=True)
    check({tuple(p[1][1] for p in path) for path in last} == set(product(D, repeat=2))
          and {d["destination"] for d in varying["from_B1"]} == {1, 3},
          "independent choices")
    out["aligned_varying"] = varying
    inverted = film((1, 2, 3, 0), ("3010", "0301", "2020", "0202"), (1, 2, 1, 0))
    changed, _, alt, same_live = exercise(inverted)
    check(inverted[2:] == aligned[2:] and same_live == live and alt.keys() == latest.keys()
          and all(p["source"] == q["source"] and p["sign"] == -q["sign"] != 0
                  for p, q in zip(detail(alt), detail(latest))), "lost earlier sign")
    out["aligned_inverted"] = changed

    impossible = film((1, 2, 3), ("3010", "0103", "2020"), (1, 2, 1))
    for varying in (False, True):
        rec, empty, _, live = exercise(impossible, redivide=varying)
        check(rec["shifts"][0] == ["+", "-", "+"] and rec["live"][0] == ()
              and not live and not empty, "two cuts required")
        if not varying:
            out["impossible"] = rec
    return out


def factors():
    pairs = different = 0
    show = {}
    matrix = []
    for a, c, inv, i, j in product(D, D, (False, True), (0, 1), (0, 1)):
        record = paired(a, c, inv, (i, j))
        pairs += 1
        entries = [row["routed"][0] for row in record["results"]]
        different += all(x["source"] != y["source"]
                         for x, y in zip(entries[:2], entries[2:4]))
        if i == j == 0:
            matrix.append(dict(outer=arrows((a, c)), B_second=record["frames"][0][1][1],
                               sources=[d["source"] for d in entries],
                               signs=[d["sign"] for d in entries]))
        if (a, c, inv, i) == (1, -1, False, 0):
            show["different_amounts" if j else "common_amounts"] = record
    return dict(pairs=pairs, changed_sources_in_both_copies=different,
                unchanged_sources_in_both_copies=pairs-different,
                single_amount_changes=sensitivity(), common_payload_matrix=matrix,
                examples=show)


# Exhaustive finite comparison. Row words are sequences of allowed shift sets.
# Keep one witness per (word, last row) during extension. Two witnesses ending
# in the same row admit precisely the same continuations under the given law.
def row_words():
    rows = tuple(map("".join, product("0123", repeat=4)))
    edges = {s: [] for s in rows}
    pair_counts = Counter()
    for s, t in product(rows, repeat=2):
        shifts = local(s, t)
        check(shifts == tuple(d for d in D if accepts(s, t, d)), "row test", s, t)
        pair_counts[arrows(shifts)] += 1
        edges[s].append((t, shifts))
    yield dict(sorted(pair_counts.items()))
    witnesses = {((), s): (s,) for s in rows}
    for n in (1, 2, 3):
        extensions = {}
        for (word, s), prefix in witnesses.items():
            for t, shifts in edges[s]:
                key = (word + (shifts,), t)
                if key not in extensions:
                    extensions[key] = prefix + (t,)
        witnesses = extensions
        words = {word: path for (word, _), path in witnesses.items()}
        check(len(words) == 4**n, "missing word", n)
        yield words


def candidates_by_row(catalogue, films):
    # A bit identifies one full literal history. Screen each against actual
    # arrays a row at a time and intersect the three resulting sets. No early
    # inference of divisions or reuse of the streaming receiver's masks.
    def allows(r, frames, h):
        return all(accepts(frames[t], frames[t+1], p[1][r]) for t, p in enumerate(h))

    return [{w: sum(1 << i for i, h in enumerate(catalogue) if allows(r, f, h))
             for w, f in films.items()} for r in ROWS]


def compare_words(n, words):
    catalogue = tuple(histories(n))
    a, b, c = candidates_by_row(catalogue, words)
    examined = accepted = routes = 0
    counts = Counter()
    # Cache the finite table of transitions for the examiner only.
    table = {}
    for three in product(words, repeat=3):
        examined += 1
        viable = a[three[0]] & b[three[1]] & c[three[2]]
        live, steps = ALL, []
        for shifts in zip(*three):
            key = (live, shifts)
            if key not in table:
                table[key] = joint(live, shifts)
            live, plans = table[key]
            steps.append(plans)
        counts[",".join(live) or "none"] += 1
        check(bool(viable) == bool(live) == bool(plans), "conflict", three)
        if not viable:
            continue

        literal = set()
        while viable:
            bit = viable & -viable
            literal.add(catalogue[bit.bit_length() - 1])
            viable ^= bit
        expanded = {h for h in product(*steps) if all(p[0] == h[0][0] for p in h)}
        check(expanded == literal and set(live) == {h[-1][0] for h in literal}
              and set(plans) == {h[-1] for h in literal},
              "histories", three)
        accepted += len(literal)

        # Every local class has a genuine film. Route all 12 amounts from
        # exposure 2 (or 1 for two views) along each surviving suffix.
        frames = tuple(zip(*(words[w] for w in three)))
        start = 0 if n == 1 else 1
        actual = route(frames[start], frames[start+1], PAYLOAD[0], steps[start])
        if n == 3:
            actual = carry(actual, steps[2])
        check(actual == forward(frames, PAYLOAD[0], literal), "payloads", three, frames)
        routes += len(actual)
    check(examined == 64**n and accepted == len(catalogue) * 2**(3*n),
          "class count", n, examined, accepted)
    return dict(transitions=n, row_words=len(words), films=examined,
                live=dict(sorted(counts.items())), transition_entries=len(table),
                literal_histories_per_film=len(catalogue), accepted_histories=accepted,
                routed_suffixes_across_films=routes, routed_sites=12 * routes)


def results():
    cases = examples()
    controls = factors()
    late = late_selection()
    words = row_words()
    pairs = next(words)
    census = [compare_words(n, ws) for n, ws in enumerate(words, 1)]
    return dict(
        key=dict(frames="Rows A, B, C in column order 0 to 3. Views start at 1.",
                 signs="Minus is left. Plus is right. Empty shift string means neither.",
                 live="Surviving divisions after each transition, including ABC if allowed.",
                 payload="Index of the view 2 array in payloads.",
                 at_three="B column 2 at view 3. Sign compares that reading with view 2.",
                 at_four="The same comparison transported to destination in view 4.",
                 from_B1="Comparisons whose source was B column 1 in view 2.",
                 steps="One joint displacement per step from view 2, in A B C order.",
                 common_payload_matrix="A and C moves into view 3. Copies 0, 1 in ordinary, exchanged, restored order. Both use payload array 0.",
                 row_pairs="Counts by allowed shifts for every pair of four-site rows.",
                 census="A word lists one row's allowed shifts over time. One film per triple of words. Fixed division, brightness bound one.",
                 transition_entries="Distinct pairs of prior live divisions and the three local shift sets."),
        payloads=PAYLOAD, examples=cases, exchange=controls, late_selection=late,
        row_pairs=pairs, census=census)


def readable(value, depth=0):
    line = json.dumps(value, ensure_ascii=False)
    if len(line) + 2*depth <= 148:
        return line
    if isinstance(value, dict):
        parts = [json.dumps(k) + ": " + readable(v, depth+1) for k, v in value.items()]
    else:
        parts = [readable(v, depth+1) for v in value]
    indent = "\n" + "  " * depth
    return line[0] + indent + "  " + ("," + indent + "  ").join(parts) + indent + line[-1]


if __name__ == "__main__":
    print(readable(results()))

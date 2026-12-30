"""Independent replay of agenda/automatic-suppression/context.md at 56b7972.

Count past groups of simultaneous responders, including the forced pairs.
No matrix of strengths is updated. Each block starts with forced or low
contacts only, so the preceding pulse set has no effect at this boundary.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
import json


HISTORIES = ("00", "01", "10", "11")
MODES = ("", "U", "V", "UV")


def pairs(n, x, y):
    if n == 5:
        return dict(UV=0, UA=3*(1-x), UB=2, UR=5, VA=3, VB=2*(1-y),
                    VR=7, AB=3, AR=2, BR=1)
    assert n == 13
    p = dict(Aa=5, Bb=4, AB=3, Ab=3, aB=3, ab=3, CA=4, Ca=2, CB=5, Cb=2)
    p.update(zip(("R"+j for j in "14AaBbCD"), (3, 4, 1, 3, 0, 3, 4, 19), strict=True))
    for i, u, v in (("A", 14-4*x, 13), ("a", 10+4*x, 13),
                    ("B", 13, 14-4*y), ("b", 13, 10+4*y), ("C", 13, 10)):
        for j, w in zip("123456", (4, 3, u-7, 4, 3, v-7), strict=True):
            p[i+j] = w
        p[i+"D"] = 48 - sum(w for k, w in p.items() if i in k)
    return p


def write(events, group):
    if len(group) > 1:
        events[frozenset(group)] += 1


def prepare(n):
    counts = {h: pairs(n, *map(int, h)) for h in HISTORIES}
    duration = 1 + max(sum(p.values()) for p in counts.values())
    prepared = {}
    for h, p in counts.items():
        assert len(set(map(frozenset, p))) == len(p) and min(p.values()) >= 0
        events = Counter()
        for group, k in p.items():
            for _ in range(k):
                write(events, group)
        for _ in range(duration - sum(p.values())):
            write(events, "")
        assert events == Counter({frozenset(k): v for k, v in p.items()})
        assert sum(k for g, k in events.items() if "R" in g) == (15 if n == 5 else 37)
        if n == 13:
            assert all(sum(k for g, k in events.items() if i in g) == 48 for i in "AaBbC")
        prepared[h] = events
    return duration, prepared


def drive(n, events, i, pulses):
    # Each event containing i put one unit in its row. Its partners divided
    # that unit equally. Subtract the share on the presently active partners.
    active = set(pulses) - {i}
    fraction = Q(len(active), n-1)
    return sum((k * (fraction - Q(len(g & active), len(g)-1))
                for g, k in events.items() if i in g), Q(0))


@dataclass
class Read:
    cue: frozenset
    middle: dict
    senders: frozenset
    final: dict
    pulses: frozenset
    after: Counter


def block(n, start, mode="UV", *, intercept="", supply="", prevent=""):
    """Only R's incoming set is edited. 'prevent' instead stops a final pulse."""
    u, v, high, candidates = (("U", "V", "", "UAB") if n == 5 else
                              ("123", "456", "14", "AaBbC"))
    cue = frozenset((u if "U" in mode else "") + (v if "V" in mode else ""))
    events = start.copy()
    write(events, cue)
    middle = {i: drive(n, events, i, cue) for i in candidates}
    senders = frozenset(high).union(i for i in middle if middle[i] > 0)
    write(events, senders)
    assert set(intercept) <= senders and not (set(supply) & senders)
    arrivals = senders.difference(intercept).union(supply)
    final = {i: drive(n, events, i, arrivals if i == "R" else senders) for i in "ABR"}
    positives = frozenset(i for i in final if final[i] > 0)
    assert set(prevent) <= positives
    pulses = positives.difference(prevent)
    write(events, pulses)
    return Read(cue, middle, senders, final, pulses, events)


def units(n, value):
    scaled = value * (n-1)
    assert scaled.denominator == 1
    return int(scaled)


def result(n, read):
    return units(n, read.final["R"])


def names(group):
    return "".join(sorted(group))


def probes(n, start):
    branches = [block(n, start, m) for m in MODES]
    values = [result(n, p) for p in branches]
    # Reconstruct the mixed difference from contributions of each arrival.
    # R is silent until the final read, so its row remains common.
    mixed = values[3] - values[1] - values[2] + values[0]
    terms = Counter()
    for sign, p in zip((1, -1, -1, 1), branches, strict=True):
        for i in p.senders:
            terms[i] += sign
    assert mixed == units(n, sum(k * drive(n, start, "R", i) for i, k in terms.items()))
    return branches, values + [mixed]


def certify_tail(start, x, y):
    """Induction on extra joint blocks after the first, for thirteen sites.

    Suppose t more copies of the next joint increment have accumulated.
    Every drive with fixed inputs is affine in t. The second contact has
    zero slope on all copies, fixing its senders. R also has zero slope.
    Joint A and B finish nonpositive and never rise, so the final contact
    writes nothing. This reproduces the same increment at t+1.
    """
    copies = [block(13, start, m) for m in MODES]
    j = copies[-1]
    step = Counter((j.cue, j.senders))
    assert j.after == start + step
    for p in copies:
        assert all(drive(13, step, i, p.cue) == 0 for i in p.middle)
        assert drive(13, step, "R", p.senders) == 0
    assert j.final["A"] <= 0 and j.final["B"] <= 0
    assert drive(13, step, "A", j.senders) == -Q(2*x, 3)
    assert drive(13, step, "B", j.senders) == -Q(2*y, 3)
    return copies


def without_event(after, pair):
    edited = after.copy()
    key = frozenset(pair)
    assert len(key) == 2 and edited[key] > 0
    edited[key] -= 1
    return edited


def earlier_controls(n, h, start, first, second):
    assert first.pulses == frozenset("AR")
    # Hold the final pulses fixed and undo only their write. Either pulse
    # stopped instead gives the same history at the next forced contact.
    removed = without_event(first.after, "AR")
    for i in "AR":
        stopped = block(n, start, prevent=i)
        assert stopped.pulses == first.pulses - {i} and stopped.after == removed
    restored = removed.copy()
    write(restored, "AR")
    assert restored == first.after and block(n, restored) == second
    retry = block(n, removed)
    again = block(n, retry.after)
    assert result(n, retry) == result(n, first)
    if n == 13:
        certify_tail(removed, *map(int, h))
    intercepted = block(n, start, intercept="A")
    assert all(intercepted.final[i] == first.final[i] for i in "AB")
    assert intercepted.after == (removed if h == "10" else first.after)
    if n == 13:
        assert result(n, intercepted) == (-20 if h == "10" else 16)
    old = drive(n, start, "R", "A")
    new = drive(n, first.after, "R", "A")
    assert "A" in second.senders
    return {
        "first_R_without_A_arrival": result(n, intercepted),
        "first_final_pulses_without_A_arrival": names(intercepted.pulses),
        "second_R_without_first_AR": result(n, retry),
        "second_final_pulses_without_first_AR": names(retry.pulses),
        "third_R_without_first_AR": result(n, again),
        "second_R_restored_AR": result(n, second),
        "A_terms_at_R": [units(n, old), units(n, new)],
        "second_R_old_A_term_only": units(n, second.final["R"] - new + old),
    }


def switched(prepared):
    """Try one actual separate use before or just after the first joint."""
    changes = {}
    for h, start in prepared.items():
        for previous in (0, 1):
            baseline = {m: block(13, start, m) for m in MODES}
            for mode in ("U", "V"):
                real = baseline[mode]
                for m, untouched in baseline.items():
                    altered = block(13, real.after, m)
                    if ("R" in altered.pulses) == ("R" in untouched.pulses):
                        continue
                    key = (previous, h, mode, m)
                    pair = names(real.pulses)
                    removed = without_event(real.after, pair)
                    assert block(13, start, mode, prevent=pair[0]).after == removed
                    undone = block(13, removed, m)
                    assert untouched.senders == altered.senders == undone.senders
                    assert result(13, untouched) == result(13, undone)
                    changes[key] = (pair, result(13, untouched), result(13, altered),
                                    result(13, undone))
            start = baseline["UV"].after
    assert changes == {(1, "10", "U", "UV"): ("BR", -2, 3, -2),
                       (1, "11", "V", "U"): ("AR", 6, -3, 6)}
    return {f"{h} after {k} joint, insert {a}, read {b}": data
            for (k, h, a, b), data in changes.items()}


def study(n):
    duration, prepared = prepare(n)
    rounds = 3 if n == 5 else 20
    rows = [[] for _ in range(rounds)]
    earlier, reception = {}, {}
    for h, start in prepared.items():
        x, y = map(int, h)
        boundary = start
        for t, table in enumerate(rows, 1):
            copies, row = probes(n, boundary)
            table.append(row)
            joint = copies[-1]
            if n == 13 or t < 3:
                assert [int(v > 0) for v in row[:4]] == [0, x, y, (x | y) if t == 1 else y]
                assert row[4] == 0
                mid = "U" + "A"*x + "B"*y if n == 5 else "14" + "aA"[x] + "bB"[y] + "C"
                assert joint.senders == frozenset(mid)
            if t == 1:
                first = joint
                assert first.pulses == frozenset("A"*x + "R"*(x | y))
            if t == 2 and x:
                earlier[h] = earlier_controls(n, h, start, first, joint)
            if n == 13:
                assert joint.final["A"] == x * (1 - Q(2*t, 3) + Q(int(t > 1), 3))
                assert joint.final["B"] == -Q(2*t*y, 3)
                if t == 1:
                    later = certify_tail(joint.after, x, y)
                    for before, after in zip(copies, later, strict=True):
                        assert before.senders == after.senders
                        for i, d in before.middle.items():
                            change = Q(x * len(before.cue), 12) if i == "A" else 0
                            assert after.middle[i] == d + change
                    complements = set("ab") & joint.senders
                    reception[h+" omit active a,b"] = [
                        result(n, block(n, b, intercept=complements)) for b in (start, joint.after)]
            if n == 5 and t == 3:
                if h == "10":
                    assert boundary[frozenset("UV")] + 1 == 3
                    assert 1 + sum(k for g, k in boundary.items() if "U" in g) == 12
                    assert joint.middle["U"] == 0 and joint.senders == frozenset("A")
                if h == "01":
                    assert joint.middle["B"] == 0 and joint.senders == frozenset("U")
            boundary = joint.after

        def received(**edit):
            return [result(n, block(n, b, **edit)) for b in (start, first.after)]

        if h == "11":
            reception["11 omit B"] = received(intercept="B")
            assert reception["11 omit B"] == ([2, 0] if n == 5 else [4, -4])
        if h == "10":
            reception["10 add B"] = received(supply="B")
            if n == 5:
                reception["10 omit U"] = received(intercept="U")
                assert first.senders == frozenset("UA")
                earlier[h]["second_R_without_first_UA"] = result(
                    n, block(n, without_event(first.after, "UA")))
                assert earlier[h]["second_R_without_first_UA"] == 0
            else:
                reception["10 omit C"] = received(intercept="C")
                assert reception["10 omit C"] == [16, 8]
                assert reception["10 add B"] == [42, 36]
    assert [r[3] for r in rows[0]] == ([-5, 6, 2, 13] if n == 5 else [-19, 17, 5, 41])
    expected = ([[0, 0, 4, 4], [-5, 6, -4, 8], [-5, 6, 0, 12]] if n == 5 else
                [[-9, -9, 6, 6], [-20, 16, -16, 20], [-19, 17, -2, 34]])
    assert [[r[i] for r in rows[1]] for i in (1, 2, 3)] == expected
    data = {"drive_multiplier": n-1, "preparation_contacts": duration,
            "joint_blocks": rounds, "first": rows[0], "second": rows[1],
            "R_edits_first_second": reception, "earlier_edits": earlier}
    if n == 5:
        data["third"] = rows[2]
    else:
        assert all(row == rows[1] for row in rows[2:])
        data["changes_after_real_separate_use"] = switched(prepared)
    return data


if __name__ == "__main__":
    print(json.dumps({
        "rows": HISTORIES,
        "columns": ["R_neither", "R_U", "R_V", "R_joint", "mixed_difference"],
        "changes_columns": ["isolated_final_pair", "untouched_R", "changed_R", "undo_pair_R"],
        "five": study(5),
        "thirteen": study(13),
    }, indent=2))

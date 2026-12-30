"""Finite replay of continuing-proposal.md and continuing-controls.md.

Use the earlier direct Fraction field. Each picture probe starts a separate
continuation. Interceptions take place after the sender frame has written.
All schedules, forks, comparison domains and tests are the examiner's.
"""

from fractions import Fraction as F
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from visual_reference import CUES, misses, prepare, repair, start


PICTURES = ("12", "15", "13")
COUNTS = (*range(19), 24, 30, 60)
G = "235678j"


def profile(field, picture, expected, cache):
    # The forced picture overwrites the previous pulses and never writes o.
    key = picture, tuple(field.row["o"].items())
    if key not in cache:
        cache[key] = misses(field, picture)
    assert (not cache[key]) == expected, (picture, expected, cache[key], key)


def exercise(field, pair="", *, omit=False):
    field.force("13")
    source = field.frame(pair, "2o")
    sent = field.fork()
    cut_2 = sent.fork().frame(middle="4j", cut="24")
    cut_o = sent.fork().frame(middle="4j", cut="oj")
    normal = field.frame(middle="4j", omit="4j" if omit else "")
    assert cut_2["j"] == normal["j"] and cut_o["4"] == normal["4"]
    assert sent.frame(middle="4j") == normal
    assert sent.last == field.last
    if not omit:
        assert sent.row == field.row
    return source, normal, cut_2, cut_o


def repair_tests(origin, picture, k, cache):
    c = picture == "13"
    field = origin.fork()
    low = (k + 1) // 2
    endpoints = {0, low - 1, low, 5 * k, 5 * k + 1}
    for r in range(5 * k + 2):
        if r in endpoints:
            profile(field, picture, not c or low <= r <= 5 * k, cache)
            if c:
                assert 6 * field.probe("15", "o") == k - 2 * r
                assert 6 * field.probe("12", "o") == r - 5 * k
        if r != 5 * k + 1:
            field.force("13")
            field.frame("58", "o")
            assert field.last == set("58o" if c else "58")

    if not k:
        return
    field = origin.fork()
    for t in range(1, k + 2):
        field.force("2")
        field.frame("h", "o")
        assert field.last == set("h" if c else "ho")
        field.force("o369", 3)
        field.force("o58", 2)
        profile(field, picture, not c or t == k, cache)
        if c:
            assert 6 * field.probe("15", "o") == k - t
            assert 6 * field.probe("12", "o") == 5 * (t - k)


def old_repair(origin, skipped, k, cache):
    # Two C histories made with or without *all* the earlier 4j increments.
    ordinary = origin.fork()
    omitted = skipped.fork()
    for branch in (ordinary, omitted):
        repair(branch, k, 2)
        profile(branch, "13", True, cache)
    restored = omitted.fork()
    restored.row["4"]["j"] += k
    restored.row["j"]["4"] += k
    assert restored.row == ordinary.row and restored.last == ordinary.last
    intact = exercise(ordinary)
    absent = exercise(omitted)
    assert intact == exercise(restored)
    assert ordinary.last == omitted.last == set("4j")
    assert intact[0] == absent[0]
    assert 12 * intact[3]["j"] == k - 15
    assert 12 * absent[3]["j"] == -15


def tail(field, pair, check=None):
    r = 0
    if check:
        check(r, 0)
    if not pair:
        for r in (1, 2):
            field.force("13")
            field.frame("58", "o")
            if check:
                check(r, 0)
    for g in (1, 2):
        field.force(G)
        if check:
            check(r, g)


def fresh_write(before, after, k, pair):
    # Two actual continuations, with the same pulses and intervening frames.
    skipped = before.fork()
    exercise(skipped, pair, omit=True)
    assert skipped.last == set("4j")
    tail(skipped, pair)
    restored = skipped.fork()
    restored.row["4"]["j"] += 1
    restored.row["j"]["4"] += 1
    assert restored.row == after.row and restored.last == after.last
    baseline = exercise(after.fork(), pair)
    assert exercise(restored, pair) == baseline
    altered = exercise(skipped, pair)
    assert altered[0] == baseline[0]
    assert baseline[1]["j"] - altered[1]["j"] == (F(1, 3) if pair else F(1, 6))
    assert ("j" in skipped.last) == (not pair or k > 0)


def schedule(origin, picture, k, cache, pair="", extra=""):
    field = origin.fork()
    c = picture == "13"
    if pair:
        for contact in ("45", "46", extra):
            field.force(contact)
    # The original 68 control includes j's extra partner in the sender cue.
    # If j starts silent, the two G frames make its next drive even lower.
    mismatch = (pair, extra) == ("68", "j6")
    trace = []
    cuts = []
    for t in range(k + 13):
        if not pair:
            full = 3 * t >= k
        elif pair == "58":
            full = t >= k
        else:
            full = k + t == 0
            if c:
                assert 6 * field.probe("15", "o") == k + t
        profile(field, picture, not c or full, cache)
        before = field.fork()
        readings = exercise(field, pair)
        trace.append(readings)
        source, normal, cut_2, cut_o = readings
        assert source["2"] == {
            "12": F(-7, 15), "15": F(11, 30) + (F(t, 6) if pair else 0),
            "13": F(8, 15) + F(k + t, 6),
        }[picture]
        assert source["o"] == (F(2 + k + t + (0 if pair else 2 * t), 6) if c else 0)
        assert ("4" in field.last) == (picture != "12")
        joint = c and (not mismatch or k >= 3)
        assert ("j" in field.last) == joint
        if picture == "12":
            assert normal["4"] == (F(-3, 10) if pair else 0)
        elif picture == "15":
            assert normal["4"] == (F(1, 20) if pair else F(11, 60))
            assert cut_2["4"] == (F(-3, 10) if pair else 0)
        if not c and pair:
            d = F(-7 - t, 3) if picture == "12" else F(-7 - t, 2)
            assert normal["j"] == d - mismatch

        if c:
            writes = t if joint else 0
            if pair:
                expected = F(1 + k + writes - t, 3) - mismatch
                blocked = F(k - 14 + writes - 2 * t, 4) - mismatch
            else:
                expected = F(30 + 2 * k + 2 * t, 12)
                blocked = F(k - 15 - t, 12)
            assert normal["j"] == expected and cut_o["j"] == blocked
        # The sender write changes o before the recipient frame. The latter
        # leaves o unchanged, so its profile also checks the sender stage.
        # Conversely the sender write does not touch j. The cut tested at
        # the boundary still applies until the recipient write.
        stages = [cut_o["j"]]

        def check_stage(r, g):
            if pair:
                complete = pair == "58" and t + 1 >= k
            else:
                complete = 3 * t + 2 * r >= k + 1
            profile(field, picture, not c or complete, cache)
            if c:
                probe = field.fork()
                probe.force("13")
                probe.frame(pair, "2o")
                drive = probe.frame(middle="4j", cut="oj")["j"]
                assert drive == blocked + F(joint - g, 4 if pair else 12)
                stages.append(drive)

        tail(field, pair, check_stage)
        cuts.append(max(stages))
        if c and pair != "68":
            fresh_write(before, field, k, pair)
    return trace, cuts


def main():
    assert len(set(CUES)) == 27
    prepared = prepare()
    cache = {}
    # First silence is indexed by the number of completed blocks, in COUNTS order.
    result = {"prior_K": COUNTS, "j6_initial_58_68": {},
              "C_first_silent_cut": {}, "C_first_silent_cut_through_block": {}}
    for picture in PICTURES:
        field = start(prepared, picture)
        skipped = field.fork()
        for k in range(max(COUNTS) + 1):
            if k in COUNTS:
                repair_tests(field, picture, k, cache)
                ordinary = schedule(field, picture, k, cache)
                h = schedule(field, picture, k, cache, "58", "j6")
                failed = schedule(field, picture, k, cache, "68", "j6")
                assert schedule(field, picture, k, cache, "58", "j7") == h
                assert schedule(field, picture, k, cache, "68", "j7") == h
                if k == 0:
                    result["j6_initial_58_68"][picture] = [
                        str(trace[0][1]["j"]) for trace, _ in (h, failed)]
                if picture == "13":
                    if k in (15, 16, 30):
                        old_repair(field, skipped, k, cache)
                    for name, (trace, cuts) in (("K_RR_GG", ordinary), ("H", h)):
                        for key, drives in (("C_first_silent_cut", [row[3]["j"] for row in trace]),
                                            ("C_first_silent_cut_through_block", cuts)):
                            t = next(i for i, d in enumerate(drives) if d <= 0)
                            assert max(drives[t:]) <= 0
                            result[key].setdefault(name, []).append(t)
            if k < max(COUNTS):
                exercise(field)
                if picture == "13":
                    exercise(skipped, omit=True)
    result["distinct_picture_and_outlet_rows"] = len(cache)
    return result


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, separators=(",", ":")))

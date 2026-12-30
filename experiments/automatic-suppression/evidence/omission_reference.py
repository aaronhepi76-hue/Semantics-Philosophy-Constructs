"""Independent omission checks for agenda/automatic-suppression at 9de702f.

Use the prepared loads in agenda/representation/comparison.md. Store only
60 times the contribution of each neighbour to an intermediate response.
After the first full response only sites 2, o, 4 and j can be intermediate.
Each forced picture or W overwrites the previous pulses. A later copy with
the same four rows therefore suffices here, without implying identical fields.
"""

from itertools import combinations
import json
from typing import NamedTuple


SITES = "123456789hjlo"
G = "235678j"
W = "134h"
PICTURES = [x + y for x, y in combinations(SITES[:9], 2) if (int(x) - int(y)) % 3]
LR = {p for p in PICTURES if set(p).isdisjoint("258")}
assert (len(PICTURES), len(LR)) == (27, 9)


def load60(x, y):
    if "o" in (x, y):
        return 60 if "h" in (x, y) else 0
    if x.isdigit() and y.isdigit():
        return 288 if (int(x) - int(y)) % 3 == 0 else 224
    return 300 if x.isdigit() or y.isdigit() else 0


def prepared(x):
    loads = {y: load60(x, y) for y in SITES if y != x}
    mean, remainder = divmod(sum(loads.values()), 12)
    assert not remainder
    return {y: mean - value for y, value in loads.items()}


def change(rows, group, sign=1):
    """Return new margins. One unit shared raises the mean by 5 sixtieths."""
    if len(group) < 2:
        return rows
    share, remainder = divmod(60, len(group) - 1)
    assert not remainder and len(set(group)) == len(group)
    result = rows.copy()
    for x in group:
        if x in rows:
            result[x] = {y: value + sign * (5 - (share if y in group else 0))
                         for y, value in rows[x].items()}
    return result


def drive(rows, site, arrivals):
    return sum(rows[site][x] for x in arrivals if x != site)


def j12(rows, arrivals):
    value, remainder = divmod(drive(rows, "j", arrivals), 5)
    assert not remainder
    return value


def firing(rows, sites, arrivals):
    return "".join(x for x in sites if drive(rows, x, arrivals) > 0)


class Use(NamedTuple):
    d2: int
    do: int
    senders: str
    before: dict
    receivers: str
    after: dict


def use(rows, picture="13", high="58", omit=()):
    cue = change(rows, picture)
    if "cue" in omit:
        cue = change(cue, picture, -1)  # Leave the picture pulses in place.
    senders = "".join(sorted(high + firing(cue, "2o", picture)))
    before = change(cue, senders)
    if "senders" in omit:
        before = change(before, senders, -1)
    receivers = firing(before, "4j", senders)
    return Use(drive(cue, "2", picture), drive(cue, "o", picture),
               senders, before, receivers, change(before, receivers))


def start(picture, k):
    rows = change({x: prepared(x) for x in SITES}, picture)
    first = firing(rows, SITES, picture)
    assert first == {"15": "369o", "13": "258o"}[picture]
    rows = change({x: rows[x] for x in "2o4j"}, first)
    for _ in range(k):
        rows = use(rows, high="").after
    for group in ("45", "46", "6j"):
        rows = change(rows, group)
    return rows


def two_g(rows):
    return change(change(rows, G), G)


def b_omissions():
    rows = start("15", 0)
    for _ in range(3):
        rows = two_g(use(rows).after)
    cases = {}
    first = use(rows, "12")
    assert first.d2 == 1
    first_dj = [j12(first.before, a) for a in ("258o", "58o")]
    assert first_dj == [-8, 12]
    assert firing(first.before, "4j", "58o") == "4j"
    for omit in ((), ("cue",), ("senders",), ("cue", "senders")):
        previous = use(rows, "12", omit=omit)
        assert (previous.senders, previous.receivers) == ("258o", "4")
        restored = previous.after
        if "cue" in omit:
            restored = change(restored, "12")
        if "senders" in omit:
            restored = change(restored, previous.senders)
        assert restored == first.after
        pair = []
        for state in (previous.after, two_g(previous.after)):
            again = use(state, "12")
            assert again.senders == ("258o" if "cue" in omit else "58o")
            assert again.receivers == ("4" if "cue" in omit else "4j")
            for a, expected in (("258o", "4"), ("58o", "4j")):
                assert firing(again.before, "4j", a) == expected
            before = use(state).do
            after = use(again.after).do
            assert (before, after) == ((0, 10) if "senders" in omit else (10, 20))
            pair.append(again.d2)
        cases["+".join(omit) or "neither"] = pair
    assert cases == {"neither": [-49, -39], "cue": [6, 16],
                     "senders": [-54, -44], "cue+senders": [1, 11]}
    return {
        "first_60D2": first.d2,
        "first_12Dj_with_and_without_2": first_dj,
        "second_60D2_immediate_and_two_G_by_omission": cases,
        "60Do_on_13_after_one_and_two_intact": [
            use(first.after).do, use(use(first.after, "12").after).do],
    }


def profile(rows):
    """Read all 27 on copies. Test actual changes as well as the two pulses."""
    wrong = [[], [], []]
    for picture in PICTURES:
        probe = use(rows, picture)
        wrote = probe.after["j"]["4"] - probe.before["j"]["4"] == -55
        answers = ("o" in probe.senders, "j" in probe.receivers, wrote)
        for errors, answer in zip(wrong, answers):
            if answer != (picture in LR):
                errors.append(picture)
    return wrong


def opportunity(rows):
    """W is high. Only j may join high 6 in the following frame."""
    at_w = change(rows, W)
    return j12(at_w, W), change(at_w, "6" + firing(at_w, "j", W))


def finish(rows):
    return two_g(change(rows, "456"))


def first_omission():
    initial = start("13", 0)
    first = use(initial)
    assert first.receivers == "4j"
    early = change(first.after, "4j", -1)
    w, normal = opportunity(first.after)
    w_early, substitute = opportunity(early)
    late = change(normal, "4j", -1)
    assert opportunity(change(early, "4j")) == (w, normal)
    assert change(late, "4j") == normal
    assert change(substitute, "6j", -1) == late
    legacy = [j12(s, "1349") for s in (first.after, early)]
    assert legacy == [-64, -56] and (w, w_early) == (-4, 4)
    result = {"first_12Dj_W_intact_and_early": {"1349": legacy, "134h": [w, w_early]},
              "columns": "t q 12Dj_on_13 receivers 12Dj_on_W j6 j_errors"}
    for label, at_six in (("intact", normal), ("early", substitute), ("late", late)):
        rows = finish(at_six)
        result[label] = samples = []
        for t in range(1, 61):
            trial = use(rows)
            dw, at_six = opportunity(trial.after)
            j6 = at_six["j"]["6"] - trial.after["j"]["6"] == -55
            q = j12(rows, "2")
            dj = j12(trial.before, trial.senders)
            errors = profile(rows)
            assert trial.senders == "258o" and not errors[0]
            assert trial.receivers == ("4" if label == "late" else "4j")
            assert j6 == (label != "intact")
            assert (q, dj, dw) == {
                "intact": (-14 - t, 4, -4 - 4*t),
                "early": (-15, 4*t, 4),
                "late": (-15 - t, 0, 8*t),
            }[label]
            assert errors[1] == errors[2]
            if label == "late":
                # Follow-up to the first replay. Two other LR pictures lose
                # the 2 pulse at t=4 although the scheduled 13 never does.
                passed = sorted(LR.difference(errors[1]))
                assert passed == ([] if t < 4 else ["37", "67"])
                for p in ("37", "67"):
                    assert use(rows, p).d2 == 32 - 10*t
                if t == 4:
                    result["late_LR_passes_from_t4"] = passed
            else:
                assert not errors[1]
            if t in (1, 4, 60):
                samples.append([t, q, dj, trial.receivers, dw, int(j6), len(errors[1])])
            rows = finish(at_six)
    return result


def snapshot(rows):
    probe = use(rows, "12")
    q = j12(rows, "2")
    assert probe.senders == "258" and probe.receivers == ("4j" if q > 0 else "4")
    errors = [p for p in PICTURES if p not in LR] if q > 0 else []
    assert profile(rows) == [[], errors, errors]
    return q, int("j" in probe.receivers)


def one_six(k, force_prefix):
    rows = start("13", k)
    for _ in range(k - 1):
        trial = use(rows)
        dw, rows = opportunity(trial.after)
        assert dw <= 0 and trial.receivers == "4j"
        if force_prefix:
            rows = change(rows, "6j")
        rows = finish(rows)
    trial = use(rows)
    dw, without = opportunity(trial.after)
    assert dw == (-4 - 8*k if force_prefix else -12*k) and trial.receivers == "4j"
    # Put back just the absent increase. Withdrawing it restores all four
    # margins. F is forced, so the preceding pulse at j cannot affect F.
    with_six = change(without, "6j")
    assert change(with_six, "6j", -1) == without
    result = {"12Dj_on_W": dw, "q_after_4j": snapshot(trial.after)[0]}
    assert result["q_after_4j"] == (k - 13 if force_prefix else -12)
    for name, state in (("absent", without), ("inserted", with_six)):
        f = change(state, "456")
        g = change(f, G)
        end = change(g, G)
        assert snapshot(f) == snapshot(state)
        following = use(end)
        assert following.receivers == "4j"
        points = [snapshot(s) for s in (state, g, end, following.after)]
        result[name] = {"q": [q for q, _ in points],
                        "j_on_12": "".join(str(j) for _, j in points)}
        q = result["q_after_4j"] + int(name == "inserted")
        assert result[name]["q"] == [q, q - 1, q - 2, q - 1]
        if force_prefix and k == 13:
            for _ in range(60):
                trial = use(end)
                assert trial.receivers == "4j"
                peak = change(change(trial.after, W), "6j")
                end = finish(peak)
                assert (snapshot(peak)[0], snapshot(end)[0]) == (
                    (0, -2) if name == "absent" else (1, -1))
    return result


def main():
    print(json.dumps({
        "B_t3": b_omissions(),
        "C_k0": first_omission(),
        "C_last_j6": {
            "stages": "after 6, after F and one G, at block end, after next 4j",
            **{f"k{k}_{'forced' if force else 'ordinary'}_prefix": one_six(k, force)
               for k in (13, 15) for force in (False, True)},
        },
    }, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()

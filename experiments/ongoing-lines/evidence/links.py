"""Cases that differ in the past, the service, or one table field."""
from dataclasses import replace
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from contacts import A, B, parse, events_text
from table import OPEN, CONFLICT, begin
from compare import verify, detached
from oracle import placements


def observation(d, records, later, line, expected, alarms=True):
    replies = []
    for word in records:
        state = begin(d, alarms).after(word)
        verify(word, d)
        for size in range(1, len(later)+1):
            state = state.take(later[size - 1])
            verify(word + later[:size], d)
        replies.append(state.answer(line))
    assert tuple(replies) == expected, (d, records, later, line, replies)
    return dict(then=events_text(later), on=line, replies=replies)


def selective(d, field, first, second, continuation, line, expected, unaffected, control_line):
    words = tuple(map(parse, (first, second)))
    pair = [begin(d).after(w) for w in words]
    a, b = pair

    def alter(target, donor):
        if field == "K":
            return replace(target, K=donor.K)
        assert len(target.lines) == len(donor.lines) == 1
        (w, bit, entries), = target.lines
        (_, other_bit, other_entries), = donor.lines
        if field == "last":
            return replace(target, lines=((w, other_bit, entries),))
        assert field == "reserve"
        changed = tuple((p, dict(other_entries)["P"] if p == "P" else s) for p, s in entries)
        return replace(target, lines=((w, bit, changed),))

    assert a != b and alter(a, b) == b and alter(b, a) == a
    later, control = parse(continuation), parse(unaffected)
    changed = observation(d, words, later, line, expected)
    restored = []
    for start, variant in ((a, b), (b, a)):
        modified = alter(start, variant)
        restored_state = alter(modified, start)
        assert restored_state == start
        answers = [s.after(later).answer(line) for s in (start, modified, restored_state)]
        assert answers[0] == answers[2] != answers[1]
        restored.append(answers)
    checks = [state.after(control).answer(control_line) for state in pair]
    assert checks[0] == checks[1] != CONFLICT
    observation(d, words, control, control_line, tuple(checks))
    return dict(d=d, field=field, inputs=[first, second], tables=[s.fields() for s in pair],
                change=changed, switch_and_restore=restored,
                control=unaffected, control_line=control_line, unchanged=checks[0])


P = ("fixed", "P")
Q = ("fixed", "Q")
R = ("fixed", "R")


def snapshots():
    cut = [begin(1).after(word) for word in (A, B)]
    valid = {("P", "Q"): 0, ("Q", "P"): 0}
    assert placements(A, 1) == placements(B, 1) == valid
    assert all(x.answer(i) == OPEN for x in cut for i in ("X", "Y"))
    assert cut[0] != cut[1]
    ordinary = parse("P X1")
    contrast = observation(1, (A, B), ordinary, "X", (OPEN, P))
    assert observation(1, (A, B), ordinary, "X", (OPEN, P), False) == contrast
    swapped = [detached(item).after(ordinary).answer("X") for item in (cut[1], cut[0], cut[1])]
    assert swapped == [P, OPEN, P]
    extended = parse("P P X1 X0")
    forced = observation(1, (A, B), extended, "X", (P, P))
    observation(1, (A, B), extended, "Y", (Q, Q))
    endings = (A + extended, B + extended)
    truthful = [begin(1, False).after(w) for w in endings]
    warning = [begin(1, True).after(w) for w in endings]
    assert truthful[0] == truthful[1] and warning[0] != warning[1]
    extra = observation(1, endings, parse("X1"), "X", (P, CONFLICT))
    return dict(inputs=list(map(events_text, (A, B))), joint="PQ or QP, both spent",
                tables=[x.fields() for x in cut], contrast=contrast,
                swap_and_restore=swapped, forced=forced, shared=truthful[0].fields(),
                retain_to_detect_conflict=[s.fields() for s in warning], extra=extra)


def omitted_fields():
    words = tuple(map(parse, ("W0 P W1", "W0 P W1 P")))
    a, b = [begin().after(w) for w in words]
    assert (a.K, b.K) == (0, 1)
    truth = [begin(0, False).after(w) for w in words]
    assert truth[0] == truth[1]
    alert = observation(0, words, parse("W0"), "W", (CONFLICT, P))
    related = observation(0, words, parse("Y0 Q Y1"), "Y", (Q, Q), False)
    assert truth[1].after(parse("W0")).answer("W") == P
    raw = tuple(map(parse, ("W0 P P W1 W0", "W0 P P P P W1 W0 W1 W0")))
    assert begin(1).after(raw[0]) == begin(1).after(raw[1])
    for w in raw:
        assert verify(w, 1)
    return dict(alarm_tables=[a.fields(), b.fields()], shared=truth[0].fields(),
                incompatible_one_side=alert, unaffected=related,
                equal_despite_counts=list(map(events_text, raw)))


def another():
    earlier = tuple(map(parse, ("X0 Y0 P Q Y1 X1", "X0 Y0 P Y1 Q X1")))
    original = [placements(w, 1) for w in earlier]
    assert [len(t) for t in original] == [6, 5]
    assert set(original[0]) - set(original[1]) == {(None, "Q")}
    changed = observation(1, earlier, parse("Q Y0 Q Y1"), "X", (OPEN, P), False)
    challenge = tuple(map(parse, ("W0 P W1 P X0", "W0 P W1 X1")))
    sharp = observation(0, challenge, parse("W0"), "W", (P, CONFLICT))
    legal = observation(0, challenge, parse("Q X1"), "X", (Q, OPEN), False)
    free = tuple(map(parse, ("W0 P W1 Q Q R", "W0 P W1 Q R R")))
    added = observation(0, free, parse("X0 X1 X0"), "X", (Q, R), False)
    for d, word in [(0, "P Q W0 W1"), (1, "W0 W1 P W0")]:
        assert verify(parse(word), d)
    assert begin(0).after(parse("P Q W0 W1")).K == -1
    assert begin(1).after(parse("W0 W1 P W0")).answer("W") == P
    return dict(old_joint=[6, 5], lost="X elsewhere and Y at Q",
                inputs=list(map(events_text, earlier)), new=changed,
                challenge=list(map(events_text, challenge)), alarm=sharp, truthful=legal,
                free=list(map(events_text, free)), further=added)


def main():
    measured = [
        selective(1, "reserve", "W0 W1 P", "W0 P W1", "Y0 Y1", "Y",
                  (P, OPEN), "W0", "W"),
        selective(1, "K", "X0 Y0 P Q X1 Y1 P Q X0 Y0", "X0 Y1 X1 P Q X0 Y0",
                  "Z0 R Z1", "Z", (OPEN, R), "Z0 R Z1", "X"),
        selective(1, "last", "W0 P P W1 W0", "W1 P P W0 W1", "W1 Z0 R Z1", "Z",
                  (R, OPEN), "W1 Z0 R Z1", "W"),
        selective(0, "last", "W0 P W1", "W1 P W0", "W0", "W",
                  (CONFLICT, P), "Y0 Q Y1", "Y")]
    print(json.dumps(dict(same_joint=snapshots(), omitted=omitted_fields(),
                          one_field=measured, others=another()), indent=2))


if __name__ == "__main__":
    main()

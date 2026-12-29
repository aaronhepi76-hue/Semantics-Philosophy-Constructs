"""Interventions at use. Detached tables are the only paths to the receiver."""
from dataclasses import replace
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from compare import detach, parse, test
from receiver import start, direction, OPEN, CONFLICT
from choices import solve

P, Q = ("fixed", "P"), ("fixed", "Q")
X, Z = ("A", "X"), ("B", "Z")
ALLOCATION = ("X0 Y1 P Q X1 Y0 X0 Y0", "X1 Y0 P Q X0 Y1 X0 Y0")
COMMON = ("X0 P P Q X1", "P X0 P Q X1")
FIRST = ("X0 P", "P X0")
PAST = ("X0 Y1 X1 Y1 P Q", "X1 Y0 X1 Y1 P Q")


def read(terminal, *keys):
    possible = terminal.possibilities()
    if getattr(terminal, "kind", "") in ("free", "common"):
        rows = terminal.rows()
        assert rows is not None
        assert solve(rows, terminal.d, terminal.kind == "common") == possible
    return tuple(direction(possible, key) for key in keys)


def substitute(state, other, allocation):
    assert state.totals == other.totals
    parts = dict(state.parts)
    a, b = parts["A"], dict(other.parts)["A"]
    assert a.table == b.table
    if allocation:
        assert a.changes != b.changes
        assert sum(dict(a.changes).values()) == sum(dict(b.changes).values())
        parts["A"] = replace(a, changes=b.changes)
    else:
        assert a.flags ^ b.flags == {("X", "P")}
        parts["A"] = replace(a, flags=a.flags ^ {("X", "P")})
    variant = replace(state, parts=tuple(sorted(parts.items())))
    assert variant == other
    return detach(variant)


def exchange(d, kind, pair, partner, after, target, control, answers, stable, allocation=False):
    base = start(d, kind)

    def formed(word):
        record = detach(base.after(parse(word)))
        if not partner:
            return record
        # The parts run separately until combination.
        other = detach(base.after(parse(partner)))
        return detach(record.combine(other))

    def use(state):
        if kind.startswith("install-"):
            state = state.install()
        return read(state.after(parse(after)), target, control)

    states = tuple(map(formed, pair))
    actual = []
    for i in (0, 1):
        old, donor = states[i], states[1-i]
        variant = substitute(old, donor, allocation)
        reset = substitute(variant, old, allocation)
        replies = tuple(map(use, (old, variant, reset)))
        assert replies == ((answers[i], stable), (answers[1-i], stable), (answers[i], stable))
        actual.append(replies)
    old_parts = [dict(s.parts)["A"] for s in states]
    return dict(d=d, law=kind, earlier_part=pair, partner=partner, further=after,
                control=control, target=target, common_table=old_parts[0].table.fields(),
                counts=[part.changes for part in old_parts],
                flags=[sorted(part.flags) for part in old_parts],
                target_and_control_before_intervention_after_restoration=actual)


def crossed():
    return [
        exchange(1, "free", ALLOCATION, "Z0 P Z1 Z0 Q", "", X, Z, (P, Q), P, True),
        exchange(0, "common", COMMON, "Z1 P Z0 P Q", "", X, Z, (Q, OPEN), P),
        # Z here is the newly installed Y in the argument, avoiding a name
        # collision in our short notation for the original part.
        exchange(0, "install-common", FIRST, "", "Z0 P X1 Q Z1", Z, X, (Q, OPEN), P),
    ]


def merge(a, b):
    """One interleaving for the physical examiner, preserving local orders."""
    words = [iter(parse(w)) for w in (a, b)]
    history = []
    while True:
        controls = []
        for stream in words:
            for e in stream:
                if e[0] == "move":
                    controls.append(e)
                    break
                history.append(e)
        if not controls:
            return tuple(history)
        assert len(controls) == 2 and controls[0] == controls[1]
        history.append(controls[0])


def controls():
    result = []
    for d, pair, partner, kind, answers in (
            (1, ALLOCATION, "Z0 P Z1 Z0 Q", "free", (P, Q)),
            (1, ALLOCATION, "Z0 P Z1 Z0 Q", "disjoint", (CONFLICT, CONFLICT)),
            (0, COMMON, "Z1 P Z0 P Q", "common", (Q, OPEN)),
            (0, COMMON, "Z1 P Z0 P Q", "free", (OPEN, OPEN)),
            (0, COMMON, "Z1 P Z0 P Q", "disjoint", (Q, Q))):
        for word, expected in zip(pair, answers):
            events = merge(word, partner)
            possible = test(events, d, kind)
            a, b = (detach(start(d, kind).after(parse(w))) for w in (word, partner))
            assert a.combine(b) == b.combine(a) == start(d, kind).after(events)
            assert direction(possible, X) == expected
        result.append(dict(d=d, law=kind, partner=partner, X=answers))
    return result


def access():
    records = []
    for d, pair, after, kind, silent, new in (
            (1, PAST, "Z0 Z1 Z0 P X0 X1 Q Y0 Y1", "common", (P, Q), (CONFLICT, CONFLICT)),
            (1, PAST, "Z0 Z1 Z0 P X0 X1 Q Y0 Y1", "free", (P, Q), (CONFLICT, CONFLICT)),
            (0, FIRST, "Z0 P X1 Q Z1", "common", (OPEN, OPEN), (Q, OPEN)),
            (0, FIRST, "Z0 P X1 Q Z1", "free", (OPEN, OPEN), (OPEN, OPEN)),
            (0, ("X0 P",), "Z0 Z1", "common", (P,), (CONFLICT,)),
            (0, ("P X0",), "Q Z0 Z1", "common", (OPEN,), (Q,))):
        packets = []
        for word, a, b in zip(pair, silent, new):
            left, right = map(parse, (word, after))
            fresh = "install-" + kind
            packet = detach(start(d, fresh).after(left))
            packets.append(packet)
            older = test(left + right, d, kind, len(left))
            installed = test(left + right, d, fresh, len(left))
            assert direction(older, Z) == a
            assert direction(installed, Z) == b
            if pair == FIRST:
                assert direction(older, X) == direction(installed, X) == P
            if after == "Q Z0 Z1":
                assert direction(older, X) == direction(installed, X) == OPEN
        if pair == PAST:
            assert packets[0] == packets[1]
        records.append(dict(d=d, earlier=pair, further=after, polarity=kind,
                            silent_Z=silent, installed_Z=new))
    return records


def same_lists():
    words = tuple(map(parse, ("X0 Z0", "X0 Z1")))
    later = parse("P X1 Z0")
    same = [test(w, 0, "common") for w in words]
    assert same[0] == same[1] == {X: {None}, Z: {None}}
    results = [test(w + later, 0, "common", len(w)) for w in words]
    assert results[0] == {X: {"P"}, Z: {"P", None}} and results[1] is None
    return dict(earlier=words, later=later, early=[OPEN, OPEN],
                after=[tuple(direction(r, k) for k in (X, Z)) for r in results])


if __name__ == "__main__":
    print(json.dumps(dict(changes_at_use=crossed(), controls=controls(), access=access(),
                          possible_links_only=same_lists()),
                     indent=2, sort_keys=True))

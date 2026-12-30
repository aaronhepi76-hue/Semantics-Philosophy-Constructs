"""Noncyclic tests of two motions and a missing reading.

Registered at 65dab2e with controls at fd73623 and 543003d. No source path
is supplied. All velocities with components -1,0,1 are offered.
"""
from dataclasses import replace
from itertools import combinations, product
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from camera import S, U, R, V, advance, frame, prepare, rectangle

Q, A, P, H, Z = (0, 0), (-1, 0), (0, 1), (1, 1), (2, 1)
ALL = tuple(combinations(V, 2))
M = {(x, y) for y, cols in enumerate(((0,), (-2, -1, 0, 1), (-1, 0, 1),
                                       (0, 1, 2), (1, 2)), start=-1) for x in cols}
PAIRS = {(S, R), (R, R), (S, U)}
UP, RIGHT = (0, -3), (3, 0)


def rotate(p, n=0):
    x, y = p
    if n >= 4:
        x = -x
    for _ in range(n % 4):
        x, y = -y, x
    return x, y


def camera(film, width=6, sym=0, edge=False, control=0, measured=False):
    assert film in ("A", "B")
    region = rectangle(-width, 6, -5, 6)
    first = M - ({Q, H} if film == "A" else {Q})
    pictures = [first, set(M), M | {Z}]
    if edge:
        for pts in pictures:
            pts.update({(-width, -1), (-width, 0)})
        pictures[2].add((-width, -2))
    if control & 1:
        pictures[2].add((-width, 6))
    if control & 2:
        pictures[0].add((6, -5))
    transform = lambda pts: frozenset(rotate(p, sym) for p in pts)
    field = transform(region)
    readings = {}
    for t, bright in enumerate(pictures):
        readings.update(frame(t, field, transform(bright)))
    if measured:
        readings[1, rotate((-width-1, -2), sym)] = False
    return readings, field


def receiver(inputs, sym=0, other=A, contained=False, laws=ALL):
    recordings, field = inputs
    return prepare(recordings, field, 3, (1, rotate(Q, sym)), laws, (1, rotate(other, sym)),
                   (field, 0, 4) if contained else None)


def ordered(contacts):
    return sorted(contacts, key=lambda p: (p[1], p[0]))


def summary(result):
    return dict(viable=len(result.surviving), pairs=sorted(result.pairs),
                can_share=result.share, locations=ordered(result.send(True, 1)))


def central():
    tested = 0
    sample = {}
    for sym, contained, film in product(range(8), (True, False), "AB"):
        inputs = camera(film, sym=sym)
        tx = lambda p: rotate(p, sym)
        machine = receiver(inputs, sym, contained=contained)
        p_view = receiver(inputs, sym, P, contained)
        pre = machine.contact()
        assert pre.surviving == {frozenset((S, tx(v))) for v in (R, U)}
        assert pre.pairs == {(tx(u), tx(v)) for u, v in PAIRS}
        assert p_view.contact().pairs == {(tx(u), tx(v)) for u, v in PAIRS | {(U, U)}}
        expect = {"silent": {UP, RIGHT}, "light": {RIGHT},
                  "dark": {UP} if film == "A" else {UP, RIGHT}}
        for name, landing in expect.items():
            args = {} if name == "silent" else {name: {tx(Z)}}
            result = machine.contact(**args)
            observed = {tx(p) for p in landing}
            expected_pairs = {(tx(u), tx(v)) for u, v in PAIRS if advance(Q, v, 3) in landing}
            assert result.pairs == expected_pairs
            assert result.share == (RIGHT in landing)
            assert result.send(None, 1) == {}
            for payload in (0, 73):
                assert result.send(payload, 1) == dict.fromkeys(observed, payload)
            if sym == 0 and not contained:
                sample[film, name] = summary(result)
            tested += 1
    return dict(tested=tested, samples={f"{f} {n}": v for (f, n), v in sample.items()})


def interventions():
    rows = {}
    sr = frozenset((S, R))
    wire = (R, advance(Q, R, 2))
    for label in ("A", "B", "B without Y(p)"):
        readings, field = camera(label[0])
        if label != label[0]:
            assert readings[2, P]
            readings[2, P] = False
        made = receiver((readings, field))
        assert {c.allowed for c in made.cases} == {sr, frozenset((S, U))}
        pick = lambda state: next(c for c in state.cases if c.allowed == sr)
        forced = Z in pick(made).forced
        assert forced == (label != "B")
        assert (H in pick(made).forced) == (label != "A")
        assert frozenset({H, Z}) not in pick(made).needs

        def flip(state):
            one_bit = frozenset({Z})
            return replace(state, cases=tuple(replace(c, needs=c.needs ^ {one_bit})
                                              if c.allowed == sr else c for c in state.cases))

        changed = flip(made)
        restored = flip(changed)
        assert restored == made
        bright = made.contact(light={Z})
        assert bright == changed.contact(light={Z}) == restored.contact(light={Z})
        assert set(bright.send(39, 1)) == {RIGHT}
        assert made.contact() == changed.contact()

        def rebuilding(_diagnostic_copy):
            # Only this control has the raw input connection at sample time.
            return receiver((readings, field)).contact(dark={Z})

        original = made.contact(dark={Z})
        forced_flip = changed.contact(dark={Z})
        assert original == restored.contact(dark={Z})
        assert original == rebuilding(made) == rebuilding(changed) == rebuilding(restored)
        assert original.share == (not forced) and forced_flip.share == forced
        assert set(original.send(39, 1)) ^ set(forced_flip.send(39, 1)) == {RIGHT}
        assert original.send(39, 1)[UP] == 39 == forced_flip.send(39, 1)[UP]

        # Change only the computed common-motion wire, leaving permission
        # information, mark, velocity cases and the original sample unchanged.
        for result in (original, bright, made.contact(), forced_flip):
            intervened = replace(result, share=not result.share)
            returned = replace(intervened, share=result.share)
            for payload in (0, 39):
                regular = result.send(payload, 1)
                assert regular == result.send(payload, 1, via_shared=wire)
                assert regular == intervened.send(payload, 1)
                different = intervened.send(payload, 1, via_shared=wire)
                assert set(regular) ^ set(different) == {RIGHT}
                assert regular == returned.send(payload, 1, via_shared=wire)
        clamped = replace(original, share=not original.share)
        rows[label] = dict(lit_Xh=readings[0, H], SR_requires_z=forced,
                           dark=summary(original), after_forced_change=summary(forced_flip),
                           generic_at_changed_share=ordered(clamped.send(39, 1)),
                           special_at_changed_share=ordered(clamped.send(39, 1, via_shared=wire)),
                           bright=summary(bright), restored=True,
                           changed_diagnostic_copy_ignored_by_rebuilder=True)
    return rows


def separate(inputs, L, bit):
    # Investigator supplies an independent motion grant on each side.
    # Require paths to remain on their own side, even while out of view.
    readings, field = inputs
    observed = {(t, p): value for (t, p), value in readings.items() if p[0] <= -4}
    visible = {p for p in field if p[0] <= -4}
    region = rectangle(-L-4, -4, -9, 10)
    side = prepare(observed, visible, 3, None, ALL, contained=(region, 0, 4))
    border = (-L+1, -2)
    choice = side.contact(light={border}) if bit else side.contact(dark={border})
    assert choice.surviving
    central = {(t, p): value for (t, p), value in readings.items() if p[0] > -4}
    view = field - visible
    region = rectangle(-3, 10, -9, 10)
    machine = prepare(central, view, 3, (1, Q), ALL, (1, A), (region, 0, 4))
    return machine.contact(dark={Z})


def crossing():
    rows = []
    for L in (6, 7, 13, 31, 50, 101):
        for control in range(4):
            x = camera("B", L, control=control)
            assert receiver(x).contact(dark={Z}).pairs == PAIRS
            if control:
                assert not receiver(x, contained=True).contact().surviving
        b = (-L+1, -2)
        for film in "AB":
            exposed = camera(film, L, edge=True)
            machine = receiver(exposed)
            blank = camera(film, L, edge=True, measured=True)
            assert len(blank[0]) == 1 + len(exposed[0])
            assert not blank[0][1, (-L-1, -2)]
            assert all(blank[0][e] == v for e, v in exposed[0].items())
            assert machine.contact().pairs == PAIRS
            assert machine.contact(dark={Z}).pairs == (PAIRS if film == "B" else {(S, U)})
            for closed in (receiver(blank), receiver(exposed, contained=True)):
                assert closed.contact().pairs == {(S, U)}
                assert closed.contact(dark={Z}).pairs == {(S, U)}
            if film == "A":
                assert not machine.contact(light={b}, dark={Z}).surviving
                continue

            third = receiver(exposed, laws=((S, R, U),))
            results = {}
            for bit in (False, True):
                args = dict(light={b}, dark={Z}) if bit else dict(dark={b, Z})
                result = machine.contact(**args)
                assert result.share == bit
                assert set(result.send(1, 1)) == ({RIGHT} if bit else {UP})
                assert set(third.contact(**args).send(1, 1)) == {RIGHT, UP}
                assert set(separate(exposed, L, bit).send(1, 1)) == {RIGHT, UP}
                results["bright" if bit else "dark"] = summary(result)
            distance = lambda site: abs(b[0]-site[0]) + abs(b[1]-site[1])
            hops = [distance(site) for site in (Q, RIGHT, UP)]
            assert hops == [L+1, L+4, L]
            rows.append(dict(L=L, late_site=b, status=results, distances_q_right_up=hops))
    return dict(checked=rows, both_routes_with_separate_laws_or_three_motions=True,
                at_extra_zero_or_contained=["up"], entrance_departure_controls=4*len(rows))


def limits():
    # New entrants may have no previous in-field location. The old
    # exposures here are completely dark. Unknown space supplies a ray.
    window = rectangle(0, 1, 0, 0)
    readings = frame(-2, window, set()) | frame(-1, window, set())
    entrant = prepare(readings, window, 0, None, [(R,)])
    assert entrant.contact(light={(0, 0)}).surviving
    assert not entrant.contact(light={(1, 0)}).surviving
    assert not entrant.contact(light={(0, 0)}, dark={(0, 0)}).surviving
    no_entry = prepare(readings, window, 0, None, [(R,)], contained=(window, -2, 0))
    assert not no_entry.contact(light={(0, 0)}).surviving
    first = frame(-1, window, {(1, 0)})
    exit_only = prepare(first, window, 0, None, [(R,)])
    assert exit_only.contact(dark=window).surviving
    assert not prepare(first, window, 0, None, [(R,)], contained=(window, -1, 0)).cases
    return dict(late_entry_only=True, departure_prevents_false_conflict=True,
                impossible_bright_and_dark_rejected=True)


if __name__ == "__main__":
    print(json.dumps(dict(core=central(), changing_signals=interventions(),
                          edge=crossing(), empty=limits()), sort_keys=True, indent=2))

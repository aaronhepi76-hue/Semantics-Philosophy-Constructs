"""Independent finite-history check of camera-edges §§1–2 at 543003d.

Count sets of distinct rays meeting a required positive event. Dropping
all other rays preserves every measured contact and contribution at a
lit mark. A time-3 positive can have no earlier sighting. There are at
most nine times the number of positives in candidate rays, even on the
infinite plane. Counts are for these projections only.

Replay with python3 -ISB crossing_reference.py
"""
from itertools import combinations, product
import json


A, Q, P, H, Z = (-1, 0), (0, 0), (0, 1), (1, 1), (2, 1)
S, R, U = (0, 0), (1, 0), (0, -1)
ALL = tuple(product((-1, 0, 1), repeat=2))
NAMES = dict(zip(ALL, ('NW', 'W', 'SW', 'U', 'S', 'D', 'NE', 'R', 'SE')))
MIDDLE = {(x, y) for y, row in enumerate(
    [(0,), (-2, -1, 0, 1), (-1, 0, 1), (0, 1, 2), (1, 2)], -1) for x in row}
IDENTITY = (False, 1, 1)
D4 = tuple(product((False, True), (1, -1), (1, -1)))
LENGTHS = (6, 7, 17, 10**6, 10**18)


def shift(pt, v, steps):
    return pt[0] + steps * v[0], pt[1] + steps * v[1]


def turn(pt, orientation):
    swap, sx, sy = orientation
    x, y = reversed(pt) if swap else pt
    return sx * x, sy * y


def film(start, length, extra):
    first = MIDDLE - {Q}
    last = MIDDLE | {Z}
    if start == 'A':
        first.remove(H)
    elif start == 'B-Yp':
        last.remove(P)
    else:
        assert start == 'B'
    frames = first, MIDDLE.copy(), last
    if 'edge' in extra:
        for frame in frames:
            frame.update({(-length, -1), (-length, 0)})
        last.add((-length, -2))
    if 'enter' in extra:
        last.add((-length, 6))
    if 'leave' in extra:
        first.add((6, -5))
    return frames


def histories(frames, readings, inside, contained, velocities, limit):
    """Include or skip each ray. Prune only provably empty branches."""
    required = {(t, xy) for t, frame in enumerate(frames) for xy in frame}
    required.update(event for event, on in readings.items() if on)
    bit = {event: 1 << i for i, event in enumerate(sorted(required))}
    by_speed = {}
    for v in velocities:
        origins = {shift(xy, v, -t) for t, xy in required}
        rays = []
        for origin in sorted(origins):
            path = tuple(shift(origin, v, t) for t in range(5))
            if contained and not all(map(inside, path)):
                continue
            if any(inside(pt) and pt not in frames[t] for t, pt in enumerate(path[:3])):
                continue
            if any(not on and path[t] == pt for (t, pt), on in readings.items()):
                continue
            hits = sum(bit.get(event, 0) for event in enumerate(path))
            rays.append((hits, (v, path)))
        by_speed[v] = rays

    # Give each active velocity a bit to require its actual use. This
    # includes singleton and empty supports and avoids double counting.
    for n in range(limit + 1):
        for support in combinations(velocities, n):
            options = [(hits | (1 << (len(bit) + i)), ray)
                       for i, v in enumerate(support) for hits, ray in by_speed[v]]
            possible = [0] * (len(options) + 1)
            for i in range(len(options) - 1, -1, -1):
                possible[i] = possible[i + 1] | options[i][0]

            def visit(i, missing, scene):
                if missing & ~possible[i]:
                    return
                if i == len(options):
                    yield scene
                    return
                hits, ray = options[i]
                yield from visit(i + 1, missing, scene)
                yield from visit(i + 1, missing & ~hits, scene + (ray,))

            yield from visit(0, (1 << (len(bit) + n)) - 1, ())


def run(start, z=None, *, length=6, extra=(), b=None, zero=False,
        contained=False, relaxed=False, orientation=IDENTITY, examples=False,
        central=None):
    def f(xy):
        return turn(xy, orientation)

    inverse = {f(v): v for v in ALL}
    corners = [f(pt) for pt in product((-length, 6), (-5, 6))]
    xs, ys = zip(*corners)
    left, right, top, bottom = min(xs), max(xs), min(ys), max(ys)

    def inside(pt):
        return left <= pt[0] <= right and top <= pt[1] <= bottom

    frames = tuple(set(map(f, fr)) for fr in film(start, length, extra))
    if central is not None:
        assert orientation == IDENTITY
        base = film(start, length, ())
    readings = {}
    if zero:
        readings[1, f((-length-1, -2))] = False
    if z is not None:
        readings[3, f(Z)] = z
    if b is not None:
        readings[3, f((1-length, -2))] = b
    speeds = tuple(map(f, (S, R, U))) if relaxed else ALL
    counts, witnesses = {}, {}
    aq, pq, landings = set(), set(), set()
    for scene in histories(frames, readings, inside, contained, speeds, 3 if relaxed else 2):
        # Replay each complete photograph and sample from the chosen paths.
        for t, fr in enumerate(frames):
            assert {path[t] for _, path in scene if inside(path[t])} == fr
        for (t, pt), on in readings.items():
            assert any(path[t] == pt for _, path in scene) == on

        def at(t, pos):
            return {NAMES[inverse[v]] for v, path in scene if path[t] == f(pos)}

        active = {NAMES[inverse[v]] for v, _ in scene}
        assert active <= {'S', 'R', 'U'} and 'S' in active
        case = ''.join(v for v in 'SRU' if v in active)
        counts[case] = counts.get(case, 0) + 1
        if central is not None:
            # Preserve the whole set of rays meeting the original film.
            local = frozenset((v, path[0]) for v, path in scene
                              if any(path[t] in fr for t, fr in enumerate(base)))
            central.setdefault(case, set()).add(local)
        left_motions, middle_motions, source = at(1, A), at(1, P), at(1, Q)
        aq.update(v + w for v, w in product(left_motions, source))
        pq.update(v + w for v, w in product(middle_motions, source))
        for v, path in scene:
            if path[1] == f(Q):
                landing = shift(Q, inverse[v], 3)
                assert f(landing) == path[4]
                landings.add(landing)
        if not relaxed:
            assert at(1, (-2, 0)) == {'S'}
            assert ('R' in middle_motions) == bool(at(3, Z))
            if 'edge' in extra:
                incoming = at(2, (-length, -2))
                assert incoming == active - {'S'}
                assert bool(at(3, (1-length, -2))) == ('R' in incoming)
                if 'R' in incoming:
                    entry = tuple(f((x, -2)) for x in range(-length-2, -length+1))
                    assert not any(map(inside, entry[:2]))
                    assert any(path[:3] == entry for _, path in scene)
            if 'enter' in extra:
                assert at(2, (-length, 6)) == active - {'S'}
            if 'leave' in extra:
                assert at(0, (6, -5)) == active - {'S'}
            if start == 'B-Yp' and 'R' in active:
                assert middle_motions == {'R'} and at(3, Z) == {'R'}
        if examples:
            assert orientation == IDENTITY
            witness = {v: sorted(path[0] for w, path in scene if NAMES[w] == v)
                       for v in sorted(active)}
            if case not in witnesses or len(scene) < sum(map(len, witnesses[case].values())):
                witnesses[case] = witness
    out = dict(counts=counts, aq=sorted(aq), pq=sorted(pq), q4=sorted(landings))
    if examples:
        out['origins'] = witnesses
    return out


def check(result, cases, pq=None):
    assert set(result['counts']) == set(cases), (result, cases)
    expected_aq, expected_q4 = set(), set()
    if 'SR' in cases:
        expected_aq.update(('SR', 'RR'))
        expected_q4.add((3, 0))
    if 'SU' in cases:
        expected_aq.add('SU')
        expected_q4.add((0, -3))
    assert result['aq'] == sorted(expected_aq), result
    assert result['q4'] == sorted(expected_q4), result
    if pq is not None:
        assert result['pq'] == sorted(pq), result
    return result


def ordinary():
    output = {}
    for start in ('A', 'B', 'B-Yp'):
        table = {}
        for label, z in [('before', None), ('dark', False), ('bright', True)]:
            cases = ('SR', 'SU') if z is None or (not z and start == 'B') else (
                ('SR',) if z else ('SU',))
            pq = set()
            if 'SR' in cases:
                if start != 'B-Yp':
                    pq.add('SR')
                if z is not False:
                    pq.add('RR')
            if 'SU' in cases:
                pq.add('UU')
                if start != 'B-Yp':
                    pq.add('SU')
            baseline = check(run(start, z, examples=z is not None), cases, pq)
            for contained, orientation in product((True, False), D4):
                actual = run(start, z, contained=contained, orientation=orientation)
                assert actual == {k: v for k, v in baseline.items() if k != 'origins'}
            table[label] = baseline
        output[start] = table
    return output


def crossing():
    # Compare every old coverage change against untouched B with the same L.
    output = {}
    for length in LENGTHS:
        row = {}
        for label, z, cases in [('before', None, ('SR', 'SU')), ('dark', False, ('SR', 'SU')),
                                ('bright', True, ('SR',))]:
            # Confirm that adding the distant cluster does not alter any
            # central histories within a surviving case in either film.
            for start in ('A', 'B'):
                original, extended = {}, {}
                run(start, z, length=length, central=original)
                result = run(start, z, length=length, extra=('edge',), central=extended)
                assert original == extended
                if start == 'B':
                    row[label] = check(result, cases)
                    expected_covered = {} if z else {'SU': original['SU']}
            covered = {}
            with_zero = run('B', z, length=length, extra=('edge',), zero=True, central=covered)
            row['zero_' + label] = check(with_zero, () if z else ('SU',))
            assert covered == expected_covered
            closed = check(run('B', z, length=length, extra=('edge',), contained=True),
                           () if z else ('SU',))
            assert closed == row['zero_' + label]
        reference, free = {}, {}
        run('B', False, length=length, central=reference)
        run('B', False, length=length, relaxed=True, central=free)
        for b in (False, True):
            def remote(**kw):
                return run('B', False, extra=('edge',), length=length, b=b, **kw)

            case = 'SR' if b else 'SU'
            surviving = {}
            row['dark_b' + str(int(b))] = check(remote(central=surviving), (case,))
            assert surviving == {case: reference[case]}
            check(remote(zero=True), () if b else ('SU',))
            expanded = {}
            relaxed = remote(relaxed=True, central=expanded)
            # The extra cluster may add an active velocity. Ignore its
            # label when comparing all possible central ray sets.
            assert set.union(*expanded.values()) == set.union(*free.values())
            assert set(relaxed['counts']) == ({'SR', 'SRU'} if b else {'SU', 'SRU'})
            assert {'SU', 'SR', 'RR'} <= set(relaxed['aq'])
            assert relaxed['q4'] == [(0, -3), (3, 0)]
            row['relaxed_dark_b' + str(int(b))] = relaxed
        for extra in [('enter',), ('leave',), ('enter', 'leave')]:
            key = '+'.join(extra)
            projected = {}
            row[key] = check(run('B', False, extra=extra, length=length, central=projected),
                             ('SR', 'SU'))
            assert projected == reference
            check(run('B', False, extra=extra, length=length, contained=True), ())
        if not output:
            output = row
        assert output == row
    return output


def terminal_entry():
    def inside(pt):
        return -6 <= pt[0] <= 6 and -5 <= pt[1] <= 6

    empty = (set(), set(), set())
    counts = []
    for contained, target, value in [(False, (-6, 0), True), (True, (-6, 0), True),
                                     (False, Q, True), (False, (-6, 0), False)]:
        scenes = list(histories(empty, {(3, target): value}, inside, contained, ALL, 2))
        counts.append(len(scenes))
        for scene in scenes:
            assert all(not any(map(inside, path[:3])) and path[3] == target for _, path in scene)
    # Three positive x velocities can enter, singly or two together.
    assert counts == [6, 0, 0, 1]
    return dict(zip(('open_edge_light', 'contained_edge_light', 'open_centre_light',
                     'open_edge_dark'), counts))


if __name__ == '__main__':
    print(json.dumps(dict(ordinary=ordinary(), orientations=len(D4), lengths=LENGTHS,
                          crossing=crossing(), blank=terminal_entry()),
                     sort_keys=True, separators=(',', ':')))

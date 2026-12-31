"""Small scalar checks for agenda/detailed-video/arrivals.md at 2cca6b1.

Run python3 -ISB contacts.py beside the original witness.py and field.py.
The examiner chooses the two displays and the wiring. Reconstruct arrivals
from sends, compare with the existing wires, and predict each firing before
inspecting Screen.tick's result. Nothing measured is passed into the field.

The two reversals should have equal unrestricted top-row counts but different
intersections. On the spacing-two screens, common intermediate light must
coincide in direction and tick with an unequal arrival. A positive comparison
should suffice without it. Cut, isolated, late and off-screen cases distinguish
the physical wire from optical sampling and the duration of the movie.
"""
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import field
import witness
from witness import H, I, L, N, S, Screen, word


def deliveries(old, wired, boundary):
    # Push outwards from senders. The bit names on the right are at receipt.
    result = dict.fromkeys(old, 0)
    if wired:
        for (x, y), state in old.items():
            for sent, dx, dy, received in ((1, 0, -1, 4), (2, 1, 0, 8),
                                           (4, 0, 1, 1), (8, -1, 0, 2)):
                target = (x + dx, y + dy)
                if target not in old or not state.pulses & sent:
                    continue
                if boundary is not None and (y < boundary) != (y + dy < boundary):
                    continue
                result[target] |= received
    return result


def replay(screen, frames, wired, boundary):
    old = screen.blank()
    for t, frame in enumerate(frames):
        pushed = deliveries(old, wired, boundary)
        if t == 0:
            assert not any(pushed.values())
        predicted = {}
        for p in screen.points:
            light = screen.direct(p, frame)
            pull = sum(1 << i for i, q, bit in screen.links[p]
                       if wired and old[q].pulses & bit)
            assert pushed[p] == pull
            drive = tuple(field.drive(old[p], i) for i in range(4))
            fired = 0
            for i, value in enumerate(light):
                if value == H or (value == I and (drive[i] > 0 or pushed[p] & (1 << i))):
                    fired |= 1 << i
            predicted[p] = light, pushed[p], drive, fired
        old = screen.tick(old, frame, wired)
        for p in screen.points:
            assert predicted[p][3] == old[p].pulses
        yield predicted


def compare(size, spacing, a, b, mode='wired'):
    assert mode in ('wired', 'cut', 'absent')
    boundary = 3 if mode == 'cut' else None
    wired = mode != 'absent'
    screen = Screen(range(size[0]), range(size[1]), spacing,
                    lambda p, q: boundary is not None and {p[1], q[1]} == {2, 3})
    copies = [replay(screen, frames, wired, boundary) for frames in (a, b)]
    history = {p: [] for p in screen.points}
    direct, arrived, exposed, fired = set(), set(), set(), set()
    for t, (left, right) in enumerate(zip(*copies, strict=True)):
        for p in screen.points:
            f, u, d, x = left[p]
            g, v, e, y = right[p]
            if f != g:
                direct.add(p)
            if u != v:
                arrived.add(p)
            if p not in direct and p not in fired:
                assert d == e
            for i in range(4):
                bit = 1 << i
                meets = bool((u ^ v) & bit) and f[i] == g[i] == I
                if meets:
                    exposed.add(p)
                if p not in direct and p not in fired:
                    assert bool((x ^ y) & bit) == (meets and d[i] <= 0)
            if x != y:
                fired.add(p)
            history[p].append(((f, g), (u, v), (d, e), (x, y)))
    # Only now is a centre eligible over the entire movie.
    assert fired - direct <= exposed - direct <= arrived - direct
    return history, dict(direct=direct, arrived=arrived, exposed=exposed, fired=fired)


def reversals():
    rows = {}
    for other, changed in ((1, [0, 1, 2]), (3, [1, 2, 4])):
        bright = {(0, 0): H, (other, 0): H}
        a = [{}, bright, {}, {}, {}, {}]
        b = [a[0], *reversed(a[1:-1]), a[-1]]
        history, sets = compare((5, 3), 1, a, b)
        for x in range(5):
            expected = 6 if x == 0 else 14 if x == other else 0  # ES / ESW
            assert [u ^ v for _, (u, v), _, _ in history[x, 0]] == [
                0, 0, expected, 0, 0, expected]
        top = {k: sorted(x for x, y in points if y == 0) for k, points in sets.items()}
        assert top == dict(direct=changed, arrived=[0, other], exposed=[], fired=changed)
        matched = sorted(set(top['arrived']) - set(top['direct']))
        assert matched == ([] if other == 1 else [0, 3])
        rows[f'0,{other}'] = dict(top_row_columns=top, arrived_on_fixed_direct=matched)
    return rows


def contacts():
    # A flash at (2,1) is seen from (2,3) to its north. At spacing two
    # the optical south of the target (2,2) is a different address (2,4).
    r = (2, 2)
    east, south, west = (4, 2), (2, 4), (0, 2)
    prime = {east: H, south: H}
    test = {south: I}
    rows = {}

    def check(name, first, second, after, expected, mode='wired', target=r):
        x, y = target
        a = [first, {**second, (x, y - 1): H}, *after]
        b = [first, second, *after]
        history, sets = compare((5, 5), 2, a, b, mode)
        sender = (x, y + 1)
        assert tuple(bits >> N & 1 for bits in history[sender][1][3]) == (1, 0)
        assert target not in sets['direct']
        assert all(u == v for _, (u, v), _, _ in history[target][:2])
        found = []
        for (f, g), (u, v), (d, e), (left, right) in history[target][2:]:
            assert f == g and d[S] == e[S]
            found.append((''.join('LIH'[i + 1] for i in f), word(u), word(v),
                          d[S], word(left), word(right)))
        assert found == expected, (name, found)
        assert (target in sets['arrived']) == (bool(after) and mode == 'wired')
        assert (target in sets['exposed']) == (name in ('positive', 'effective'))
        assert (target in sets['fired']) == (name == 'effective')
        if not after or mode == 'absent':
            assert not sets['arrived']
        rows[name] = found

    check('displaced', {}, {}, [{east: I, south: H}, test],
          [('LIHL', 'S', '-', 0, 'S', 'S'), ('LLIL', '-', '-', 0, '-', '-')])
    check('positive', prime, {west: H}, [test], [('LLIL', 'S', '-', 6, 'S', 'S')])
    check('effective', prime, {east: H}, [test], [('LLIL', 'S', '-', -12, 'S', '-')])
    for mode in ('cut', 'absent'):
        check(mode, prime, {east: H}, [test], [('LLIL', '-', '-', -12, '-', '-')], mode)
    check('last_send', prime, {east: H}, [], [])
    check('missing_south_pixel', {}, {}, [{}], [('LLLL', 'S', '-', 0, '-', '-')],
          target=(2, 3))
    return rows


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    versions = {m.__name__: hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()
                for m in (witness, field)}
    assert versions == dict(
        witness='a6d724d82d32bc62f7ce50d95d6e4cb90c7ef7252757859b69dea8f0548a4a06',
        field='4c9d3f4a820e2920faa4c6844801444b610be995d02dfc2907a813b0866204ee')
    print(json.dumps(dict(sha256=versions, top_reversals=reversals(),
                          target_record=['light NESW', 'in A', 'in B', 'south drive',
                                         'fired A', 'fired B'],
                          ticks_from_2=contacts()), indent=2))


if __name__ == '__main__':
    main()

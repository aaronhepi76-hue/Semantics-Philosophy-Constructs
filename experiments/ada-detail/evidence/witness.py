"""Direct checks of the five detailed-video proposals at 02fc928.

Run python3 -ISB witness.py beside the original return-order/evidence/field.py.
The examiner supplies displays, timing, wiring, write controls and test sites.
We compare pulses and sixth-unit loads formed by the existing field rule.
No film property is an input to that rule. A wrong pulse, an unequal matched
optical record, a change beyond the proposed bound or a failed control raises
an assertion. The claims here concern the specified constructions only.
"""
import hashlib
import json
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import field

L, I, H = -1, 0, 1
N, E, S, W = range(4)
OFFSETS = ((0, -1), (1, 0), (0, 1), (-1, 0))
DARK = (L,) * 4
MIDDLE = (I,) * 4
FRAMES = tuple(product((L, I, H), repeat=4))
PAIRS = tuple(combinations(range(4), 2))
ZERO = field.blank(4)


def word(bits, names='NESW'):
    return ''.join(c for i, c in enumerate(names) if bits >> i & 1) or '-'


def loads(state):
    return tuple(state.loads[i][j] for i, j in PAIRS)


def force(high='', mid=''):
    return tuple(H if c in high else I if c in mid else L for c in 'ABCD')


def local(frames):
    state = ZERO
    pulses = []
    for f in frames:
        state = field.step(state, f)
        pulses.append(word(state.pulses, 'ABCD'))
    return state, pulses


def with_wire(light, delivered):
    # At intermediate contacts only, a delivered pulse suffices to fire.
    return tuple(H if x == I and delivered >> i & 1 else x
                 for i, x in enumerate(light))


def probes(state):
    """Independent replays, with isolation and a dark reset before each test."""
    result = {}
    for k in (1, 2):
        for group in combinations(range(4), k):
            s = field.step(state, DARK)
            s = field.step(s, tuple(H if i in group else L for i in range(4)))
            test = field.step(s, tuple(L if i in group else I for i in range(4)))
            for i, row in enumerate(state.loads):
                if i in group:
                    continue
                assert s.loads[i] == row
                result[i, group] = test.pulses >> i & 1
                assert result[i, group] == (k * sum(row) > 3 * sum(row[j] for j in group))
    assert len(result) == 24
    return result


def shortest():
    # With fixed last frame there is no distinct permutation before length 3.
    # Compare each unordered distinct prefix pair both ways, for every ending.
    replay = lru_cache(None)(field.step)
    pairs = same = 0
    for f, g in combinations(FRAMES, 2):
        left = replay(replay(ZERO, f), g)
        right = replay(replay(ZERO, g), f)
        assert left.loads == right.loads
        for h in FRAMES:
            a, b = replay(left, h), replay(right, h)
            pairs += 1
            if a.pulses == b.pulses:
                same += 1
                assert a.loads == b.loads
    assert pairs == 262440
    binary = tuple(product((L, H), repeat=4))
    for f, g in product(binary, repeat=2):
        assert replay(replay(ZERO, f), g).loads == replay(replay(ZERO, g), f).loads
    return dict(distinct_length_3_pairs=pairs, same_last_pulses=same,
                unequal_loads_given_same_last_pulses=0,
                equal_binary_two_frame_loads=len(binary)**2)


def stationary():
    ab, c, x = force('AB'), force('C'), force('C', 'B')
    rows = []
    for frames, expected in (((ab, c, x, c), (6, 6, 0)),
                             ((c, ab, x, c), (6, 0, 0))):
        end, pulses = local(frames)
        assert end.pulses == 4
        b_row = tuple(end.loads[1][j] for j in (0, 2, 3))
        assert b_row == expected
        silent = field.step(end, DARK)
        assert silent.pulses == field.step(silent, MIDDLE).pulses == 0
        assert field.step(silent, c) == end
        drive = field.drive(end, 1)
        answer = field.step(end, MIDDLE)
        rows.append(dict(pulses=pulses, B_to_ACD=b_row, drive_B=drive,
                         B_now_and_after_dark_C=answer.pulses >> 1 & 1))
    assert [r['drive_B'] for r in rows] == [-6, 6]
    assert [r['B_now_and_after_dark_C'] for r in rows] == [0, 1]
    return dict(shorter=shortest(), AB_C_X_C_vs_C_AB_X_C=rows)


def uses():
    ne, ns, s = force('AB'), force('AC'), force('C')
    a, b = (local([ne] * n + [DARK])[0] for n in (1, 3))
    p, q = probes(a), probes(b)
    assert p == q
    c, d = [field.step(z, ns) for z in (a, b)]
    forced = [field.step(field.step(z, DARK), s) for z in (c, d)]
    drives = [field.drive(z, N) for z in forced]
    after = [probes(z) for z in (c, d)]
    answer = [field.step(z, force('', 'A')).pulses & 1 for z in forced]
    assert answer == [m[N, (S,)] for m in after]
    assert drives == [-6, 6] and answer == [0, 1]

    abc, cd, x = force('ABC'), force('CD'), force('D', 'ABC')
    left, right = [local([force('AD'), force('BD'), *fg, x, DARK])
                   for fg in ((cd, abc), (abc, cd))]
    a, b = left[0], right[0]
    assert probes(a) == probes(b)
    offset = tuple(i - j for i, j in zip(loads(a), loads(b)))
    assert offset == (2,) * 6
    checked = 0
    for previous in range(16):
        u, v = (field.State(previous, z.loads) for z in (a, b))
        for light in FRAMES:
            for received in range(16):
                f = with_wire(light, received)
                y, z = field.step(u, f), field.step(v, f)
                assert y.pulses == z.pulses
                assert all(i - j == 2 for i, j in zip(loads(y), loads(z)))
                checked += 1
    return dict(one_vs_three_NE=dict(initial_agreements=len(p), after_NS_drive_N=drives,
                                      after_NS_N_given_S=answer,
                                      after_NS_changed=sum(after[0][k] != after[1][k] for k in p)),
                uniform_offset=dict(pulses_ABCD=[left[1], right[1]], loads_ABCD=[loads(a), loads(b)],
                                    difference=offset, matched_one_step_checks=checked))


class Screen:
    """Rectangular, y increases southward, no optical or wire wraparound."""
    def __init__(self, xs, ys, s, cut=lambda p, q: False):
        self.points = tuple(product(xs, ys))
        self.sees = {}
        self.links = {}
        for p in self.points:
            x, y = p
            self.sees[p] = tuple((x + s * dx, y + s * dy) for dx, dy in OFFSETS)
            links = []
            for i, (dx, dy) in enumerate(OFFSETS):
                q = x + dx, y + dy
                if q[0] in xs and q[1] in ys and not cut(p, q):
                    links.append((i, q, 1 << ((i+2) % 4)))
            self.links[p] = tuple(links)

    def blank(self):
        return dict.fromkeys(self.points, ZERO)

    def direct(self, p, image):
        return tuple(image.get(q, L) for q in self.sees[p])

    def tick(self, old, image, wired=True, write=True):
        assert image.keys() <= old.keys()
        result = {}
        for p in self.points:
            light = self.direct(p, image)
            if wired:
                delivered = sum(1 << i for i, q, bit in self.links[p] if old[q].pulses & bit)
                light = with_wire(light, delivered)
            result[p] = field.step(old[p], light, 'share' if write else 'fixed')
        return result


def reach(d, mode, cut_at=None):
    margin = d + 4
    xs = range(-margin, d + margin + 1)
    ys = range(-margin, margin + 2)
    def cut(p, q):
        return cut_at is not None and min(p[0], q[0]) == cut_at and abs(p[0] - q[0]) == 1
    screen = Screen(xs, ys, 1, cut)
    a, b = screen.blank(), screen.blank()
    r = (d, 0)
    primer = [{**{(x, -1): H for x in xs},
               **{(x, 0): H for x in xs if x % 4 // 2 == phase}} for phase in (0, 1)]
    source, tag, test = {(0, 1): H}, {(d, 1): H}, {(d - 1, 0): I}
    visits = [{(x, 0): I for x in xs} for _ in range(2*d - (mode == 'early'))]
    if mode != 'untagged':
        visits[-1].update(tag)
    frames = [(p, p) for p in primer] + [({}, source), (source, {})]
    last = 3 + len(visits)
    frames.extend((p, p) for p in visits + [{}, tag, test])
    timeline = []
    first = {}
    max_radius = []
    for t, (f, g) in enumerate(frames):
        assert screen.direct(r, f) == screen.direct(r, g)
        wired = t <= last and mode != 'isolated'
        write = mode != 'zero' and (t < 2 or
                mode not in ('frozen', 'last_only') or (mode == 'last_only' and t == last))
        a = screen.tick(a, f, wired, write)
        b = screen.tick(b, g, wired, write)
        if t == 1:
            expected = (0,) * 6 if mode == 'zero' else (6, 0, 6, 0, 0, 0)
            assert all(loads(a[x, 0]) == expected for x in range(xs.start + 1, xs.stop - 1))
        radius = max((abs(x)+abs(y-1) for (x, y) in screen.points
                      if a[x, y] != b[x, y]), default=-1)
        assert radius <= (-1 if t < 2 else 1 + (min(t, last)-2)//2)
        if 2 <= t <= last:
            max_radius.append(radius)
        if t < last or mode in ('early', 'cut', 'isolated', 'zero'):
            assert a[r] == b[r]
        if 4 <= t <= last:
            for x in range(d + 1):
                for site in (E, W):
                    if a[x, 0].pulses >> site & 1:
                        first.setdefault((x, site), t-4)
                assert not b[x, 0].pulses & ((1 << E) | (1 << W))
        if d == 2 and mode == 'normal':
            timeline.append(dict(tick=t, direct_r=''.join('LIH'[v+1] for v in screen.direct(r, f)),
                A_x0_x1_x2=' '.join(word(a[x, 0].pulses) for x in range(3)),
                B_x0_x1_x2=' '.join(word(b[x, 0].pulses) for x in range(3)),
                SW_r=[a[r].loads[S][W], b[r].loads[S][W]]))
        if t == last:
            final = [word(z[r].pulses) for z in (a, b)]
            sw = [z[r].loads[S][W] for z in (a, b)]
        elif t == last+1:
            assert all(not z[p].pulses for z in (a, b) for p in screen.points)
        elif t == last+2:
            assert a[r].pulses == b[r].pulses == 1 << S
            drive = [field.drive(z[r], W) for z in (a, b)]
    answer = [z[r].pulses >> W & 1 for z in (a, b)]
    arrives = mode in ('normal', 'frozen', 'last_only', 'untagged')
    stores = mode in ('normal', 'last_only')
    assert final == (['W', '-'] if mode == 'untagged' else ['SW' if arrives else 'S', 'S'])
    assert sw == ([6, 0] if stores else [0, 0])
    assert answer == ([0, 0] if mode == 'zero' else [int(not stores), 1])
    if arrives:
        assert first == {(x, i): max(0, 2*x - (i == W)) for x in range(d + 1)
                         for i in (E, W) if (x, i) != (d, E)}
        assert max_radius[-1] == d+1
    if mode == 'early':
        assert (d, W) not in first
    if mode == 'zero':
        assert not first
    row = dict(final_visit=final, SW=sw, W_drive=drive, W_after_dark_S=answer)
    return row, timeline, max_radius, first


def travel():
    runs, cuts, controls, ranges = 0, 0, {}, {}
    for d in (1, 2, 5, 12):
        for mode in ('normal', 'early', 'untagged', 'zero', 'frozen', 'last_only', 'isolated', 'cut'):
            for cut_at in (range(d) if mode == 'cut' else (None,)):
                row, timeline, radii, first = reach(d, mode, cut_at)
                prior = controls.setdefault(mode, row)
                assert prior == row
                if mode == 'normal':
                    ranges[d] = dict(distance=d+1,
                                     first_W_visit_at_x_1_through_d=[first[x, W] for x in range(1, d+1)],
                                     first_E_visit_at_x_0_through_d_minus_1=[first[x, E] for x in range(d)],
                                     largest_changed_radius_from_first_difference=radii)
                    if d == 2:
                        worked = timeline
                runs += 1
                cuts += cut_at is not None
    return dict(paired_runs=runs, vertical_cuts=cuts, normal=ranges,
                outcomes_in_A_B_order_at_every_d=controls, worked_d2=worked)


def movie(a, b, phase, covered):
    # y in motion.md grows north. Negate it to use Screen coordinates.
    upper = {(1, 0): H, (-1, -2): I, (1, -2): I}
    lower = {(phase, 1): H}
    frames = []
    for t in range(1, 5):
        f = {}
        if not covered or t % 2 == 0:
            f.update({(x + a*(t-3), y): z for (x, y), z in upper.items()})
        if not covered or t % 2 == 1:
            f.update({(x + b*(t-2), y): z for (x, y), z in lower.items()})
        frames.append(f)
    return frames


def motion():
    r, north = (0, 0), (0, -1)
    xy = range(-6, 7)
    normal = Screen(xy, xy, 2)
    cut = Screen(xy, xy, 2, lambda p, q: {p, q} == {r, north})
    traces, result = {}, {}
    trials = 0
    for phase, covered in product((1, -1), (False, True)):
        patterns, collections = {}, set()
        for a, b in product((1, -1), repeat=2):
            frames = movie(a, b, phase, covered)
            collections.add(tuple(sorted(tuple(sorted(f.items())) for f in frames + [{}])))
            lamps = [{p: f[p] for p in ((0, -2), (2, 0), (0, 1)) if p in f} for f in frames]
            expected = a * b == -phase
            for name, screen in [('coupled', normal), ('lamps', normal), ('cut', cut),
                                 ('fixed_zero', normal), ('isolated', normal)]:
                old = screen.blank()
                history, observed = [], []
                for t, f in enumerate(lamps if name == 'lamps' else frames, 1):
                    history.append(screen.direct(r, f))
                    old = screen.tick(old, f, name != 'isolated', name != 'fixed_zero')
                    assert bool(old[north].pulses & 4) == (phase + b*(t-2) == 0)
                    observed.append(old[r].pulses)
                assert history == [DARK, (I, H if a < 0 else L, L, L), DARK,
                                   (I, H if a > 0 else L, L, L)]
                if name == 'coupled':
                    reference = observed
                if name in ('lamps', 'fixed_zero'):
                    assert observed == reference
                coincide = 3 in observed
                assert coincide == (expected and name not in ('cut', 'isolated'))
                ne = old[r].loads[N][E]
                assert loads(old[r]) == (6 * int(coincide and name != 'fixed_zero'), 0, 0, 0, 0, 0)
                for f in ({}, {(0, 2): H}, {(0, -2): I}):
                    old = screen.tick(old, f, wired=False, write=(name != 'fixed_zero'))
                    history.append(screen.direct(r, f))
                assert history[-3:] == [DARK, force('C'), force('', 'A')]
                previous = traces.setdefault(a, tuple(history))
                assert previous == tuple(history)
                answer = old[r].pulses & 1
                assert answer == bool(ne)
                row = patterns.setdefault(name, dict(NE_during='', N_after_dark_S=''))
                row['NE_during'] += str(int(coincide))
                row['N_after_dark_S'] += str(answer)
                trials += 1
        if covered:
            assert len(collections) == 1
        key = f"lower_x_{phase:+d}_" + ('alternating_cover' if covered else 'both_visible')
        result[key] = dict(distinct_full_frame_multisets=len(collections), patterns=patterns)
    return dict(runs=trials, order=['++', '+-', '-+', '--'], variants=result)


def corner():
    r, u, v, top = (0, 2), (0, 1), (1, 1), (0, 0)
    screen = Screen(range(2), range(3), 1)
    cut = Screen(range(2), range(3), 1, lambda p, q: {p, q} == {r, u})
    prime, high = {r: H, v: H}, {top: H}
    a, b = screen.blank(), screen.blank()
    movies = [(prime, prime), ({}, high), (high, {})]
    movies.extend((f, f) for f in ({r: I}, {u: I, (1, 2): H}, {}))
    pulses = []
    for f, g in movies:
        assert screen.direct(r, f) == screen.direct(r, g)
        a, b = screen.tick(a, f), screen.tick(b, g)
        pulses.append([word(a[r].pulses), word(b[r].pulses)])
    assert pulses[-2:] == [['NE', 'E'], ['-', '-']]
    assert [p for p in screen.points if a[p] != b[p]] == [r]
    assert loads(a[r]) == (6, 0, 0, 0, 0, 0) and loads(b[r]) == (0,)*6
    assert [p in a for p in screen.sees[r]] == [True, True, False, False]
    artificial = [probes(z[r])[N, (S,)] for z in (a, b)]
    assert artificial == [1, 0]
    # Check every common next screen. The all-futures argument is inductive:
    # only NE at r can differ, and with only N,E available each internal
    # drive there is 0 or -2*w_NE. Equal pulses preserve the premise.
    screens = 0
    for f in product((L, I, H), repeat=6):
        image = dict(zip(screen.points, f))
        c, d = screen.tick(a, image), screen.tick(b, image)
        assert all(c[p] == d[p] for p in screen.points if p != r)
        assert c[r].pulses == d[r].pulses
        screens += 1
    local_checks = 0
    for prev, received, ne_light in product(range(4), range(4), product((L, I, H), repeat=2)):
        f = with_wire(ne_light + (L, L), received)
        c, d = [field.step(field.State(prev, z[r].loads), f) for z in (a, b)]
        assert c.pulses == d.pulses
        assert c.loads[N][E] - d.loads[N][E] == 6
        local_checks += 1

    reconnection = {}
    for name, future in [('connected', screen), ('north_cut', cut), ('isolated', screen)]:
        # Same unequal priming in every control. Switch future wiring after clearing.
        states = [screen.tick(screen.tick(screen.blank(), f), {}) for f in (prime, {})]
        before = [z[u].loads[S][E] for z in states]
        assert before == [6, 0]
        for f in (high, {r: I}, {u: I}):
            states = [future.tick(z, f, wired=(name != 'isolated')) for z in states]
            if f == {r: I}:
                sent = [z[u].pulses >> S & 1 for z in states]
        received = [z[r].pulses & 1 for z in states]
        assert sent == [1, 0]
        assert received == ([1, 0] if name == 'connected' else [0, 0])
        reconnection[name] = dict(u_SE_before=before, u_S_sent=sent, r_N_next=received)
    return dict(r_pulses=pulses, r_NE_after_dark=[a[r].loads[N][E], b[r].loads[N][E]],
                artificial_N_after_S=artificial, equal_next_screens=screens,
                equal_local_cases=local_checks, separate_prime_control=reconnection)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    original = hashlib.sha256(Path(field.__file__).read_bytes()).hexdigest()
    assert original == '4c9d3f4a820e2920faa4c6844801444b610be995d02dfc2907a813b0866204ee'
    assert field.scale(4) == 6
    result = dict(field_sha256=original, units_per_strength=field.scale(4),
                  sites='NESW = ABCD, pair order NE NS NW ES EW SW, - means silent',
                  direct='L low, I intermediate, H high. Positions ordered N E S W.',
                  stationary=stationary(), probes=uses(), propagation=travel(),
                  moving=motion(), corner=corner())
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

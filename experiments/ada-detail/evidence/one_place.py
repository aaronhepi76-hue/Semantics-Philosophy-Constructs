"""One address chosen after the HD survey, 01f956b. Run python3 -B one_place.py.

Compare the original and permuted films on the same patch. The examiner
supplies images, wire cuts, a replacement input history and the final test.
Check the rule at every tick before inferring a cause from ending strengths.
All ticks and coordinates are zero-based. No HD state is loaded.
"""
from itertools import product
import json

from movies import detail_cases, detail_plan, detail_texture
from witness import Screen, field, loads, with_wire, word, L, I, H, N, S, DARK, ZERO

X, Y = P = (818, 538)
Q = X, Y+1
RADIUS = 20
XS, YS = range(X-RADIUS, X+RADIUS+1), range(Y-RADIUS, Y+RADIUS+1)
FULL = Screen(XS, YS, 1)
IN_CUT = Screen(XS, YS, 1, lambda p, q: p == P and q == Q)
EDGE_CUT = Screen(XS, YS, 1, lambda p, q: {p, q} == {P, Q})
POST = ({}, {Q: H}, {(X, Y-1): I})
POST_LIGHTS = (DARK, (L, L, H, L), (I, L, L, L))


def make_films(d):
    assert (d['up'], d['down'], d['s'], d['half'], d['ticks']) == (32, 32, 1, 24, 33)
    base = detail_texture(1080, d).tolist()
    plan = detail_plan(d).tolist()
    films, raw = [[], []], [[], []]
    for v, row in product(range(2), plan):
        image = {p: base[p[1]][(p[0]-row[v][int(p[1] >= 540)][0]) % 32] for p in FULL.points}
        raw[v].append(image)
        films[v].append({p: L if val < 104 else H if val >= 152 else I
                         for p, val in image.items()})
    return base, plan, raw, films


def deliveries(screen, old, p):
    return sum(1 << i for i, q, bit in screen.links[p] if old[q].pulses & bit)


def delta(old, new):
    return tuple(y-x for x, y in zip(loads(old), loads(new)))


def row(screen, old, new, frame, p):
    light, received = screen.direct(p, frame), deliveries(screen, old, p)
    state = field.step(old[p], with_wire(light, received))
    assert state == new[p]
    return light, received, old[p], state, delta(old[p], state)


def post_local(state):
    end = state
    dark, forced, tested = POST_LIGHTS
    cleared = field.step(end, dark)
    force = field.step(cleared, forced)
    result = field.step(force, tested)
    assert (cleared.pulses, force.pulses) == (0, 4)
    assert end.loads == cleared.loads == force.loads == result.loads
    return dict(last=word(end.pulses), loads=loads(end), drive_N=field.drive(force, N),
                after=[word(z.pulses) for z in (cleared, force, result)])


def play(film, altered=FULL, only_at=None):
    """Use a live screen. A temporary cut lasts one receiving tick."""
    old = FULL.blank()
    target, sender = [], []
    for t, f in enumerate(film):
        screen = altered if only_at is None or t == only_at else FULL
        new = screen.tick(old, f)
        target.append(row(screen, old, new, f, P))
        sender.append(row(screen, old, new, f, Q))
        old = new
    summary = post_local(old[P])
    # Display the actual probe images on the patch, disconnecting all wires.
    for f, light, expected in zip(POST, POST_LIGHTS, summary['after']):
        assert FULL.direct(P, f) == light
        old = FULL.tick(old, f, wired=False)
        assert word(old[P].pulses) == expected and loads(old[P]) == summary['loads']
        if not f:
            assert all(not state.pulses for state in old.values())
    return target, sender, summary


def substitute(recipient, donor, single=None):
    """Isolated copy. Only the selected incoming bits may change."""
    state, steps = ZERO, []
    for t, (current, other) in enumerate(zip(recipient, donor)):
        light, received = current[:2]
        assert light == other[0]
        if single is None:
            received = other[1]
        elif single[0] == t:
            mask = 1 << single[1]
            received = (received & ~mask) | (other[1] & mask)
        after = field.step(state, with_wire(light, received))
        steps.append((light, received, state, after, delta(state, after)))
        state = after
    return steps, post_local(state)


def event(item, site):
    light, received, old, new, write = item
    return dict(direct=''.join('LIH'[v+1] for v in light),
                previous=word(old.pulses), before=loads(old), incoming=word(received),
                drive=field.drive(old, site), fired=word(new.pulses), added=write)


def check_pair(case, plan, raw, films):
    raw_diff, category_diff = [], []
    for movie, counts in ((raw, raw_diff), (films, category_diff)):
        for a, b in zip(*movie):
            assert FULL.direct(P, a) == FULL.direct(P, b)
            changed = [p for p in FULL.points if a[p] != b[p]]
            assert all(y >= 540 for x, y in changed)
            counts.append(len(changed))
    assert raw_diff[0] == raw_diff[-1] == 0 and raw_diff[1] > 0
    bound = 1 + (len(plan)-1-1)//2
    assert RADIUS > bound

    originals = [play(f) for f in films]
    histories, senders, endings = zip(*originals)
    differences = [(t, i) for t, (a, b) in enumerate(zip(*histories))
                   for i in range(4) if (a[1] ^ b[1]) >> i & 1]
    changed_pulses = [t for t, (a, b) in enumerate(zip(*histories)) if a[3].pulses != b[3].pulses]
    changed_writes = [t for t, (a, b) in enumerate(zip(*histories)) if a[4] != b[4]]
    assert all(a[0] == b[0] for a, b in zip(*histories))
    assert all(e['last'] == 'ES' for e in endings)
    swaps = []
    for v in range(2):
        assert substitute(histories[v], histories[v]) == (histories[v], endings[v])
        replay, result = substitute(histories[v], histories[1-v])
        assert (replay, result) == (histories[1-v], endings[1-v])
        swaps.append(result)

    effects = []
    for t, i in differences:
        assert i == S and t > 0
        single_swaps, temporary_cut = [], []
        for v in range(2):
            assert (histories[v][t][1] >> S & 1) == (senders[v][t-1][3].pulses >> N & 1)
            replay, result = substitute(histories[v], histories[1-v], (t, i))
            single_swaps.append(result)
            cut_history, _, cut_result = play(films[v], IN_CUT, only_at=t)
            assert cut_history == histories[0] and cut_result == endings[0]
            temporary_cut.append(cut_result)
        effects.append(dict(receive_tick=t, original_frame=plan[t][0][0][0],
                            direct_bytes=FULL.direct(P, raw[0][t]),
                            from_south_tick=t-1, sender_N=[event(h[t-1], N) for h in senders],
                            receiver_S=[event(h[t], S) for h in histories],
                            single_incoming_bit_swapped=single_swaps,
                            live_incoming_cut_for_one_tick=temporary_cut))
    cuts = {}
    for name, screen in [('south_to_target', IN_CUT), ('both_directions', EDGE_CUT)]:
        cut_results = [play(film, screen) for film in films]
        cuts[name] = [r[2] for r in cut_results]
        assert cut_results[0][0] == cut_results[1][0]
        assert cuts[name][0] == cuts[name][1]
    for v in range(2):
        assert play(films[v]) == originals[v]

    if case == 9:
        assert [e['loads'] for e in endings] == [(17,17,26,17,14,14), (17,23,26,17,14,14)]
        assert [e['drive_N'] for e in endings] == [9, -3]
        assert [e['after'] for e in endings] == [['-', 'S', 'N'], ['-', 'S', '-']]
        assert differences == [(24, S)] and changed_pulses == changed_writes == [24]
        assert [e['drive'] for e in effects[0]['sender_N']] == [0, 3]
        assert [h[24][4][1] for h in histories] == [0, 6]
    else:
        assert differences == [(18, S)] and not changed_pulses and not changed_writes
        assert endings[0] == endings[1]
    assert len(effects) == 1 and effects[0]['single_incoming_bit_swapped'] == swaps
    return dict(case=case, source_frames=[row[0][0][0] for row in plan],
                differing_pixel_ticks_in_patch=dict(byte=sum(raw_diff), category=sum(category_diff)),
                identical_direct_bytes=4*len(plan), checked_arrival_bits=4*len(plan),
                differing_arrival_bits=len(differences), differing_pulse_ticks=changed_pulses,
                differing_write_ticks=changed_writes, original=endings, individual=effects,
                all_incoming_swapped=swaps, live_full_movie_cuts=cuts,
                identical_target_histories_with_each_full_cut=True,
                restored_both_histories=True)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    cases = detail_cases('First look', 1920)
    baseline, permuted = [make_films(cases[k]) for k in (0, 9)]
    base, plan, raw, _ = baseline
    data, order, images, _ = permuted
    assert data == base and order[0] == plan[0] and order[-1] == plan[-1]
    permutation = [r[0][0][0] for r in order]
    assert sorted(permutation) == list(range(len(plan)))
    for t, source in enumerate(permutation):
        assert order[t] == plan[source]
        assert all(images[v][t] == raw[v][source] for v in range(2))
    report = dict(selection='Post-hoc, one address', position=P, south_sender=Q,
                  radius=RADIUS, ticks='zero-based', variants=['++', '+-'],
                  sites='NESW, - silent', pair_order='NE NS NW ES EW SW, sixths',
                  actual_display_probe='Dark, S high, N intermediate, all wires off',
                  same_movie_frames_per_variant=True,
                  continuous=check_pair(0, *baseline[1:]),
                  scrambled=check_pair(9, *permuted[1:]))
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

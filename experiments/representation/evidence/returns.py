"""How much can affect a single outlet on the next two presentations?"""
from collections import defaultdict, Counter
from itertools import combinations
from math import comb

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import (State, all_middle, bits, change, changed_edges, emit, frame,
                   label, on, value)
from comparison import O, columns, dots, generate, prepared
from protocol import initial, profile


def response(s, q):
    return all_middle(frame(s, q))


def bit(s):
    return s.pulses >> O & 1


def contacts(s, qs):
    row = []
    for q in qs:
        cue = frame(s, dots(q))
        row.append([q, value(cue, O), bit(all_middle(cue))])
    return row


def examples():
    s = prepared()
    out = {}
    for p in ('124578', '123457'):
        u = generate(s, dots(p))
        direct = frame(u, dots('1234'))
        x = all_middle(direct)
        early = State(direct.pulses, u.loads)
        dropped = State(x.pulses, direct.loads)
        assert value(direct, 2) == ('1/20' if p == '124578' else '-3/10')
        assert value(early, 2) == ('4/5' if p == '124578' else '9/20')
        if p == '124578':
            assert set(changed_edges(direct, x)) == {(2, O)}
            assert change(dropped, changed_edges(direct, x)) == x
        else:
            assert not changed_edges(direct, x)
        out[p] = {'3_normal_drive_and_without_direct': [value(direct, 2), value(early, 2)],
                  'second_response': label(x.pulses, '123456789ohjl'),
                  'third': contacts(x, ('16', '123')),
                  'third_without_response_write': contacts(dropped, ('16', '123'))}
    assert out['124578']['third'] == [['16', '1/6', 1], ['123', '-7/12', 0]]
    assert out['123457']['third'] == [['16', '0', 0], ['123', '1/6', 1]]
    assert out['124578']['third_without_response_write'] == out['123457']['third']
    pre = [generate(s, dots(p)) for p in ('12', '15')]
    blocked = [response(u, dots('13')) for u in pre]
    assert blocked[0].pulses & 2 != blocked[1].pulses & 2
    assert not any(map(bit, blocked))
    assert blocked[0].loads[O] == blocked[1].loads[O]
    assert all(bit(response(blocked[0], r)) == bit(response(blocked[1], r)) for r in range(512))
    x, y = [response(u, 1) for u in pre]
    assert x.pulses.bit_count() == y.pulses.bit_count() == 6
    assert sum(x.loads[O]) == sum(y.loads[O])
    alter = {(O, j): v for j, v in enumerate(y.loads[O]) if j != O}
    swapped = change(x, alter)
    restored = change(swapped, changed_edges(swapped, x))
    assert restored == x
    replies = [contacts(u, ('238', '358')) for u in (x, y, swapped, restored)]
    assert replies[0] == replies[3] == [['238', '1/60', 1], ['358', '-11/60', 0]]
    assert replies[1] == replies[2] == [['238', '-11/60', 0], ['358', '1/60', 1]]
    out['12_and_15'] = {'after_13': [label(u.pulses, '123456789ohjl') for u in blocked],
                        'after_1': [label(u.pulses, '123456789ohjl') for u in (x, y)],
                        'third_12_15_swapped_restored': replies}
    return out


def reconstruction(s):
    # For a singleton q in X, decode the subset M of Y via its three pairs.
    total = count = 0
    groups = [set(range(c, 9, 3)) for c in range(3)]
    for p in range(512):
        if len(columns(p)) != 2 or p.bit_count() > 4:
            continue
        total += 1
        a = generate(s, p)
        xs, ys = sorted(columns(p))
        z = min(groups[3 - xs - ys])
        found = set()
        for j in groups[xs]:
            b = response(a, 1 << j)
            pairs = [set(pair) for pair in combinations(sorted(groups[ys]), 2)
                     if bit(response(b, bits(z, *pair)))]
            count += 3
            m = set.intersection(*pairs) if len(pairs) in (1, 2) else groups[ys] if pairs else set()
            if m:
                found.update(m | {j})
        assert bits(*found) == p
    assert total == 126 and count == 1134
    return {'pictures': total, 'probe_pairs': count}


def profiles():
    start = initial()
    state = {p: State(0, loads) for p, loads in start.items()}
    before = {p: profile(q[O]) for p, q in start.items()}
    first_count = Counter(map(sum, zip(*before.values(), strict=True)))
    assert min(k for k in first_count if k) == 298
    assert sum(v[dots('124578')] for v in before.values()) == 298
    assert sum(v[511] for v in before.values()) == 506
    # Exact profile bytes, not checksums. Record all first and second bits.
    classes, lines = {}, {}
    for p, s in state.items():
        ids = []
        for q in range(512):
            b = response(s, q)
            assert bit(b) == before[p][q]
            row = profile(b.loads[O])
            ids.append(classes.setdefault(row, len(classes)))
        lines[p] = tuple(ids)
    profiles_by_id = list(classes)
    groups = defaultdict(list)
    for p, line in lines.items():
        groups[before[p], line].append(p)
    for g in groups.values():
        assert all(lines[p] == lines[g[0]] for p in g)

    # Recover and run actual common witnesses for every separated pair.
    histogram = Counter()
    for p, t in combinations(state, 2):
        if before[p] != before[t]:
            q = next(i for i in range(512) if before[p][i] != before[t][i])
            assert bit(response(state[p], q)) != bit(response(state[t], q))
            histogram[1] += 1
        elif lines[p] != lines[t]:
            q = next(i for i in range(512) if lines[p][i] != lines[t][i])
            a, b = [profiles_by_id[lines[k][q]] for k in (p, t)]
            r = next(i for i in range(512) if a[i] != b[i])
            x, y = [response(response(state[k], q), r) for k in (p, t)]
            assert bit(x) == a[r] != b[r] == bit(y)
            histogram[2] += 1
        else:
            histogram[0] += 1
    assert sum(histogram.values()) == comb(506, 2)
    return {'one': len(set(before.values())), 'two': len(groups),
            'distinct_last_profiles': len(classes),
            'pairs_0_unseparated_1_or_2_least_length': dict(histogram),
            'merged_examples': [[label(p) for p in group] for group in groups.values() if len(group) > 1][:8],
            'pulsing_initial_states_to_probe_count': dict(first_count)}


if __name__ == '__main__':
    emit({'examples': examples(), 'reconstruction': reconstruction(prepared()), 'profiles': profiles()})

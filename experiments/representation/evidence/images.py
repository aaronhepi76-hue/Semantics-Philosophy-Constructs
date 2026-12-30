"""Image histories, transfer, intervening pulses, and a collision."""
from collections import Counter, defaultdict
from itertools import combinations, product

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import (State, all_middle, bits, blank, change, changed_edges,
                   edges, emit, force, frame, label, on, totals, value)


def dots(name):
    return bits(*(int(x) - 1 for x in name))


def nine_history(swap=''):
    ports = list(range(9))
    if swap:
        i, j = on(dots(swap))
        ports[i], ports[j] = j, i
    choices = [[0] + [bits(*p) for p in combinations(ports[col::3], 2)] for col in range(3)]
    return [a | b | c for a, b, c in product(*choices)]


def nine(example='12', swap='', law='share'):
    after = force(blank(9), nine_history(swap), law)
    return force(after, [0] + ([dots(example)] * 2 if example else []) + [0])


def present(s, picture, restricted=False, substitute=None):
    cue = frame(s, dots(picture))
    first = frame(cue, medium=7) if restricted else all_middle(cue)
    if substitute is not None:
        first = State(substitute, first.loads)
    second = frame(first, medium=1) if restricted else all_middle(first)
    return first, second


def pairs():
    return [''.join(p) for p in combinations('456789', 2)]


def columns(p):
    return {i % 3 for i in on(dots(p))}


def table(s, restricted):
    rows = {}
    for p in pairs():
        first, second = present(s, p, restricted)
        rows[p] = [label(first.pulses), label(second.pulses), second.pulses & 1]
    return rows


def replacements(s, example, base):
    edits = {}
    for name, alt in {'alignment': nine(example, '56'),
                      'example': nine('13' if example == '12' else '12')}.items():
        patch = changed_edges(s, alt)
        replaced = change(s, patch)
        restored = change(replaced, changed_edges(replaced, s))
        assert replaced == alt and restored == s
        rows = table(replaced, False)
        for p in ('45', '46', '78', '79'):
            different = name == 'example' or p in ('45', '46')
            assert rows[p][2] == (base[p][2] ^ different)
        edits[name] = {'replaced_links': len(patch), 'changed': rows,
                       'restored': table(restored, False) == base}
    return edits


def nine_check():
    out = {}
    for swap in ('', '56', '89'):
        hist = nine_history(swap)
        assert totals(hist, 9) == (32,)*9 + (16,)*36
        assert Counter(m.bit_count() for m in hist) == {0: 1, 2: 9, 4: 27, 6: 27}
    for example in ('12', '13'):
        s = nine(example)
        runs = {}
        repeat = 0
        for restricted in (False, True):
            base = table(s, restricted)
            for p in pairs():
                if len(columns(p)) != 2:
                    continue
                missing, = set(range(3)) - columns(p)
                expected = bits(*range(missing, 3 if restricted else 9, 3))
                assert base[p][0] == label(expected)
                assert base[p][2] == (columns(p) == columns(example))
                if restricted:
                    mid, final = present(s, p, True)
                    assert mid.loads == final.loads == frame(s, dots(p)).loads
                    for other in pairs():
                        if len(columns(other)) == 2:
                            _, two = present(final, other, True)
                            assert two.pulses == (columns(other) == columns(example))
                            repeat += 1
            runs['upper_only' if restricted else 'full'] = base
        assert repeat == 144
        paths = {}
        for p, q in (('45', '46'), ('46', '45')):
            first = present(s, p, True)[0].pulses
            other = present(s, q, True)[0].pulses
            replies = [present(s, p, True, m)[1].pulses for m in (None, 0, other, first)]
            assert replies[1] == 0 and replies[0] == replies[-1] != replies[2]
            paths[p] = replies
        no_align = force(blank(9), [dots(example), dots(example), 0])
        equal = nine(example, law='count')
        assert table(no_align, False) == table(equal, False)
        assert len({r[2] for r in table(no_align, False).values()}) == 1
        out[example] = {'rows': runs, 'successive_pairs_checked': repeat,
                        'ordinary_removed_exchanged_restored': paths,
                        'replacements': replacements(s, example, runs['full']),
                        'equal_pair_increments_or_without_alignment': table(equal, False)}
    rows = out['12']['rows']['full']
    assert rows['47'][2] == rows['48'][2] == 1 and rows['56'][2] == 0
    out['without_example'] = table(nine(''), False)
    return out


def grid_setup(example, spares, reverse=False):
    masks = [bits(i, j) for i, j in combinations(range(15), 2) if i % 5 == j % 5]
    if reverse:
        masks.reverse()
    return force(blank(16 + spares), masks + [bits(15, *example), 0])


def grid_run(s, mask):
    cue = frame(s, mask << 5)
    first = all_middle(cue)
    second = all_middle(first)
    return first, second.pulses >> 15 & 1


def grid():
    out, counts = {}, Counter()
    for refs in combinations(range(5), 2):
        s = grid_setup(refs, 2)
        assert s == grid_setup(refs, 2, reverse=True)
        passed = []
        for mask in range(1024):
            hits = Counter(j % 5 for j in on(mask))
            first, report = grid_run(s, mask)
            active = set()
            for i in range(15):
                col = i % 5
                cue = i >= 5 and mask >> (i - 5) & 1
                # Direct prediction of the intermediate mask by counts.
                t = mask.bit_count()
                row = 2 + int(i in refs) + int(cue and t >= 2)
                covered = hits[col] - int(cue) + int(cue and t >= 2)
                if (t - int(cue)) * row > 17 * covered:
                    active.add(i)
            assert first.pulses == (bits(*active) | (int(mask != 0) << 15))
            e = len(active.intersection(refs))
            assert report == (4 * len(active) > 34 + 17 * e) == (set(hits) == set(refs))
            counts[len(hits), len(active), e, report] += 1
            if report:
                passed.append(mask)
        assert len(passed) == 9
        out[label(bits(*refs))] = passed
    assert sum(counts.values()) == 10240
    spares = {}
    for num in range(3):
        s = grid_setup((0, 1), num)
        first, report = grid_run(s, bits(0, 5))
        assert report == (num == 0)
        spares[num] = [value(first, 15), report]
    return {'accepted_lower_masks_by_reference': out,
            'd_M_e_response_cases': [list(k) + [v] for k, v in sorted(counts.items())],
            'doubled_one_column_spares_drive_response': spares}


def ring():
    result, prior = {}, None
    for mode in ('normal', 'renamed', 'no_rs', 'equal_counts'):
        k = 2 if mode == 'renamed' else 1
        frames = [bits(*((i + j)*k % 7 for i in shape))
                  for shape in ((3, 4, 5, 6), (0, 2, 4), (0, 3, 6))
                  for j in range(7)] * 2
        frames += [bits(8, j) for j in range(7)] * 5
        if mode != 'no_rs':
            frames.append(bits(7, 8))
        assert all(m.bit_count() > 2 or m >> 7 for m in frames)
        if prior is None:
            prior = totals(frames, 9)
        if mode == 'renamed':
            assert totals(frames, 9) == prior
        assert totals([m & 127 for m in frames], 7) == (25,)*7 + (8,)*21
        s = force(blank(9), frames + [0], 'count' if mode == 'equal_counts' else 'share')
        hits, mids = [], {}
        for i, j in combinations(range(7), 2):
            pair = bits(i, j)
            dist = min(j - i, 7 + i - j)
            inter = frame(frame(s, pair), medium=127)
            read = all_middle(inter).pulses >> 7 & 1
            want = (dist == (3 if k == 2 else 2)) and mode != 'equal_counts'
            assert inter.pulses.bit_count() == want
            assert read == (want and mode != 'no_rs')
            mids[f'{i}{j}'] = on(inter.pulses)
            if read:
                hits.append(f'{i}{j}')
        result[mode] = {'responses_at_r': hits, 'first_response': mids}
    return result


def collision():
    def shifts(p, sign=1):
        return [bits(*((i*sign + j) % 12 for i in p)) for j in range(12)]

    def orbit(p):
        return min(shifts(p) + shifts(p, -1))

    a, b = (0, 1, 4, 6), (0, 1, 3, 7)
    groups = defaultdict(set)
    for picture in combinations(range(12), 4):
        s = force(blank(12), shifts(picture) + [0])
        groups[edges(s)].add(orbit(picture))
    assert orbit(a) != orbit(b)
    assert force(blank(12), shifts(a) + [0]) == force(blank(12), shifts(b) + [0])
    assert force(blank(12), [bits(*a), 0]) != force(blank(12), [bits(*b), 0])
    return {'pictures': 495, 'shapes': sum(map(len, groups.values())), 'tables': len(groups),
            'merged_shapes_zero_based': [[on(k) for k in sorted(v)] for v in groups.values() if len(v) > 1]}


if __name__ == '__main__':
    emit({'nine': nine_check(), 'grid': grid(), 'ring': ring(), 'twelve': collision()})

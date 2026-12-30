"""First response as a reference, with no supplied example during a trial."""
from collections import Counter, defaultdict
from itertools import combinations, product
from hashlib import sha256

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import (State, all_middle, bits, blank, change, changed_edges, emit,
                   force, frame, label, on, value)
from images import dots, nine_history
from growth import larger

O = 9
VISUAL = 511


def prepared(helpers=3, swap='', law='share'):
    s = force(blank(10 + helpers), nine_history(swap), law)
    pairs = [bits(h, i) for h in range(10, 10 + helpers) for i in range(9)]
    return force(s, pairs*5 + [bits(O, 10), 0])


def columns(p):
    return {i % 3 for i in on(p)}


def generate(s, p, intervention='', donor=None):
    cue = frame(s, p)
    if intervention in ('early', 'rescue'):
        cue = State(cue.pulses, s.loads)
    if intervention == 'rescue':
        donor = all_middle(frame(s, p))
    if intervention in ('rescue', 'response'):
        # Replace the actual pulses just before their joint increment.
        return frame(cue, donor.pulses)
    mid = all_middle(cue)
    if intervention == 'omit':
        return State(mid.pulses, cue.loads)
    if intervention == 'late':
        patch = {(i, j): mid.loads[i][j] - (v - s.loads[i][j])
                 for (i, j), v in changed_edges(s, cue).items()}
        return change(mid, patch)
    if intervention == 'row':
        return change(mid, {(O, j): q for j, q in enumerate(donor.loads[O]) if j != O})
    assert intervention in ('', 'early')
    return mid


def final(mid, q):
    return all_middle(frame(mid, q)).pulses >> O & 1


def predict_first(p):
    t = p.bit_count()
    if not t:
        return 0
    hits = Counter(i % 3 for i in on(p))
    active = [O]
    for i in range(9):
        a = hits[i % 3]
        if p >> i & 1:
            fires = t >= 2 and 4*t - 3 > 16*a
        else:
            fires = 11*t > 64*a
        if fires:
            active.append(i)
    return bits(*active)


def detailed(s, first, second, mode=''):
    mid = generate(s, dots(first), mode)
    cue = frame(mid, dots(second))
    return [label(mid.pulses & VISUAL), value(cue, O), all_middle(cue).pulses >> O & 1]


def all_pictures(s):
    # Store one full 512-output profile for each distinct row at o.
    rows, profiles = {}, defaultdict(list)
    raw, masks, groups = set(), set(), defaultdict(set)
    domain, yes, examples = Counter(), Counter(), []
    reverse = []
    for p in range(512):
        mid = generate(s, p)
        assert mid.pulses == predict_first(p)
        bmask = mid.pulses & VISUAL
        b = bmask.bit_count()
        raw.add(mid)
        masks.add(mid.pulses)
        groups[bmask].add(''.join(str(x+1) for x in sorted(columns(p))) or '-')
        line = bytearray()
        for q in range(512):
            actual = final(mid, q)
            u, z = q.bit_count(), (q & bmask).bit_count()
            assert actual == (b*u > 6*z if b else u > 0)
            line.append(actual)
            d = len(columns(p))
            h = sum(i % 3 in columns(p) for i in on(q))
            if d == 1:
                assert actual == (h > 0)
            elif d == 2:
                assert actual == (2*h > u)
            if d == p.bit_count() == len(columns(q)) == u and u:
                assert actual == (columns(p) == columns(q))
                domain[d] += 1
                yes[d] += actual
            if p == q and not actual:
                examples.append(label(p))
        profile = bytes(line)
        key = mid.loads[O]
        assert rows.setdefault(key, profile) == profile
        profiles[profile].append(label(p))
        reverse.append(profile)
    assert domain == {1: 81, 2: 729, 3: 729}
    assert reverse[dots('124578')] == reverse[dots('123457')]
    assert generate(s, dots('124578')).loads != generate(s, dots('123457')).loads
    return {'pairs': 512**2, 'yes': sum(sum(row) for row in reverse),
            'unordered_asymmetric': sum(reverse[p][q] != reverse[q][p]
                                        for p, q in combinations(range(512), 2)),
            'restricted_cases': dict(domain), 'restricted_yes': dict(yes),
            'complete_states': len(raw), 'first_pulse_sets': len(masks),
            'first_visual_sets': len(groups), 'output_rows': len(rows), 'profiles': len(profiles),
            'profile_examples': [{'first': ps[0], 'count': len(ps), 'positive': sum(line),
                                  'replies_in_mask_order': ''.join(map(str, line))}
                                 for line, ps in profiles.items()],
            'first_visual_set_to_possible_columns': {label(k): sorted(v) for k, v in groups.items()},
            'self_rejected_including_empty': examples,
            'sha256_row_major_reply_bytes': sha256(b''.join(reverse)).hexdigest()}


def controls(s):
    pset = [p for p in range(512) if p.bit_count() == len(columns(p)) == 2]
    expected = {p: tuple(int(columns(q) == columns(p)) for q in pset) for p in pset}
    def replies(m):
        return tuple(final(m, q) for q in pset)
    changed = Counter()
    disjoint = Counter()
    for p in pset:
        ordinary = generate(s, p)
        assert replies(ordinary) == expected[p]
        for q in pset:
            if not p & q:
                disjoint[int(columns(q) == columns(p))] += 1
        for mode in ('early', 'late', 'rescue', 'omit'):
            alt = generate(s, p, mode)
            answers = replies(alt)
            if mode == 'omit':
                assert all(answers)
            if mode in ('rescue', 'late'):
                assert answers == expected[p]
            changed[mode] += sum(x != y for x, y in zip(answers, expected[p]))
        for donor in pset:
            for mode in ('response', 'row'):
                alt = generate(s, p, mode, generate(s, donor))
                assert replies(alt) == expected[donor]
                # Restore the field history or the edited row exactly.
                if mode == 'row':
                    back = change(alt, {(O, j): v for j, v in enumerate(ordinary.loads[O]) if j != O})
                else:
                    back = generate(s, p, mode, ordinary)
                assert back == ordinary
                changed[mode] += sum(x != y for x, y in zip(expected[p], expected[donor]))
    assert changed['early'] > 0 and sum(disjoint.values()) > 0
    trials = {}
    for name, base in [('standard', s), ('swapped', prepared(swap='56')),
                       ('two_helpers', prepared(helpers=2)), ('count_64', prepared(law='count'))]:
        answers = []
        for p in pset:
            mid = generate(base, p)
            if name == 'two_helpers':
                assert mid.pulses == generate(s, p).pulses
            answers.append(replies(mid))
        trials[name] = {'yes': sum(map(sum, answers)), 'profiles': len(set(answers)),
                        'after_12_for_45_46_78_79': [detailed(base, '12', q)[2]
                                                    for q in ('45', '46', '78', '79')]}
    assert trials['standard']['after_12_for_45_46_78_79'] == [1, 0, 1, 0]
    assert trials['swapped']['after_12_for_45_46_78_79'] == [0, 1, 1, 0]
    assert trials['count_64']['profiles'] == 1 and trials['two_helpers']['yes'] == 729
    return {'changes_in_729_or_19683': dict(changed), 'settings': trials,
            'disjoint_by_equal_columns': dict(disjoint), 'earlier_picture_count': len(pset)}


def family(c, m):
    nvis = c*m
    d = max(nvis + 1, 2*m*((c*c)//4))
    output, helper = nvis, nvis + 1
    prep = [bits(i, j) for i, j in combinations(range(nvis), 2) if i % c == j % c]
    prep.extend(bits(i, helper) for i in range(nvis + 1))
    s = force(blank(d + 1), prep + [0])
    rows = []
    for k in range(1, c + 1):
        pictures = [(set(cols), bits(*(v + r*c for v, r in zip(cols, positions))))
                    for cols in combinations(range(c), k)
                    for positions in product(range(m), repeat=k)]
        equal = 0
        distinct_rows = set()
        for cols, p in pictures:
            mid = all_middle(frame(s, p))
            assert mid.pulses == bits(output, *(i for i in range(nvis) if i % c not in cols))
            distinct_rows.add(mid.loads[output])
            for other, q in pictures:
                last = all_middle(frame(mid, q))
                assert (last.pulses >> output & 1) == (cols == other)
                equal += cols == other
        rows.append([k, len(pictures)**2, equal, len(distinct_rows)])
    wrong = None
    if d > nvis + 1:
        k = c // 2
        p, q = bits(*range(k)), bits(*range(1, k+1))
        reduced = force(blank(d), prep + [0])
        mid = all_middle(frame(reduced, p))
        last_cue = frame(mid, q)
        assert all_middle(last_cue).pulses >> output & 1
        wrong = [k, value(last_cue, output)]
    return {'c_m_n': [c, m, d + 1], 'k_pairs_equal_rows': rows,
            'missing_spare_k_and_drive': wrong}


def old_cases():
    s = force(blank(4), [bits(0, 1), bits(1, 2), bits(1, 3), 0])
    drives = [[value(frame(all_middle(frame(s, 1 << p)), 1 << q), 0)
               for q in (2, 3)] for p in (2, 3)]
    assert drives == [['2/3', '-1/3'], ['-1/3', '2/3']]
    adjusted = [value(frame(larger(col)[0][-2], bits(2, 5, 8, 10, 14)), 0)
                for col in (False, True)]
    assert adjusted == ['1/21', '1/21']
    return {'four_site_drive_matrix': drives, 'at_1_with_15_instead_of_7': adjusted}


def cases(s):
    changes = {mode or 'normal': {p: detailed(s, '12', p, mode) for p in ('12', '45', '46', '456')}
               for mode in ('', 'early', 'late', 'rescue', 'omit')}
    assert changes['early']['12'][1] == '-1/15' and changes['early']['46'][1] == '2/15'
    assert changes['normal'] == changes['late'] == changes['rescue']
    other = {p + '/' + q: detailed(s, p, q) for p, q in (
        ('124', '46'), ('46', '124'), ('12345', '12345'), ('124578', '12'),
        ('123457', '12'), ('13', '45'), ('13', '46'))}
    assert [x[-1] for x in other.values()] == [0, 1, 0, 1, 1, 0, 1]
    return {'after_12': changes, 'other': other}


if __name__ == '__main__':
    field = prepared()
    emit({'specific_cases': cases(field), 'controls': controls(field),
          'family': [family(c, m) for m in (1, 2, 3)
                     for c in (range(2, 6) if m < 3 else (3, 4))],
          'previous': old_cases(), 'all': all_pictures(field)})

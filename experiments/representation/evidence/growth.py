"""Order of ordinary admissions and a later use after balancing exposures."""
from collections import Counter
from itertools import combinations, permutations

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import (State, all_middle, bits, blank, change, changed_edges,
                   emit, force, frame, label, on, scale, totals, value)


PORTS = 'gxabcd'
H = ('bc', 'a', 'b', 'ac')
K = ('ac', 'b', 'a', 'bc')
FOIL = ('bc', 'ac', 'b', 'a')


def named(m):
    return label(m, PORTS)


def mask(s):
    return bits(*(PORTS.index(x) for x in s))


def response(s):
    low = all_middle(frame(s))
    assert low.pulses == 0
    return named(all_middle(frame(s, mask('x'))).pulses)


def six(order, policy='ordinary', start=2, gap=1):
    s = blank(6)
    inputs, pulses, drives, admissions, probes = [], [], [], [], []

    def contact(high=0, medium=0, admit=None, write=True):
        nonlocal s
        inputs.append((high, medium))
        nxt = frame(s, high, medium)
        if admit is not None:
            nxt = frame(s, high | (medium if admit else 0))
        s = nxt if write else State(nxt.pulses, s.loads)
        pulses.append(s.pulses)

    def clear():
        for _ in range(gap):
            contact()

    clear()
    for _ in range(start):
        contact(mask('xc'))
    clear()
    probes.append(response(s))
    doubles = len(order[0]) == len(order[1]) == 2
    for k, block in enumerate(order, 1):
        contact(mask('g'))
        drives.append(value(s, 1))
        if k == 2:
            second = frame(s, mask('g' + block), mask('x')).pulses & mask('x')
        override = None
        if policy == 'use_second' and k == 3:
            override = bool(second)
        if policy == 'open':
            override = True
        if policy == 'first_two':
            override = k <= 2
        if policy == 'always_two':
            override = k in ((1, 3) if doubles else (1, 2))
        if policy == 'sizes':
            override = k <= 2 or (k == 3 and doubles)
        contact(mask('g' + block), mask('x'), override, policy != f'omit_{k}')
        admissions.append(str((s.pulses >> 1) & 1))
        clear()
        probes.append(response(s))
    return (s, inputs, pulses,
            {'gates': ''.join(admissions), 'true_drives': drives,
             'probes': probes, 'terminal': probes[-1], 'pulses': [named(m) for m in pulses]})


def windows(stream, length):
    return Counter(tuple(stream[i:i + length]) for i in range(len(stream) + 1 - length))


def margins():
    tally = {}
    for gap in (1, 2, 4, 8):
        _, a, x, _ = six(H, gap=gap)
        _, b, y, _ = six(K, gap=gap)
        assert totals(x, 6) == totals(y, 6)
        for length in range(1, max(2, gap) + 1):
            assert windows(a, length) == windows(b, length)
            for pair in combinations(range(6), 2):
                r = bits(*pair)
                assert windows([m & r for m in x], length) == windows([m & r for m in y], length)
        tally[gap] = {'frames': len(x), 'lengths_through': max(2, gap),
                      'all_internal_frames_match': Counter(x) == Counter(y)}
    return tally


def six_check():
    rows = {}
    for order in permutations(H):
        s, _, _, run = six(order)
        always = six(order, 'always_two')[3]
        sized = six(order, 'sizes')
        fixed = six(order, 'first_two')[3]
        assert always['gates'].count('1') == 2 and always['terminal'] == run['terminal']
        assert sized[0] == s and sized[3] == run
        rows[' '.join(order)] = [run['gates'], run['terminal'], always['gates'],
                                always['terminal'], fixed['terminal']]
    policies = ('ordinary', 'use_second', 'omit_1', 'omit_2', 'open', 'sizes', 'always_two', 'first_two')
    controls = {name: {p: six(order, p)[3] for p in policies}
                for name, order in [('H', H), ('K', K), ('foil', FOIL)]}
    a, b = six(H)[0], six(K)[0]
    assert [sum(x) for x in a.loads] == [sum(y) for y in b.loads]
    patch = changed_edges(a, b)
    assert len(patch) == 6 and change(a, patch) == b
    assert change(b, changed_edges(b, a)) == a
    for name, expect, other in [('H', 'b', 'a'), ('K', 'a', 'b')]:
        r = controls[name]
        assert r['ordinary']['probes'] == ['-', '-', '-', expect, expect]
        assert r['omit_2']['terminal'] == other
        assert all(r[p]['terminal'] == '-' for p in ('open', 'use_second', 'omit_1'))
    assert controls['foil']['ordinary']['probes'][2] == '-'
    assert controls['foil']['always_two']['probes'][2] == 'ga'
    assert controls['foil']['first_two']['terminal'] == 'gab'
    shifted = {p: six(H, p, start=3)[3] for p in ('ordinary', 'sizes')}
    assert shifted['ordinary']['gates'] == '1110' and shifted['sizes']['gates'] == '1100'
    return {'controls': controls, 'three_initial_xc': shifted,
            'margins': margins(), 'swapped_links': [named(bits(*k)) for k in patch],
            'ordinary_gates_end_twice_gates_end_first_two_end': rows}


def transpose(i):
    return (i % 4) * 4 + i // 4


def pair_sets(col):
    return [bits(i, j) for i, j in combinations(range(16), 2)
            if (i % 4 == j % 4 if col else i // 4 == j // 4)]


def larger(col, omit=()):
    pulses = pair_sets(col)
    s = force(blank(16), pulses)
    stages = [s]
    for index, square in enumerate(([0, 1, 4, 5], [10, 11, 14, 15]), 1):
        s = frame(s, bits(*square))
        stages.append(s)
        mid = all_middle(s)
        s = State(mid.pulses, s.loads) if index in omit else mid
        stages.append(s)
        pulses.extend([bits(*square), s.pulses])
    end = pair_sets(not col) + [0]
    pulses.extend(end)
    stages.append(force(s, end))
    return stages, pulses


def probe(s, mask):
    cue = frame(s, mask)
    y = all_middle(cue)
    return {'drive_1': value(cue, 0), 'on': [i + 1 for i in on(y.pulses)]}


def larger_check():
    r, rp = larger(False)
    c, cp = larger(True)
    assert totals(rp, 16)[:16] == totals(cp, 16)[:16] and totals(rp, 16) != totals(cp, 16)
    assert Counter(rp[:25] + rp[26:27] + rp[28:]) == Counter(cp[:25] + cp[26:27] + cp[28:])
    assert rp[25:28:2] == [0xff00, 0xff] and cp[25:28:2] == [0xcccc, 0x3333]
    x, y = r[-1], c[-1]
    expected = [7 + int(i // 8 == (i % 4) // 2) for i in range(16)]
    for state in (x, y):
        assert [sum(row) for row in state.loads] == [v * scale(16) for v in expected]
    patch = changed_edges(x, y)
    assert change(x, patch) == y and change(y, changed_edges(y, x)) == x
    probes = [bits(2, 10), bits(2, 5, 6, 8, 10)]
    queries = probes + [bits(*(transpose(i) for i in on(p))) for p in probes]

    def traces(a, b):
        return {','.join(str(i + 1) for i in on(p)): [[probe(s, p), probe(t, p)]
                                                      for s, t in zip(a, b, strict=True)]
                for p in queries}

    def differs(a, b, p):
        return 1 in probe(a, p)['on'], 1 in probe(b, p)['on']

    assert [differs(s, t, probes[1]) for s, t in zip(r, c, strict=True)] == [(False, False)]*4 + [(False, True)]*2
    assert [differs(x, y, p) for p in queries] == [(False, True)]*2 + [(True, False)]*2
    omit_runs = {}
    for omit in ((1,), (2,), (1, 2)):
        a, b = [larger(col, omit)[0][-1] for col in (False, True)]
        assert (a == b) == (len(omit) == 2)
        omit_runs[str(omit)] = {'equal_cleared_states': a == b, 'last': traces([a], [b])}

    # Pairs including 1 can write to row 1 at query time. Run the field.
    pair_cases = {}
    for i, j in combinations(range(16), 2):
        p = bits(i, j)
        aa, bb = [all_middle(frame(s, p)).pulses for s in (x, y)]
        pair_cases[f'{i + 1},{j + 1}'] = [aa, bb]
    full = sum(a != b for a, b in pair_cases.values())
    at1 = sum((a ^ b) & 1 for a, b in pair_cases.values())
    # With 1 omitted from the cue its row is untouched. This is precisely
    # the same comparison as the actual response at 1 in the all-middle step.
    classes = Counter()
    first = {}
    for p in range(0, 1 << 16, 2):
        def fires(s):
            row = s.loads[0]
            return p.bit_count() * sum(row) > 15 * sum(row[i] for i in on(p))
        then = fires(r[0]) != fires(c[0])
        now = fires(x) != fires(y)
        classes[p.bit_count(), then, now] += 1
        if now and not then:
            first.setdefault(p.bit_count(), [i + 1 for i in on(p)])
    assert min(first) == 5
    return {'ordinary': traces(r, c), 'omit': omit_runs, 'links_changed': len(patch),
            'different_full_vs_site1': [full, at1], 'pair_masks': pair_cases,
            'size_distinguishes_early_late_frequency': [list(k) + [v] for k, v in sorted(classes.items())],
            'first_new_cue_by_size': first}


if __name__ == '__main__':
    emit({'six': six_check(), 'sixteen': larger_check()})

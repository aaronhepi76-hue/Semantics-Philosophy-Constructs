"""Independent replay of images A, B and the seven-position ring at fb490b6.

The examiner supplies the exposures, gates and comparison classes. Check the
two responses after each forced cue, including the singleton in repairs.md.
Agreement cannot distinguish the field from a switch with the same responses.
"""
import json
from fractions import Fraction
from itertools import combinations, product
from math import lcm


def drives(sites, history, pulse):
    """Sum over past frames, including the latest pulse. No link table needed."""
    groups = [g for g in (*history, pulse) if len(g) >= 2]
    scale = lcm(*(len(g) - 1 for g in groups))
    d = len(sites) - 1
    total = dict.fromkeys(sites, 0)
    for g in groups:
        # Each member gained one row unit, shared among its other group members.
        part = scale // (len(g) - 1)
        hits = len(g & pulse)
        for i in g:
            own = i in pulse
            total[i] += scale * (len(pulse) - own) - d * part * (hits - own)
    return {i: Fraction(x, d * scale) for i, x in total.items()}


def positive(values):
    return {i for i, x in values.items() if x > 0}


def pairs(sites):
    return [set(p) for p in combinations(sites, 2)]


def nine():
    sites = range(1, 10)
    top = {1, 2, 3}
    columns = [range(i, 10, 3) for i in sorted(top)]
    choices = [[set()] + pairs(c) for c in columns]
    exposure = [set.union(*parts) for parts in product(*choices)]
    assert len(exposure) == len(set(map(frozenset, exposure))) == 64
    assert all(sum(i in g for g in exposure) == 32 for i in sites)
    for pair in pairs(sites):
        hits = [g for g in exposure if pair <= g]
        same = any(pair.issubset(c) for c in columns)
        assert len(hits) == 16 and (pair in hits) == same
        load = sum(Fraction(1, len(g) - 1) for g in hits)
        assert load == (Fraction(24, 5) if same else Fraction(56, 15))

    result = {}
    for name, example in [('A', {1, 2}), ('B', {1, 3})]:
        prepared = exposure + [example, example]
        full, restricted, queries = [], [], []
        for cue in pairs(range(4, 10)):
            label = ''.join(map(str, sorted(cue)))
            covered = {(i - 1) % 3 + 1 for i in cue}
            first = positive(drives(sites, prepared, cue))
            omitted = {i for c in columns if cue.isdisjoint(c) for i in c}
            assert first == omitted, (name, cue, first)
            second = positive(drives(sites, prepared + [cue], first))
            if 1 in second:
                full.append(label)
            assert (1 in second) == (covered <= example), (name, cue, second)
            if len(covered) == 2:
                gated = first & top
                assert gated == top - covered
                last = positive(drives(sites, prepared + [cue], gated)) & {1}
                assert (1 in last) == (covered == example), (name, cue, gated)
                queries.append((cue, gated, last))
                if last:
                    restricted.append(label)
        assert '47' in full and len(queries) == 12
        for prior, (cue, gated, last) in product(queries, repeat=2):
            after = prepared + list(prior)
            assert positive(drives(sites, after, cue)) & top == gated
            assert positive(drives(sites, after + [cue], gated)) & {1} == last
        result[name] = dict(full=full, restricted=restricted)
    return result


def second_mask(example, cue, first):
    """Direct column calculation for B, independently of the exposure list."""
    triple = example | {15}
    answer = set()
    for i in range(18):
        others = first - {i}
        row = 2 * (i < 15) + (i in triple)
        load = sum(j < 15 and j % 5 == i % 5 for j in others) if i < 15 else 0
        if i in triple:
            load += Fraction(len(others & triple), 2)
        if i in cue and len(cue) >= 2:
            row += 1
            load += Fraction(len(others & cue), len(cue) - 1)
        if i in first and len(first) >= 2:
            row += 1
            load += 1
        if len(others) * row > 17 * load:
            answer.add(i)
    return answer


def outside():
    # Visual rows 0..4, 5..9, 10..14. Output 15, spares 16 and 17.
    sites = range(18)
    exposure = [p for c in range(5) for p in pairs(range(c, 15, 5))]
    maxima = [0] * 6
    checked = ties = passed = 0
    for example in pairs(range(5)):
        prepared = exposure + [example | {15}]
        for bits in range(1024):
            cue = {5 + i for i in range(10) if bits & (1 << i)}
            t = len(cue)
            covered = {i % 5 for i in cue}
            a = drives(sites, prepared, cue)
            first = positive(a)
            expected = {15} if t else set()
            for i in range(15):
                hits = len(cue & {i % 5 + 5, i % 5 + 10})
                if i in cue:
                    # A singleton writes nothing. Its only active site ties.
                    drive = 0 if t == 1 else 3 * (t - 1) - 17 * hits
                    if t == 1:
                        assert a[i] == 0
                        ties += 1
                else:
                    drive = (2 + (i in example)) * t - 17 * hits
                if drive > 0:
                    expected.add(i)
            assert first == expected, (example, cue, first, expected)
            b = drives(sites, prepared + [cue], first)
            second = positive(b)
            assert second == second_mask(example, cue, expected), (example, cue, second)
            m = len(first - {15})
            e = len(first & example)
            maxima[len(covered)] = max(maxima[len(covered)], m)
            assert b[15] == (Fraction(2 * m, 17) - 1 - Fraction(e, 2) if m else 0)
            assert (15 in second) == (covered == example), (example, cue, b[15])
            checked += 1
            passed += 15 in second
    assert (checked, ties, passed) == (10240, 100, 90)
    assert maxima == [0, 12, 9, 6, 5, 5]

    # A doubled column of the example, with only the site count changed.
    prepared = exposure + [{0, 1, 15}]
    cue = {5, 10}
    outputs = []
    for spares in range(3):
        sites = range(16 + spares)
        first = positive(drives(sites, prepared, cue))
        outputs.append(drives(sites, prepared + [cue], first)[15])
    assert outputs == [Fraction(1, 10), 0, Fraction(-3, 34)]
    return dict(images=checked, passes=passed, singleton_ties=ties,
                max_visual_by_columns=maxima, drive_by_spares=list(map(str, outputs)))


def ring():
    visual = set(range(7))
    sites = range(9)
    r, s = 7, 8
    bases = [visual - {0, 1, 2}, {0, 2, 4}, {0, 3, 6}]
    result = {}
    for factor, distance in [(1, 2), (2, 3)]:
        pictures = [{factor * (i + k) % 7 for i in base}
                    for base in bases for k in range(7)] * 2
        prepared = pictures + [{i, s} for i in range(7)] * 5 + [{r, s}]
        equal = [pair for group in prepared for pair in pairs(group)]
        passed = []
        for i, j in combinations(range(7), 2):
            cue = {i, j}
            assert sum(cue <= g for g in pictures) == 8 and cue not in pictures
            first = positive(drives(sites, prepared, cue)) & visual
            expected = {k for k in visual if {(k - factor) % 7, (k + factor) % 7} == cue}
            assert first == expected, (factor, cue, first)
            second = positive(drives(sites, prepared + [cue], first))
            assert (r in second) == (min(j - i, 7 - j + i) == distance)
            if r in second:
                passed.append(f'{i}{j}')
            without = prepared[:-1]
            assert positive(drives(sites, without, cue)) & visual == first
            assert drives(sites, without + [cue], first)[r] == 0
            assert not positive(drives(sites, equal, cue)) & visual
        assert len(passed) == 7
        result[f'factor_{factor}'] = passed
    return result


if __name__ == '__main__':
    print(json.dumps(dict(nine=nine(), outside=outside(), ring=ring()),
                     separators=(',', ':')))

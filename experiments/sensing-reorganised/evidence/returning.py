"""Continued equal intensity, loss and restoration, and matched row totals."""
from itertools import combinations, permutations

from field import State, scale
from world import common, full, give, name, sites


def follow(base, length, law='share'):
    path = [base]
    for _ in range(length):
        path.append(common(path[-1], law))
    return path


def record(path):
    return [name(s.pulses) for s in path]


def expected(n, g, first, d, t, fixed=False):
    if not t:
        return first
    if d == 0:
        return 0
    if d < 0:
        return full(n) ^ g if t % 2 else g
    length = {6: 10, 8: 2}[n]
    if t == 1:
        return g ^ first
    if fixed or t <= length + 1:
        return g
    return first if t % 2 == 0 else g ^ first


def uninterrupted(base, n, groups, d, counts):
    examples = {}
    length = {6: 10, 8: 2}[n]
    for g in groups:
        paths = {}
        for i in sites(g):
            cue = 1 << i
            start = give(base, cue)
            path = follow(start, 32)
            fixed = follow(start, 32, 'fixed')
            for t in range(33):
                assert path[t].pulses == expected(n, g, cue, d, t)
                assert fixed[t].pulses == expected(n, g, cue, d, t, True)
            paths[i] = path
            counts['uniform_32_steps'] += 1
            if i in (0, 1):
                examples['cue_' + str(i+1)] = record(path)
                if i == 0:
                    examples['fixed'] = record(fixed)
            if d > 0:
                erased = follow(State(path[1].pulses, base.loads), 31)
                assert all(s.pulses == (g if t <= length+1 else 0)
                           for t, s in enumerate(erased) if t > 0)
                counts['erase_first_update'] += 1
                if i == 0:
                    examples['erase_new_loads_at_1'] = record([start] + erased)
        for i, j in permutations(sites(g), 2):
            a, b = paths[i], paths[j]
            if d <= 0:
                assert a[1:] == b[1:]
                counts['ordered_coalesced'] += 1
                continue
            assert all(p != q for p, q in zip(a, b))
            assert [t for t in range(33) if a[t].pulses == b[t].pulses] == list(range(2, length+2))
            assert a[2].pulses == b[2].pulses
            x = State(a[2].pulses, b[2].loads)
            y = State(x.pulses, a[2].loads)
            assert follow(x, 30) == b[2:] and follow(y, 30) == a[2:]
            counts['ordered_swaps_at_2_and_restores'] += 1
            # A third cue is the same in the two histories, and was a peer in both.
            for k in sites(g ^ (1 << i) ^ (1 << j)):
                found = []
                for u in range(1, length+1):
                    off = [common(give(path[1+u])) for path in (a, b)]
                    assert off[0].loads != off[1].loads
                    assert not any(s.pulses for s in off)
                    seen = [common(give(s, 1 << k)).pulses for s in off]
                    if seen[0] != seen[1]:
                        assert seen == [1 << i, 1 << j]
                        found.append(u)
                    else:
                        assert seen == [g ^ (1 << k)]*2
                    counts['ordered_interruptions'] += 1
                assert found == ([8, 9, 10] if n == 6 else [1, 2])
                examples['reveal_with_third_member_after_full_steps'] = found
            if i == 0 and j == 1:
                examples['later_alone_base_exchange_restore'] = [
                    name(follow(s, length)[-1].pulses) for s in (a[2], x, y)]
    return examples


def pairings(base, groups, counts):
    report = {}
    for g in groups:
        choices = {}
        for i, j in combinations(sites(g), 2):
            pair = (1 << i) | (1 << j)
            first = give(base, pair)
            second = common(first)
            assert second.pulses == g ^ pair and second == give(first, g ^ pair)
            cleared = give(second)
            choices[pair] = cleared
            row_sums = [sum(row)//scale(8) for row in cleared.loads]
            assert row_sums == [560 + (g >> k & 1) for k in range(8)]
            counts['first_pairs'] += 1
            for k in sites(g):
                third = give(cleared, 1 << k)
                assert third.loads == cleared.loads
                later = common(third)
                assert later.pulses == (g ^ pair if (pair >> k & 1) else pair)
                counts['pair_and_single'] += 1
                if name(pair) in ('12', '13') and k == 0:
                    report[name(pair)] = dict(second=name(second.pulses),
                                              after_1=name(later.pulses), totals=row_sums)
        assert len(set(choices.values())) == 3
        for a, b in permutations(choices, 2):
            current, donor = choices[a], choices[b]
            if a ^ b == g:
                assert current == donor
                continue
            changed = [(i, j) for i, j in combinations(range(8), 2)
                       if current.loads[i][j] != donor.loads[i][j]]
            assert len(changed) == 4
            def transplant(p, q):
                rows = [list(row) for row in p.loads]
                for i, j in changed:
                    rows[i][j] = rows[j][i] = q.loads[i][j]
                return State(p.pulses, tuple(tuple(row) for row in rows))
            moved = transplant(current, donor)
            restored = transplant(moved, current)
            assert moved == donor and restored == current
            assert [sum(r) for r in moved.loads] == [sum(r) for r in current.loads]
            for i in sites(g):
                result = [common(give(s, 1 << i)).pulses for s in (current, moved, restored)]
                assert result[0] == result[2] != result[1]
                counts['edge_exchange_and_restore_with_single'] += 1
    return report

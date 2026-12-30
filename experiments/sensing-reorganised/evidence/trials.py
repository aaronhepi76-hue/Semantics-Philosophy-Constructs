"""Compare the specified histories, fresh contacts, transfers and interventions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product

from field import State, blank, scale
from world import DELTA, D, common, experience, exposure, full, give, mask, name, sites


def sweep(n, groups, d, models, counts):
    """All active subsets, all masks at six sites, the uniform mask at eight."""
    out = {}
    a, b = groups
    for x in range(1 << n):
        after = give(models['share'], x)
        present = x.bit_count()
        prediction = 0
        for i in range(n):
            g = a if a >> i & 1 else b
            active = (x >> i) & 1
            h = (x & g).bit_count() - active
            k = present - active
            z = d*DELTA[n] * (h - F((n//2 - 1)*k, n-1))
            if active and k:
                z -= F(n - present, n-1)
            assert D(after, i) == z
            if z > 0:
                prediction |= 1 << i
            if not active:
                counts['silent_positions_on_uniform_step'] += 1
                if d == 1:
                    wrong = (z > 0) != (h > 0)
                    counts['positive_silent_positions'] += 1
                    counts['positive_any_peer_rule_fails'] += wrong
                    if max((x & g0).bit_count() for g0 in groups) <= 1:
                        assert not wrong
                        counts['positive_silent_positions_sparse'] += 1
                    elif wrong and 'dilution' not in out:
                        out['dilution'] = dict(strong=name(x), recipient=i+1, peers=h, D=str(z))
        for mid in (range(1 << n) if n == 6 else [full(n)]):
            nxt = give(after, mid=mid)
            assert nxt.pulses == prediction & mid
            counts['fresh_mask_combinations'] += 1
        other = give(models['shifted'], x, law='shifted')
        alt = common(other, law='shifted')
        assert (alt.pulses ^ prediction) & ~x == 0
        if n == 8:
            for i in sites(x):
                w = F(1, 5) if present in (5, 6) else 0
                assert D(other, i) - D(after, i) == w*(present-1)*(n-present)/(n-1)
            counts['shifted_changes_visible_result'] += alt.pulses != prediction
            if d == 1 and (x & a).bit_count() == 3 and (x & b).bit_count() == 2:
                i = sites(x & a)[0]
                assert D(after, i) == F(-8, 35) and D(other, i) == F(4, 35)
                out.setdefault('active_split', dict(strong=name(x), recipient=i+1,
                               D=[str(D(s, i)) for s in (after, other)],
                               outputs=[name(prediction), name(alt.pulses)]))
        if present == 1:
            for law in ('count', 'alone'):
                res = common(give(models[law], x, law=law), law=law)
                assert res.pulses == (prediction if n == 6 and law == 'alone' else 0)
            assert common(give(blank(n), x)).pulses == 0
            out.setdefault('single', {})[name(x)] = name(prediction)
    return out


def staged(groups, d, models, counts):
    examples = {}
    for left, right in product(*(permutations(sites(g)) for g in groups)):
        stages = list(zip(left, right))

        def positions(stage, bits):
            return sum(1 << i for j, i in enumerate(stages[stage]) if bits >> j & 1)

        def transfer(bits):
            return bits if d > 0 else (3 ^ bits if d < 0 and bits else 0)

        for bits in (0, 1, 2, 3):
            ans = [positions(1, transfer(bits)), positions(2, transfer(transfer(bits)))]
            x = positions(0, bits)
            for law, init in list(models.items()) + [('empty', blank(6))]:
                rule = 'share' if law == 'empty' else law
                first = give(init, high=x, law=rule)
                mid = give(first, mid=positions(1, 3), law=rule)
                last = give(mid, mid=positions(2, 3), law=rule)
                seen = [mid.pulses, last.pulses]
                assert seen == ([0, 0] if law in ('count', 'empty') else ans)
                if law == 'share':
                    counts['staged_pairs'] += 1
                    counts['reversed_wrong_middle_correct_final'] += d < 0 and bits in (1, 2)
                    examples.setdefault(name(x) if len(examples) < 4 else 'other',
                                        list(map(name, seen)))
    examples.pop('other', None)
    return examples


def selected():
    """Selected positions specified before the trial. Display numbers start at one."""
    partitions = [(mask('123'), mask('456')), (mask('145'), mask('236'))]
    histories = [sorted(experience(6, part, 1), key=lambda x: x & 3) for part in partitions]
    assert [x & 3 for x in histories[0]] == [x & 3 for x in histories[1]]
    a, b = [exposure(6, h) for h in histories]
    single = [give(s, 1) for s in (a, b)]
    report = dict(matched_pair_steps=len(histories[0]), first=[], cross=[])
    for i in (0, 1):
        x, alt = single[i], single[1-i]
        swap = State(x.pulses, alt.loads)
        assert swap == alt and not common(State(0, x.loads)).pulses
        restore = State(swap.pulses, x.loads)
        vals = [name(common(s).pulses) for s in (x, swap, restore)]
        assert vals == (['23', '45', '23'] if i == 0 else ['45', '23', '45'])
        report['first'].append(vals)
        home, away = (a, b) if i == 0 else (b, a)
        m = give(give(home, mask('2')), mid=mask('16'))
        alt_m = State(m.pulses, away.loads)
        assert alt_m == give(give(away, mask('4')), mid=mask('16'))
        restored = State(alt_m.pulses, home.loads)
        assert restored == m
        vals = [name(m.pulses)] + [name(give(s, mid=mask('35')).pulses)
                                   for s in (m, alt_m, restored)]
        assert vals == [('1', '6')[i], '3', '5', '3']
        report['cross'].append(vals)
    # The changed outside assignment has no path into the receiver.
    common_input = [give(a, 1), give(a, 1)]
    assert common(common_input[0]) == common(common_input[1])
    report['hidden_change'] = dict(output=name(common(common_input[0]).pulses),
                                   external_groups_for_1=[name(p[0] ^ 1) for p in partitions])

    def second(x):
        return give(give(a, x), mid=mask('25'))

    def third(s):
        return give(s, mid=mask('36'))

    m = second(1)
    block = State(m.pulses & ~mask('2'), m.loads)
    assert block == second(0)
    restore = State(m.pulses, block.loads)
    report['blocked_restored'] = [name(third(s).pulses) for s in (m, block, restore)]
    assert report['blocked_restored'] == ['3', '-', '3']
    both, just = second(mask('14')), second(mask('4'))
    manipulated = State(both.pulses & ~mask('2'), both.loads)
    assert manipulated.pulses == just.pulses == mask('5')
    assert all(manipulated.loads[i] == just.loads[i] for i in sites(mask('36')))
    assert {name((1 << i) | (1 << j)) for i, j in combinations(range(6), 2)
            if manipulated.loads[i][j] != just.loads[i][j]} == {'14', '25'}
    continuation = [third(s) for s in (manipulated, just)]
    assert all(s.pulses == mask('6') for s in continuation)
    ready = [give(give(s, mask('14')), mask('24')) for s in continuation]
    assert [D(s, 0) for s in ready] == [F(-2, 15), F(7, 15)]
    report['residue'] = dict(common='6', later_D=[str(D(s, 0)) for s in ready],
                             outputs=[name(give(s, mid=1).pulses) for s in ready])
    assert report['residue']['outputs'] == ['-', '1']
    return report

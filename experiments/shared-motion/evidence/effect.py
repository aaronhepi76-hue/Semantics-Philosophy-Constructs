"""Receiver check on the comparable films. All interventions are on copies."""
from collections import Counter
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pictures import films, S, T, NINE, FIRST
from views import run, grants
from motion import read, compare, describe, full

CODE = {'H': 1, 'V': 2, 'D': 3}


def altered(series, i, value):
    return series[:i]+(value,)+series[i+1:]


def diff(a, b):
    return [j for j in range(len(a)) if a[j] != b[j]]


def intervene(source, address, replacement, expected, totals):
    """Alter the records of exactly one contact. Read every contact."""
    pair = source['held']
    ordinary = source['required']
    changed = altered(pair, address, replacement)
    repaired = altered(changed, address, pair[address])
    assert repaired == pair
    after = compare(changed)
    before = compare(pair)
    restored = compare(repaired)
    assert before == ordinary == restored
    assert after[address] == expected
    assert diff(after, ordinary) == ([address] if ordinary[address] != expected else [])
    totals['before_comparison'] += 1
    totals['changed_binary'] += int(after != ordinary)
    category = describe(changed, source['timing']['permitted'])
    assert not set(diff(category, source['cases']))-{address}
    totals['changed_description'] += int(category != source['cases'])
    # A copy changed after the decision cannot redirect this already held result.
    already_held = ordinary
    reread = compare(pair)
    for impulse in (False, True):
        first = read(ordinary, impulse)
        second = read(after, impulse)
        assert first == read(restored, impulse) == read(already_held, impulse)
        assert first == read(reread, impulse)
        assert (second != first) == bool(impulse and after != ordinary)
        assert second[address] == bool(impulse and expected)
    return after[address], category[address]


def flip_output(held, i):
    change = altered(held, i, not held[i])
    restore = altered(change, i, held[i])
    for stimulus in (False, True):
        ordinary = read(held, stimulus)
        assert ordinary == read(restore, stimulus)
        assert diff(ordinary, read(change, stimulus)) == ([i] if stimulus else [])


def group(m, prior):
    k = 4*m
    trials, summary = {}, {}
    totals = Counter()
    for name, points in films(m).items():
        sites, links, choices, named, relative = run(points, prior, k, shuffle=True)
        pos = (sites.index(S), sites.index(T))
        e = links.index(pos if not prior else pos[::-1])
        assert named['held'][e] == relative['held'][e]  # central step horizontal
        ok = named['whole'][0]
        assert ok == (name == 'straight')
        assert [x['required'][e] for x in [named, relative]] == [name in ('old2','HV','VH')]*2
        for version in named, relative:
            flip_output(version['required'], e)
            flip_output(version['whole'], pos[0])
            totals['contact_flip_and_restore'] += 1
            totals['site_flip_and_restore'] += 1
        # Ordinary recalculation from an unchanged original input.
        assert full(len(sites), links, k, **grants(sites, links)[0]) == named
        trials[name] = (e, named, relative)
        summary[name] = dict(sites=len(points), contacts=len(links), movements=len(choices),
                             whole=ok, earlier_then_later=named['held'][e],
                             required=named['required'][e], annotation=named['cases'][e])
        if name in NINE:
            key = name[::-1] if prior else name
            assert named['held'][e] == tuple(CODE[c] for c in key)
            assert not named['timing']['permitted'] >> e & 1
        totals['films'] += 1
        totals['checked_movements'] += len(choices)
        totals['sites'] += len(sites)
        totals['contacts'] += len(links)

    # With the s/t positions of the receiver fixed, vary the report at either
    # end alone using a value actually reached in a preparation with that one
    # side changed. Use all nine preparations as starting points.
    crossed = {}
    for name in NINE:
        e = trials[name][0]
        by_end = {}
        for axis in (0, 1):
            outcomes = []
            for letter in 'HVD':
                donor = letter+name[1] if axis == 0 else name[0]+letter
                j = trials[donor][0]
                loc = axis ^ prior
                both = []
                for source, ref in zip(trials[name][1:], trials[donor][1:]):
                    a, b = source['held'][e], ref['held'][j]
                    assert a[1-loc] == b[1-loc]
                    pair = altered(a, loc, b[loc])
                    assert pair == b
                    outcome = intervene(source, e, pair, donor in ('HV', 'VH'), totals)
                    assert outcome == (ref['required'][j], ref['cases'][j])
                    both.append(outcome)
                assert both[0] == both[1]
                outcomes.append(int(both[0][0]))
            by_end['st'[axis]] = outcomes
        crossed[name] = by_end

    for left in FIRST[:3]:
        for right in FIRST[:3]:
            e, j = trials[left][0], trials[right][0]
            for source, ref in zip(trials[left][1:], trials[right][1:]):
                assert source['held'][e][prior] == ref['held'][j][prior]
                intervene(source, e, ref['held'][j], right == 'old2', totals)
    line, curve = summary['straight'], summary['bent']
    for key in ('earlier_then_later', 'annotation', 'required'):
        assert line[key] == curve[key]
    assert line['whole'] and not curve['whole']
    return dict(scale=m, earlier_parity=prior, K=k, cases=summary,
                totals=totals, interventions=crossed)


def study():
    rows = [group(m, prior) for m in (3, 5, 9) for prior in (0, 1)]
    head = rows[0]['interventions']
    assert all(row['interventions'] == head for row in rows)
    for row in rows:
        row.pop('interventions')
    return dict(
        key='Bits H=1 and V=2. Sets use their sum. Retained conditions are read by a new '
            'absent and present pulse. Before-comparison interventions include unchanged '
            'controls, both kinds of access, and the first three earlier films. Each named '
            'case uses all contacts, local gates and a shuffled recheck. Numerical survey '
            'totals omit repeats. The crossing table applies to all scales, role orders and '
            'receivers. Each row gives the required bit after changing the report held '
            'at the step on the s or t side to the H, V or D report respectively.',
        crossings=head, groups=rows)


if __name__ == '__main__':
    print(json.dumps(study(), indent=2))

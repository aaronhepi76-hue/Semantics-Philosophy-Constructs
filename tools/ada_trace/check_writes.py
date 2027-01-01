"""Independent finite tables and selected old results. No Ada program imported."""
import csv
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOTALS = Counter()


def records(x):
    # Select arbitrary subsets of all offered positions without considering
    # the old register. Calculate the contents from the most recent choice.
    offers = {i: x[i - 2] for i in range(2, len(x)+1) if x[i-1] != x[i-2]}
    by_record = defaultdict(set)
    for bits in product((False, True), repeat=len(offers)):
        chosen = tuple(j for j, bit in zip(offers, bits) if bit)
        r = tuple(offers.get(max((j for j in chosen if j <= i), default=0))
                  for i in range(1, len(x)+1))
        by_record[r].add(chosen)
    return offers, by_record


def check(n, t):
    maximum = max(0, t//2 - 1)
    largest = [0, 0]
    for x in product(range(n), repeat=t):
        offers, groups = records(x)
        for r, alternatives in groups.items():
            TOTALS['records'] += 1
            TOTALS['write_sets_for_given_deliveries'] += len(alternatives)
            forced = {i for i in range(2, t+1) if r[i-1] != r[i-2]}
            free = [i for i,y in offers.items() if y == r[i-2]]
            expected = {tuple(sorted(forced.union(j for j, b in zip(free, bits) if b)))
                        for bits in product((False, True), repeat=len(free))}
            assert expected == alternatives
            assert len(free) <= maximum
            last = max(forced, default=0)
            options = [last] + [i for i in free if i > last]
            assert set(options) == {max(w, default=0) for w in alternatives}
            largest[0] = max(largest[0], len(alternatives))
            largest[1] = max(largest[1], len(options))
            pair, counter = {}, {}
            for w in alternatives:
                answer = max(w, default=0)
                label = max(1, answer//2)
                assert pair.setdefault(label, answer) == answer
                since = 0
                for i in offers:
                    if i in w:
                        since = 0
                    elif r[i-2] == offers[i]:
                        since += 1
                assert counter.setdefault(since, answer) == answer
                assert options[-1-since] == answer
                assert 0 <= since <= maximum and 1 <= label <= maximum+1
                # Sender receives only numbered writes. Each pair can
                # contain at most one free choice. Other writes are forced.
                rebuilt = set(forced)
                for start in range(4, t+1, 2):
                    group = {start, start+1}
                    parity = len(group.intersection(w)) % 2
                    optional = group.intersection(free)
                    assert len(optional) <= 1
                    if parity != len(group.intersection(forced)) % 2:
                        assert len(optional) == 1
                        rebuilt.update(optional)
                assert rebuilt == set(w)
    assert largest == [2**maximum, maximum+1], (n,t,largest)
    TOTALS['lengths_by_alphabet'] += 1
def interventions():
    offers, groups = records(tuple(map(int,'010101')))
    r = (None,0,0,0,0,0)
    assert {(2,4),(2,6)} <= groups[r]
    assert all(tuple(offers[i] for i in w)==(0,0) for w in ((2,4),(2,6)))
    for old, offered, substitute in product([None, 0, 1, 2], range(3), [None, 0, 1, 2]):
        # Permission on. The rival commits only when a write changes content.
        for current in (old, substitute):
            ordinary = offered
            rival = offered if current != offered else current
            assert ordinary == rival
        after = offered if old != offered else substitute
        assert (after != offered) == (old == offered and offered != substitute)


def saved():
    scope = ROOT/'experiments/occasions/evidence'
    with (scope/'messages.csv').open(newline='') as f:
        selected = {r['case']: r for r in csv.DictReader(f) if r['F'] == r['A'] == r['B'] == '0'}
    for case, delivery, counter in [('Fresh','0','2'), ('Copy','0','2'), ('Continue','','1')]:
        r = selected[case]
        assert (r['mark_after_8'],r['delivered_at_8'],r['age_after_8']) == ('0',delivery,counter)
    results = json.loads((scope/'renewal.json').read_bytes())
    for case, held in [('ordinary',0),('changed_first_delivery',1)]:
        row = results[case]['00']
        assert [(row[k][1]['delivered'],row[k][1]['held']) for k in ('Every','Changes')] == [(0,0),(None,held)]
    for case, ages in [('ordinary',[2,1]), ('changed_first_delivery',[1,1])]:
        assert [results[case]['00'][path][1]['age'] for path in ('Every','Changes')] == ages
    record = results['ordinary_third_high']
    assert [record[k][-1]['record'][0][0][1][0][-1] for k in ('Every','Changes')] == [2,1]
    movement = json.loads((ROOT/'experiments/private-inlets/evidence/movement.json').read_bytes())
    assert [movement[k]['destinations'] for k in ('first','between')] == [[22,12],[22,11]]


if __name__ == '__main__':
    saved()
    interventions()
    for letters, high in ((2,10), (3,7), (4,6)):
        for length in range(1, high+1):
            check(letters, length)
    print(dict(TOTALS))

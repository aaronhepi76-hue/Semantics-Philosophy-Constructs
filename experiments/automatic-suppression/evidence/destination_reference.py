"""Ordinary complete blocks, using the proposals at 9de702f.

Store the multiset of joint responses. Each occurrence containing i adds
one unit to i's total and splits it among the other members of the group.
Project these occurrences directly onto a cue, in twelfths of drive.
No row of connection strengths or other implementation is needed.
"""
from collections import Counter
from fractions import Fraction
from functools import cache, lru_cache
from itertools import combinations, product
import json


SITES = '123456789ohjl'
COLUMNS = ('147', '258', '369')
START = {'A': '12', 'B': '15', 'C': '13'}
K = (0, 1, 2, 3, 8, 12, 13, 14, 15, 16, 17, 22, 24, 30, 42, 60)
G = '235678j'
TAILS = {'K RR GG': (G, G), 'H': (G, G),
         'four': ('j6', 'j5678hl', G, G),
         'six': ('j6', 'j6', G, G, G, G),
         '134h': ('456', G, G), '1349': ('456', G, G)}


def columns(pair):
    return {col for col in COLUMNS if set(col).intersection(pair)}


PICTURES = tuple(x+y for x, y in combinations(SITES[:9], 2)
                 if len(columns(x+y)) == 2)
TARGET = {case: {p for p in PICTURES if columns(p) == columns(first)}
          for case, first in START.items()}
M58 = {p for p in PICTURES if '5' in p or '8' in p}


def preparation():
    choices = [[''] + [x+y for x, y in combinations(col, 2)] for col in COLUMNS]
    groups = Counter(''.join(sorted(''.join(sets))) for sets in product(*choices))
    del groups['']  # Empty and singleton frames write nothing.
    for site in 'hjl':
        for digit in SITES[:9]:
            groups[digit+site] += 5
    groups['oh'] += 1
    return groups


PREP = preparation()


@cache
def term(group, seen):
    return len(seen) - Fraction(12 * len(set(group).intersection(seen)), len(group)-1)


@cache
def initial(site, seen):
    return sum(count * term(g, seen) for g, count in PREP.items() if site in g)


@lru_cache(32768)
def projection(site, seen, additions):
    return initial(site, seen) + sum(n * term(g, seen) for g, n in additions)


def drive12(history, site, previous):
    seen = ''.join(sorted(previous.replace(site, '')))
    relevant = tuple((g, n) for g, n in history.items() if site in g)
    return projection(site, seen, relevant)


def frame(history, high, middle='', previous=''):
    fired = high + ''.join(i for i in middle if drive12(history, i, previous) > 0)
    if len(fired) > 1:
        history[''.join(sorted(fired))] += 1
    return fired


def senders(history, picture, mode):
    return frame(history, '' if mode == 'K RR GG' else '58', '2o', frame(history, picture))


def block(history, mode):
    incoming = senders(history, '13', mode)
    frame(history, '', '4j', incoming)
    if mode == 'K RR GG':
        for _ in range(2):
            frame(history, '58', 'o', frame(history, '13'))
    w = None
    if mode in ('134h', '1349'):
        cue = frame(history, mode)
        w = drive12(history, 'j', cue)
        old = history['6j']
        frame(history, '6', 'j', cue)
        assert history['6j'] - old == int(w > 0)
    for group in TAILS[mode]:
        frame(history, group)
    return w


def begin(case, k, mode):
    history = Counter()
    picture = frame(history, START[case])
    first = frame(history, '', SITES, picture)
    assert first == ('258o' if case == 'C' else '369o'), (case, first)
    for _ in range(k):
        incoming = senders(history, '13', 'K RR GG')
        frame(history, '', '4j', incoming)
    if mode != 'K RR GG':
        for pair in ('45', '46', 'j6'):
            frame(history, pair)
    return history


def probe(history, mode):
    """Keep the two writes on each copy when changing the incoming pulses."""
    outlet, destination = set(), set()
    offered, named = {}, {}
    for pair in PICTURES:
        fork = history.copy()
        actual = senders(fork, pair, mode)
        fixed = actual.replace('2', '').replace('o', '')
        for two, o in product(('', '2'), ('', 'o')):
            test = fork.copy()
            arrival = fixed + two + o
            d = drive12(test, 'j', arrival)
            recipients = frame(test, '', '4j', arrival)
            assert test['4j'] - fork['4j'] == int('j' in recipients), (mode, pair, arrival)
            # Neither the picture nor the sender group includes j.
            stored = offered.setdefault((two, o), d)
            assert stored == d
            if pair == '13':
                named[two+o] = recipients
            if arrival == actual:
                if o:
                    outlet.add(pair)
                if 'j' in recipients:
                    destination.add(pair)
                if pair == '13':
                    named['actual'] = two+o
    return outlet, destination, offered, named


def prediction(mode, case, k, t):
    """Calculate proposed drives independently of the groups actually written."""
    c = int(case == 'C')
    total = 45 + int(mode != 'K RR GG') + c * (k+t)
    total += {'four': 4, 'six': 6}.get(mode, 2) * t
    if not c:
        if mode == '134h':
            total += t
        if mode == '1349':
            total += max(0, t-15)
    q2 = total - 60 - (8 if mode == 'six' else 4) * t
    q58 = q2 - (2*t if mode == 'four' else 0)
    return {(b, u): len(u)*total + len(b)*q2 + (0 if mode == 'K RR GG' else 2*q58)
            for b, u in product(('', '2'), ('', 'o'))}


def expected_w(mode, case, k, t):
    if mode not in ('134h', '1349'):
        return None
    base = 4 if mode == '134h' else -56
    if case == 'C':
        return base - 8 - 4*t - 8*k
    prior = t if mode == '134h' else max(0, t-15)
    return base + 4*t + 4*prior


def inspect(mode, case, k, t, history):
    outlet, destination, offered, named = probe(history, mode)
    key = mode, case, k, t
    assert offered == prediction(*key), (key, offered, prediction(*key))
    delayed = k > (3*t if mode == 'K RR GG' else t)
    extra = M58 if case == 'C' and delayed else set()
    assert outlet == TARGET[case] | extra, (key, outlet)
    if case != 'C':
        lost = set()
        if mode in ('H', '1349'):
            if case == 'B' and t >= 3:
                lost = {'12', '24'}
            if case == 'A' and t >= 4:
                lost = {'24'}
            if t >= 9:
                lost = TARGET[case]
            # A proposed extension of H's continuing silence to 1349 failed.
            # After 15 blocks 12D_j(58o) = t-27, while 12D_j(258o) = -56.
            if mode == '1349' and t >= 28:
                lost = {'12', '24'}
        assert destination == TARGET[case] - lost, (key, destination)
    actual = named['actual']
    assert actual == dict(A='', B='2', C='2o')[case], (key, named)
    assert named[actual] == dict(A='', B='4', C='4j')[case], (key, named)
    two_needed = case != 'B' or '4' not in named['']
    o_needed = case != 'C' or 'j' not in named['2']
    transfer = all((d > 0) == bool(u) for (_, u), d in offered.items())
    w = block(history, mode)
    assert w == expected_w(*key), (key, w, expected_w(*key))
    return (outlet == TARGET[case], destination == TARGET[case],
            transfer, two_needed, o_needed)


def intervals(flags):
    """Inclusive runs. A trailing + extends to the end of this finite scan."""
    out = []
    for t, ok in enumerate(flags):
        if ok and (not t or not flags[t-1]):
            start = t
        if ok and (t+1 == len(flags) or not flags[t+1]):
            out.append(f'{start}+' if t+1 == len(flags) else f'{start}-{t}')
    return ','.join(out) or '-'


def scan(mode, k, last):
    histories = {case: begin(case, k, mode) for case in START}
    results = []
    for t in range(last+1):
        cases = [inspect(mode, case, k, t, history) for case, history in histories.items()]
        combined = tuple(map(all, zip(*cases)))
        exact_o = k <= (3*t if mode == 'K RR GG' else t)
        cutoff = {'K RR GG': k-15, 'four': 3*k-42}.get(mode, k-14)
        follows = t >= cutoff and (mode not in ('H', '1349') or t == 0)
        exact_j = exact_o and (t <= 2 if mode in ('H', '1349') else follows)
        expected = exact_o, exact_j, follows, True, t >= cutoff
        assert combined == expected, (mode, k, t, combined, expected)
        results.append((*combined, all(combined)))
    return [intervals(flags) for flags in zip(*results)]


def examples():
    sample = {'t': [0, 1, 3, 9, 14, 15, 16, 27, 28, 30]}
    for mode in ('1349', '134h'):
        b, c = begin('B', 0, mode), begin('C', 0, mode)
        rows = []
        for t in range(max(sample['t']) + 1):
            _, j, offered, _ = probe(b, mode)
            old = b['6j']
            wb, wc = block(b, mode), block(c, mode)
            if t in sample['t']:
                rows.append((wb, wc, b['6j']-old, offered['2', 'o'],
                             offered['', 'o'], len(j ^ TARGET['B'])))
        labels = ('12D_j on W in B', '12D_j on W in C', 'j6 written in B',
                  '12D_j on offered 258o in B', '12D_j on offered 58o in B',
                  'actual wrong pictures at j in B')
        sample[mode] = {name: ' '.join(map(str, values))
                        for name, values in zip(labels, zip(*rows))}
    return sample


def main():
    assert len(PICTURES) == 27 and PREP['4j'] == 5
    ends = [max(28, k, 3*k-36)+2 for k in K]
    record = {
        'scope': 'Ordinary histories. Fresh copies at complete block boundaries, including t=0.',
        'windows': 'Inclusive t by k in order. + through the tested end only. - means none.',
        'criteria': {
            'o': 'All 27 column comparisons at o in A, B and C',
            'j': 'All 27 column comparisons at j in A, B and C',
            'transfer': 'j follows both offered o values at either 2, in A, B and C',
            'B': 'On 13 in B, 4 responds and cutting 2 prevents it',
            'C': 'On 13 in C, j responds and cutting o prevents it',
            'all': 'All five criteria together'},
        'k': list(K), 'last_t': ends,
        'pictures_in_scan': sum(t+1 for t in ends)*len(TAILS)*len(START)*len(PICTURES),
        'failed_extension': ('Applying H silence from t=9 onward to 1349 failed at '
                             'A k=22 t=28. With 1349, seven responses return in A and B '
                             'at t=28. Only 12 and 24 still fail there.'),
        'W in block t+1 and fresh probes at boundary t, k=0': examples(),
    }
    for mode in TAILS:
        rows = [scan(mode, k, end) for k, end in zip(K, ends)]
        record[mode] = {name: ' '.join(values)
                        for name, values in zip(record['criteria'], zip(*rows))}
    print(json.dumps(record, indent=2))


if __name__ == '__main__':
    main()

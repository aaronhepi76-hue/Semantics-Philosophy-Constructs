"""Check saved series 24 by enumerating observationally equal histories.

Run with Python 3.11+, -ISB and the study directory as sole argument.
This checks values. Execution order requires a separate source audit.
"""
from collections import Counter, defaultdict
from functools import cache
from gzip import open as gzopen
from itertools import permutations, product
import json
from pathlib import Path
import sys


def check(actual, expected, location):
    def encode(x):
        return json.dumps(x, sort_keys=True, separators=(',', ':'))
    if encode(actual) != encode(expected):
        raise ValueError(f"mismatch at {location}")


def rows(path):
    with gzopen(path, 'rt', encoding='utf-8') as f:
        for line in f:
            yield json.loads(line)


R = ('aaB', 'abA', 'baB', 'bbA')
T = ('aAabBaBaA', 'aAabBbAaA', 'aAbbBaBaA', 'aAbbBbAaA')
I = range(4)
PAIRS = ('aA', 'bB')
LABELS = [''.join(c) for c in product('ab', repeat=5)][:18]
F = [['aaaaaaaaab' + label + 'b', 'BBBBBBBBBB'] for label in LABELS]
CODES = [[k//2, k%2] for k in I]


def framed(h, w):
    return F[h][0] + w + F[h][1]


def short_reduction(s):
    # All maximal paths must end here, since the two pairs cannot overlap.
    while 'aA' in s or 'bB' in s:
        s = s.replace('bB', '').replace('aA', '')
    return s


def short_archive(d):
    expected = [[w, int(not short_reduction(w))] for n in range(1, 5)
                for chars in product('abAB', repeat=n) for w in [''.join(chars)]]
    groups = defaultdict(list)
    for name, w, prior, bit, count in rows(d / '16-stream.jsonl.gz'):
        if len(w) <= 4:
            groups[name].append([w, bit])
    check(dict(groups), dict(plain=expected, extended=expected), 'archive through length 4')
    primitive = [w for w, bit in expected if bit and not any(
        v in w and v != w for v, b in expected if b)]
    check(primitive, PAIRS, 'elementary positive words')
    check([short_reduction(w) for w in T], R, 'raw residues')
    check([dict(expected)[w] for w in R], [0]*4, 'bare contacts')
    check([w[2]+w[5:7] for w in T], R, 'position-only alternative')
    check(json.loads((d / '24-supply.json').read_text()),
          dict(raw=T, stock=primitive, first=F[:2], later=F[2:]), '24-supply')
    return set(dict(expected))


def law_check(archive):
    # The union covers all calibration assignments and all potential
    # positives in all sixteen later contexts. Subsets inherit these checks.
    words = {framed(h, w) for h in range(18) for w in R}
    assert len(words) == 72 and not words.intersection(archive)
    all_rules = words.union(PAIRS)
    prefixes = {s[:k] for s in all_rules for k in range(1, len(s))}
    suffixes = {s[k:] for s in all_rules for k in range(1, len(s))}
    assert prefixes.isdisjoint(suffixes)
    for s in all_rules:
        assert not any(p in s for p in all_rules - {s})
    # Even a direct application of the long spelling reduces to the given
    # candidate. With only disjoint redexes every deletion order agrees.
    for h, j in product(range(18), I):
        assert short_reduction(framed(h, T[j])) == framed(h, R[j])
    # A reduced candidate in a frame has no shorter rule. The response
    # equals membership of the whole word in the applicable special list.
    assert all(short_reduction(w) == w for w in words)


@cache
def answers(j):
    # Bit positions 3,2,1,0 enumerate the 16 response functions on R.
    return tuple((mask >> (3-j)) & 1 for mask in range(16))


def unanimous(indices):
    return [v[0] if len(set(v)) == 1 else '?' for v in
            zip(*(answers(j) for j in indices))]


def main(root):
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    d = root / 'records'
    law_check(short_archive(d))
    prior = list(rows(d / '24-formed.jsonl.gz'))
    conditions = list(rows(d / '24-conditions.jsonl.gz'))
    after = list(rows(d / '24-after.jsonl.gz'))
    assert len(prior) == len(conditions) == len(after) == 768
    status = Counter()
    stable = defaultdict(set)
    histories = defaultdict(list)
    for n, (assignment, order, (old, now)) in enumerate(product(
            permutations(I), [(0,1,2,3), (3,2,1,0)], product(I, repeat=2))):
        check(conditions[n], [[CODES[k] for k in assignment], old, now],
              f'24-conditions {n}')
        # Exhaust all histories compatible with this report and panel.
        report = (assignment[old] & 2) | (assignment[now] & 1)
        links = {(u, v) for u, v in product(I, repeat=2)
                 if (assignment[u] & 2) | (assignment[v] & 1) == report}
        assert len(links) == 4
        u, = (i for i in I if (i, i) in links)
        ref = order[(order.index(u) + 1) % 4]
        rerouted = {j: assignment[order[h-1]] for h, j in enumerate(order)}
        rotated, = [j for j, code in rerouted.items() if code == report]
        assert ref == rotated and ref != u
        modes = dict(fixed=[u], first=[j for j in order if j in {a for a,b in links}],
                     second=[j for j in order if j in {b for a,b in links}],
                     none=order, switch=[ref], early_switch=[rotated], restored=[u])
        check(prior[n], dict(known=[T[j] for j in order], report=CODES[report],
            calibration=[CODES[assignment[j]] for j in order],
            members={k: [R[j] for j in js] for k,js in modes.items()},
            acts={k: [[framed(h, R[j]) for j in js] for h in range(2,18)]
                  for k,js in modes.items()}), f'24-formed {n}')
        # A rival needs only calibration, report, the candidate tapes and
        # the frame. It uses neither erasure knowledge nor the hidden index.
        row = prior[n]
        tape = row['known'][row['calibration'].index(row['report'])]
        check(row['acts']['fixed'], [[l+tape[2]+tape[5:7]+r] for l,r in F[2:]],
              f'fixed-position rival {n}')
        outputs = {k: unanimous(js) for k,js in modes.items()}
        label = ('unchanged' if old == now else 'old' if u == old else
                 'current' if u == now else 'neither')
        status[label] += 1
        check(after[n], dict(index=n, selected=u, expected=answers(old),
                             outlets=outputs, status=label), f'24-after {n}')
        assert all(b == '?' or b == a for a,b in zip(answers(old), outputs['first']))
        assert [outputs[k].count('?') for k in ('first','second','none')] == [8,8,14]
        assert sum(a!=b for a,b in zip(outputs['fixed'],outputs['switch'])) == 8
        assert sum(a!=b for a,b in zip(outputs['fixed'],answers(old))) == 8*(u!=old)
        if old == now:
            assert u == old
            stable[order,report].add(u)
        histories[assignment,order,report].append(n)
    assert len(histories) == 192
    for ns in histories.values():
        assert len(ns) == 4 and all(prior[k] == prior[ns[0]] for k in ns)
        assert {after[k]['status'] for k in ns} == {'unchanged','old','current','neither'}
        assert len({conditions[k][1] for k in ns}) == 2
        assert len({conditions[k][2] for k in ns}) == 2
    assert status == dict(unchanged=192, old=192, current=192, neither=192)
    assert len(stable) == 8 and all(s == set(I) for s in stable.values())
    per = [[r, R, [sorted(set(v)) for v in zip(*(answers(j) for j in I))]]
           for r in CODES]
    check(json.loads((d / '24-totals.json').read_text()),
          dict(changes=status, per_report=per), '24-totals')
    assert prior[0] == prior[6] and conditions[6][1:] == [1,2]
    assert prior[0]['report'] == prior[197]['report'] == [0,0]
    assert prior[0]['known'] == prior[197]['known']
    assert prior[0]['calibration'] != prior[197]['calibration']
    assert conditions[0][1:] == [0,0] and conditions[197][1:] == [1,1]
    assert [after[k]['outlets']['fixed'][4] for k in (0,6,197)] == [0,0,1]
    assert [after[k]['expected'][4] for k in (0,6,197)] == [0,1,1]
    print('24 verified. 340 common short contacts, 24 calibrations, two orders, 16 transitions.')
    print('768 rows in 192 visible groups. Each group admits two origins and four transitions.')
    print('For each order and stable report, all four acts occur across assignments.')
    print('Rows 0 and 197 have stable report 00 but opposite replies in later frame 4.')
    print('The fixed-position rival matches every fixed act. Rows 0 and 6 hide distinct origins.')


if __name__ == '__main__':
    main(Path(sys.argv[1]))

"""Additional cross-checks after the two constructions. See revision 4."""
import json
from collections import Counter
from copy import deepcopy
from itertools import combinations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reconstruct
from circuit import Circuit, allow, primary
from uses import install, OBSTRUCTION, RULES, view


def subsets(seq):
    for k in range(len(seq)+1):
        yield from combinations(seq, k)


def outputs(m):
    return {b: m.usable(b) for b in range(1,m.k+1)}


def check(m, reports, levels):
    observed = outputs(m)
    late = reconstruct.predict(m.k, set(reports), levels, m.rule)
    assert late == observed, (reports, levels, m.rule, late, observed)
    for dest, origins in late.items():
        expected = reconstruct.contrast(origins, levels)
        amounts, count, total, sign = m.test(dest)
        assert (list(amounts), count, total) == (expected['values'], expected['count'], expected['sum'])
        assert expected['sign'] == {'below': -1, 'above': 1, 'empty': None, 'equal': 0}[sign]
    return observed


def controls():
    result = {}
    base = install(2, more=OBSTRUCTION)
    levels = {1:1, 2:3}
    entries = set(base.gates)
    assert check(base, entries, levels) == {1:(1,), 2:(2,)}
    # Take away access only after final transfer. There is no further settling here.
    def read():
        return dict(stored=outputs(base),
                    recomputed=reconstruct.predict(2, base.gates, levels, 'close'))
    result['at_rest'] = read()
    base.gates.remove(OBSTRUCTION[1])
    result['one_unavailable'] = read()
    assert result['one_unavailable']['recomputed'][2] == (1,2)
    base.gates.clear()
    result['no_access'] = read()
    assert result['no_access']['recomputed'] == {1:(),2:()}
    assert result['no_access']['stored'] == result['at_rest']['stored']
    base.gates.update(entries)
    assert read() == result['at_rest']
    base.blocked.remove((1,2))
    result['only_block_lifted'] = read()
    assert result['only_block_lifted']['stored'][2] == (1,2)
    assert result['only_block_lifted']['recomputed'][2] == (2,)
    # Outside the assumptions. A remote strict cycle goes unnoticed locally.
    disconnected = install(1, more=(('A','B'),('B','N'),('N','A')))
    result['inconsistent'] = dict(local=outputs(disconnected),
        late=reconstruct.predict(1, disconnected.gates,{1:1},'close'))
    assert result['inconsistent'] == {'local':{1:(1,)},'late':{1:()}}
    return result


def subsets_and_pair():
    taken = 0
    for rule in RULES:
        for extras in subsets(primary(2) + OBSTRUCTION):
            for amounts in subsets(((1,1),(2,3))):
                m = Circuit(2, rule, extra=('N',))
                for e in extras:
                    m.edge(*e)
                for pair in amounts:
                    m.level(*pair)
                allow(m)
                check(m, extras, dict(amounts))
                taken += 1
    assert taken == 384
    line = primary(3)
    additional = sorted({('Y'+str(i),'X'+str(j))
                         for i in (1,2,3) for j in (1,2,3)} - set(line))
    states = set()
    counts = Counter()
    for extra in subsets(additional):
        m = install(3, more=extra, together=(1,3))
        reports = set(line+extra)
        single = check(m, reports, {1:1, 2:3, 3:1})
        pair = reconstruct.possible(line, reports, (1,3), 'close')
        assert m.on_both()[0] == ((1,1) if pair else ()), (extra,pair,m.on_both())
        singles = 1 in single[1] and 3 in single[3]
        assert not pair or singles
        states.add((tuple(single.values()),pair))
        counts['permits' if pair else 'singles_only' if singles else 'a_single_fails'] += 1
    assert counts.total() == 128
    patterns = {s for s,p in states if (s,not p) in states}
    return dict(delivery_subsets_per_rule=taken//3, extra_choices=additional,
                three_counts=dict(counts), ambiguous_tables=len(patterns),
                example_if_ambiguous=min(patterns) if patterns else None)


def delayed():
    ports = tuple(product(('A1','A2','A3'), ('B1','B2','B3')))
    levels = {1:1}
    answers = {}
    for rule in RULES:
        start, end = ('R','L') if rule == 'pulse' else ('Y1','X1')
        continuations = set()
        shown = []
        for prefix in subsets(ports):
            reports = set(primary(1)+prefix)
            m = Circuit(1, rule, extra=set().union(*ports))
            m.level(1,1)
            for e in sorted(reports):
                m.edge(*e)
            allow(m)
            assert check(m, reports, levels) == {1:(1,)}
            code = ''
            for a, b in ports:
                first, second = (start,a), (b,end)
                # Separate continuations of the identical local preparation.
                for one, two in ((first,second),(second,first)):
                    child = deepcopy(m)
                    child.edge(*one)
                    allow(child)
                    assert child.test(1)[0] == (1,)
                    child.edge(*two)
                    allow(child)
                    possible = check(child, reports | {one, two}, levels)[1]
                    assert bool(possible) == ((a,b) not in reports)
                    if one == first:
                        code += '1' if possible else '0'
            continuations.add(code)
            if not prefix or prefix == (('A2','B3'),):
                shown.append(dict(prefix=prefix, compare_now=m.test(1), later_permissions=code))
        assert len(continuations) == 512
        answers[rule] = dict(records=len(continuations), branch_order=ports, example=shown)
    return answers


if __name__ == '__main__':
    print(json.dumps(dict(at_test=controls(), subsets=subsets_and_pair(), delayed=delayed()), indent=2))

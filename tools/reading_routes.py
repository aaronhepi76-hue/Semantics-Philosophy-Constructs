"""Compare two existing studies of transmission. No receiver is run or changed."""
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'experiments'
NEW = ROOT / 'private-inlets' / 'evidence'
OLD = ROOT / 'incomplete-inlets' / 'evidence'


def same_rail():
    a = (OLD / 'rail.py').read_bytes()
    b = (NEW / 'wider.py').read_bytes()
    narrow = b'TOTALS = tuple(map(str, range(10)))'
    assert a.count(narrow) == 1
    assert a.replace(narrow, b'TOTALS = tuple(map(str, range(25)))') == b


def rows():
    data = json.loads((NEW / 'movement.json').read_text())
    cases = [data[k] for k in ('second', 'two_returns', 'selection', 'sealed')]
    given = [[3, 8, 6, 12, 11, 15, 18], 1, 10, 7]
    table = []
    for r in cases:
        assert r['rail_receives'] == given and r['destinations'] == [28, 18]
        assert r['use'] == cases[0]['use']
        computed, = r['result']
        offered, = r['supplied_to_selection']
        assert [r['use'][p]['reference'] for p in ('first', 'last')] == [7, 7]
        table.append((r['examiner']['physical_partner'], r['arithmetic'][3]['external'],
                      computed, offered, r['sent'][-1], r['rail_receives'][-1]))
    assert table == [(7, 'n(1)', 7, 7, 7, 7), (4, 'n(2)', 7, 7, 7, 7),
                     (4, 'n(2)', 4, 7, 7, 7), (4, 'n(2)', 4, 4, 4, 7)]
    assert {k for k in cases[2].keys() | cases[3].keys() if cases[2][k] != cases[3][k]} == {
        'supplied_to_selection', 'sent'}
    assert [[e['received'][-1] for e in r['arithmetic']] for r in cases[:2]] == [[2,1,2,1,2,2]] * 2
    a, b = data['position'], data['stored']
    assert a['rail_receives'][0][3:5] == [11, 11] and b['rail_receives'][0][3:5] == [12, 11]
    assert a['use']['before'] is None
    w = b['use']['before']
    assert (w['part'], w['symbol'], w['incoming'], w['send']) == ('slot 4', '12', ['store', '11'], None)
    assert a['destinations'] == b['destinations'] == [21, 11]
    for key in ('first', 'last'):
        assert a['use'][key] == b['use'][key]
    return table


def local():
    data = json.loads((OLD / 'acts.json').read_text())['interventions']
    assert data['packet'] == [[10, 20], 1, 7, 2]
    unchanged, restore, exchange, reroute = [data['cases'][k] for k in
                                            ('unchanged', 'restore', 'exchange', 'reroute')]
    assert [e['incoming'] for e in restore['before']] == [['bind', '1'], ['bind', '2']]
    for r, (issued, received, final) in zip([unchanged, restore, exchange, reroute],
            [(27, 27, 20), (27, 27, 20), (17, 17, 10), (27, 17, 20)], strict=True):
        steps = r['outward']['route']
        assert steps[2]['send'] == ['seek', str(issued)]
        assert steps[3]['incoming'] == ['seek', str(received)]
        assert r['returning']['position'] == final
        assert r['between'] == []
    assert unchanged['before'] == reroute['before'] == []
    assert [e['part'] for e in exchange['before']] == ['reference']
    for leg in ('outward', 'returning'):
        assert unchanged[leg] == restore[leg]

        def events(row, motor):
            return [e for e in row[leg]['route'] if (e['part'] == 'motor') == motor]
        assert events(reroute, False) == events(unchanged, False)
        if leg == 'outward':
            assert events(reroute, True) == events(exchange, True)


def counts(table):
    triples = [(digit == 'n(2)', calc == 4, sent == 4) for _, digit, calc, _, sent, _ in table]
    assert [sum(t) for t in triples] == [0, 1, 2, 3]
    for i in range(4):
        for keep in combinations(range(3), i):
            assert len({tuple(t[j] for j in keep) for t in triples}) == i+1
    assert len({(c, s if c else d) for d, c, s in triples}) == 4


if __name__ == '__main__':
    same_rail()
    counts(rows())
    local()
    print('Four matching movements, one overwritten cell, two local comparisons and three readings checked.')

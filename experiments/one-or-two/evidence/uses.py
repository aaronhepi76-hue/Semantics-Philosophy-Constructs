"""Interventions on the actual comparison. No outside orders enter the run."""
import json
import sys
from copy import deepcopy
from itertools import product
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from circuit import Circuit, allow, prior, primary

RULES = ('share', 'close', 'pulse')
OBSTRUCTION = (('Y2', 'N'), ('N', 'X1'))


def install(k, rule='close', levels=(1, 3, 1), more=(), log=None, **options):
    m = Circuit(k, rule, extra=('N', 'A', 'B'), **options)
    for i in range(1, k + 1):
        m.level(i, levels[i-1])
    for u, v in (*m.line, *more):
        m.edge(u, v)
    allow(m, log=log)
    return m


def view(m, value=2):
    return {b: dict(origins=m.usable(b), read=m.test(b, value)) for b in range(1, m.k+1)}


def distinguish():
    results = []
    for extra, stops in [
        ((('X1','N'), ('N','Y1')), (True, False, False)),
        ((('Y1','N'), ('N','X1')), (True, True, False)),
        ((('R','L'),), (True, True, True))]:
        row = dict(extra=extra)
        for rule, expected in zip(RULES, stops):
            m = install(1, rule)
            assert m.test(1)[0] == (1,)
            for edge in extra:
                m.edge(*edge)
                allow(m)
            if len(extra) == 2:
                for e in extra:
                    assert install(1, rule, more=(e,)).usable(1) == (1,)
            assert m.cells[1, 1] == 1 and m.tap(1)[0] == (1,)
            assert m.usable(1) == (() if expected else (1,))
            row[rule] = dict(tap=m.tap(1), through=m.test(1))
        results.append(row)
    return results


def bypass():
    cases = []
    for rule in RULES:
        m = install(1, rule, bypass=('X1','N','Y1','R'))
        m.edge('X1','N')
        m.edge('N','Y1')
        allow(m, hold=lambda op: op[0] == 'bypass')
        held = m.with_bypass()
        allow(m)
        intact = m.with_bypass()
        assert held[0] == ('neither' if rule == 'share' else 'candidate')
        assert intact[0] == ('other' if rule == 'share' else 'candidate')
        m.blocked.add((1, 1))
        only_bypass = m.with_bypass()
        assert only_bypass == ('other', ((1,), 1, 1, 'above'))
        m.by.clear()
        neither = m.with_bypass()
        assert neither[1][-1] == 'empty'
        cases.append(dict(rule=rule, other_held=held, both_wired=intact,
                          candidate_cut=only_bypass, both_cut=neither))
    return cases


def old_comparison():
    z = prior.Relay()
    z.receive(('level', 0, 1))
    z.receive(('gate', 0, 2))
    z.receive(('gate', 2, 1))
    m = install(1)
    rows = []

    def read(label):
        while (step := next(z.ready(), None)) is not None:
            z.transfer(step)
        allow(m)
        rows.append(dict(stage=label, old=z.sample(2), new=m.across(),
                         before_junction=m.tap(1), installed=m.cells[1, 1]))

    read('before return')
    z.receive(('gate', 1, 0))
    m.edge('R','L')
    read('return before opposite amount')
    z.receive(('level', 1, 3))
    m.right(3)
    read('opposite amount installed')
    assert [r['old'][-1] for r in rows] == ['above','above','inhibited']
    assert [r['new'][-1] for r in rows] == ['above','waiting','below']
    assert all(r['before_junction'][-1] == 'above' for r in rows)
    return rows


def route():
    log = []
    m = install(2, log=log)
    before = view(m)
    assert (m.test(1)[-1], m.test(2)[-1]) == ('above', 'equal')
    m.edge(*OBSTRUCTION[0])
    allow(m, log=log)
    assert view(m) == before
    m.edge(*OBSTRUCTION[1])
    allow(m, hold=lambda op: op[0] == 'block', log=log)
    local = view(m)
    assert 'Y2' in m.marks['X1'] and local == before
    allow(m, log=log)
    after = view(m)
    assert m.test(1)[-1] == 'above' and m.test(2)[-1] == 'below'
    assert m.blocked == {(1,2)}
    assert m.cells[1,2] == 1
    m.edge(*OBSTRUCTION[0])
    assert list(m.enabled()) == [] and after == view(m)
    return dict(before=before, before_final_block=local, after=after, moves=log,
                cells={str(k):v for k,v in sorted(m.cells.items())})


def levels_and_reads():
    rows = []
    reverse = 0
    inspected = 0
    old = prior.old.contrast
    calls = []

    def watch(value, pair):
        result = old(value, pair)
        calls.append((value, pair, result))
        return result

    prior.old.contrast = watch
    try:
        for a, b in product((1,3), repeat=2):
            m = install(2, levels=(a,b))
            row = dict(levels=(a,b))
            for stage in ('before','after'):
                if stage == 'after':
                    for e in OBSTRUCTION:
                        m.edge(*e)
                    allow(m)
                readings = []
                for dest in (1,2):
                    expected = (a,) if dest == 1 else ((a,b) if stage == 'before' else (b,))
                    for sample in (1,2,3):
                        calls.clear()
                        read = m.test(dest, sample)
                        assert read[0] == expected
                        assert calls == [(sample, (len(expected), sum(expected)), read[3])]
                        inspected += 1
                        if sample == 2:
                            readings.append(dict(operands=read[0], actual_call=calls[0]))
                        oldcells = dict(m.cells)
                        oldblocks = set(m.blocked)
                        for override in prior.SIGNS:
                            calls.clear()
                            changed = m.test(dest, sample, replacement=override)
                            assert changed[:-1] == read[:-1] and changed[-1] == override
                            assert not calls and m.cells == oldcells and m.blocked == oldblocks
                            reverse += 1
                row[stage] = readings
            rows.append(row)
    finally:
        prior.old.contrast = old
    return dict(at_two=rows, inspected=inspected, reverse_settings=reverse)


def isolate():
    trials = []
    for a in (1, 3):
        m = install(2, levels=(a, 3), more=OBSTRUCTION)
        assert m.blocked == {(1, 2)}
        # Remove all input gates. No transfer is allowed during the read edits.
        m.gates.clear()
        assert not list(m.enabled())
        start = m.test(2)
        erased = deepcopy(m)
        del erased.cells[1, 2]
        erased.blocked.clear()
        assert erased.test(2) == start
        m.blocked.remove((1, 2))
        lifted = m.test(2)
        assert lifted[0] == (a, 3)
        m.blocked.add((1, 2))
        assert m.test(2) == start
        assert (1, 2) in m.cells
        m.cells[1, 2] = 4 - a
        blocked_changed = m.test(2)
        m.blocked.remove((1, 2))
        changed = m.test(2)
        m.blocked.add((1, 2))
        assert changed[0] == (4-a, 3) and m.test(2) == start == blocked_changed
        assert m.test(1)[0] == (a,) and m.tap(1)[0] == (a,)
        trials.append(dict(stored_first=a, isolated=start, lifted_untouched=lifted,
                           erasure_lifted=erased.test(2), changed_while_blocked=blocked_changed,
                           lifted_after_change=changed, blocked_again=m.test(2), earlier=m.test(1)))
    return trials


def spread():
    rows = []
    for rule, edge, src in [
            ('close', ('Y1','X1'), 1), ('close', ('Y2','X2'), 2),
            ('share', ('X1','Y1'), 1), ('share', ('X2','Y2'), 2),
            ('pulse', ('X2','L'), 1), ('pulse', ('R','Y1'), 2)]:
        m = install(2, rule)
        initial = view(m)
        m.edge(*edge)
        movements = []
        allow(m, hold=lambda op: op[0] == 'extend', log=movements)
        held = view(m)
        assert m.blocked == {(src, src)}, (rule, edge, m.blocked)
        assert m.test(2)[0] == ((1,3) if src == 1 else (1,))
        assert list(m.enabled()) == [('extend', src, src, 1, 2)]
        allow(m,log=movements)
        assert m.blocked == {(src, src), (1, 2)}
        assert m.test(2)[0] == ((3,) if src == 1 else ())
        rows.append(dict(rule=rule, edge=edge, before=initial, without_spread=held,
                         after=view(m), moves=movements))
    return rows


def remote():
    records = []
    route = [('Y2','A'),('A','B'),('B','X1')]
    for extra in [route, [route[0], ('B','A'), route[2]],
                  *[route[:i]+route[i+1:] for i in range(3)]]:
        m = install(2, more=extra)
        assert m.test(2)[0] == ((3,) if route == extra else (1,3))
        assert m.test(1)[0] == (1,)
        records.append(dict(extra=extra, result=view(m)))
    return records


def separated():
    fixed, out, back = ('Y2','X1'), ('Y1','X3'), ('Y3','X1')
    table = []
    for additions in ((back,), (back,out), (fixed,), (fixed,out),
                      (fixed,back), (fixed,out,back)):
        m = install(3, more=additions, together=(1,3))
        assert m.alarms == ({1,3} if out in additions and back in additions else set())
        assert m.on_both()[0] == (() if m.alarms else (1,1))
        table.append(dict(extra=additions, blocked=sorted(m.blocked),
                          local=view(m), joint=m.on_both(), detectors=sorted(m.alarms)))
    assert table[0]['local'] == table[1]['local']
    assert all(row['local'] == table[2]['local'] for row in table[2:])
    cuts = []
    for remove in ((), (1,), (3,), (1,3)):
        m = Circuit(3, together=(1,3))
        for i in remove:
            m.joins.remove((f'X{i}', f'Y{i}'))
        for i,v in enumerate((1,3,1),1):
            m.level(i,v)
        for e in (*m.line, fixed, out, back):
            m.edge(*e)
        allow(m)
        assert m.alarms == {1,3} - {4-i for i in remove}
        assert view(m) == table[-1]['local']
        assert m.on_both()[0] == ((1,1) if len(remove)==2 else ())
        cuts.append(dict(cut=remove, returns=sorted(m.alarms), result=m.on_both()))

    m = install(3, more=(fixed,out,('Y3','N')), together=(1,3))
    m.edge('N','X1')
    moves = []
    allow(m, hold=lambda op: op[0]=='other' and op[2:]==('N','X1'), log=moves)
    held = m.on_both()
    assert held[0] == (1,1) and not m.alarms
    allow(m, log=moves)
    assert m.alarms == {1,3} and not m.on_both()[0] and view(m) == table[-1]['local']
    return dict(table=table, fresh_cuts=cuts, longer_return=dict(
        held=held, restored=m.on_both(), local=view(m), movements=moves))


if __name__ == '__main__':
    print(json.dumps(dict(key='Read = [operands, count, total, registration]. Across = [source track, amount, registration].',
                          installed=route(), one=distinguish(), old_and_new=old_comparison(),
                          bypass=bypass(), calls=levels_and_reads(), isolated=isolate(),
                          extension=spread(), remote=remote(), joint=separated()), indent=2))

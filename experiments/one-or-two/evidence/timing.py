"""Receipt permutations and the later exhaustive finite interleaving check.

A sample is a read with no effect on the following state. Neither the number
of future transfers nor the outside schedule is an input to a sample.
"""
import json
import sys
from collections import Counter
from copy import deepcopy
from functools import lru_cache
from itertools import permutations
from math import comb, factorial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from circuit import Circuit, allow, primary
from uses import OBSTRUCTION, view

RECEIPTS = (('level',1,1), ('level',2,3)) + tuple(
    ('edge', u, v) for u, v in primary(2) + OBSTRUCTION)


def fresh():
    return Circuit(2, 'close', extra=('N',))


def read(m):
    return (m.test(1)[-1],m.test(2)[-1])


def deliver(m, ev):
    if ev[0] == 'edge':
        m.edge(*ev[1:])
    else:
        m.level(*ev[1:])


def schedules():
    summary = []
    for after_each in (True, False):
        final = Counter()
        for order in permutations(RECEIPTS):
            m = fresh()
            for ev in order:
                deliver(m,ev)
                if after_each:
                    allow(m)
            if not after_each:
                allow(m,reverse=True)
            final[' and '.join(read(m))] += 1
            assert m.usable(1)==(1,) and m.usable(2)==(2,)
        assert final == {'above and below':factorial(7)}
        summary.append(dict(after_each=after_each,final=final))
    m = fresh()
    for edge in OBSTRUCTION:
        m.edge(*edge)
    allow(m)
    assert m.blocked == {(1,2)} and not m.cells
    for event in RECEIPTS[:-2]:
        deliver(m,event)
        allow(m)
    assert m.cells[1,2] == 1 and m.usable(2)==(2,)
    return dict(two_orders=summary, obstruction_first=view(m))


def key(m, pending):
    # Fixed k, rule and extra sites. No counterpart, joint or bypass is wired.
    return (pending, frozenset(m.gates), frozenset(m.cells.items()), frozenset(m.blocked),
            frozenset((z,v) for v,tags in m.marks.items() for z in tags))


def ways(prerequisites):
    """A second count using the partial order on unique named moves."""
    @lru_cache(None)
    def count(done):
        if len(done) == len(prerequisites):
            return 1
        return sum(count(done | {name}) for name, deps in prerequisites.items()
                   if name not in done and deps <= done)
    return count(frozenset())


def separate_counts():
    # The two groups have no prerequisites across them. Amounts can reach
    # stores even after the read there was blocked.
    primary_part = ways(dict(p=set(), q=set(), r=set(), a=set(), b=set(),
                              pmark={'p'}, qmark={'q'}, rmark={'r'},
                              a0={'p','a'}, a1={'q','a0'}, a2={'r','a1'},
                              b1={'q','b'}, b2={'r','b1'}))
    other_part = ways(dict(g=set(), h=set(), gmark={'g'}, hmark={'h'},
                            returnmark={'gmark','h'}, block={'returnmark'}))
    return dict(primary=primary_part, other=other_part, placements=comb(19,6),
                total=primary_part*other_part*comb(19,6))


def interleavings():
    frontier = {}
    start = fresh()
    pending = tuple(range(7))
    frontier[key(start,pending)] = (start,1)
    widths, totals, final = [], [], []
    after = Counter()
    witnesses = {}
    while frontier:
        widths.append(len(frontier))
        totals.append(sum(n for _,n in frontier.values()))
        later = {}
        for state, (m, multiplicity) in frontier.items():
            pending = state[0]
            if not pending:
                signal = ('blocked' if (1,2) in m.blocked else
                          'at entrance' if 'Y2' in m.marks['X1'] else 'not there')
                report = m.test(2)[-1]
                after[(signal,report)] += 1
                if report == 'equal' or (report == 'below' and signal == 'blocked'):
                    witnesses.setdefault(signal + ' and ' + report, view(m))
            if (1,2) in m.blocked:
                assert 1 not in m.usable(2)
            assert 1 not in m.usable(1) or m.test(1)[-1]=='above'
            possible = [('receipt', i) for i in pending] + sorted(m.enabled())
            if not possible:
                assert not pending and read(m) == ('above','below')
                final.append((state,multiplicity))
            for op in possible:
                child = deepcopy(m)
                if op[0] == 'receipt':
                    deliver(child, RECEIPTS[op[1]])
                    remaining = tuple(i for i in pending if i != op[1])
                else:
                    child.move(op)
                    remaining = pending
                ident = key(child,remaining)
                oldcount = later.get(ident,(None,0))[1]
                later[ident] = (child, multiplicity+oldcount)
        frontier = later
    expected = separate_counts()
    assert len(final) == 1 and len(widths)==20 and final[0][1] == expected['total']
    assert all(after[flag,sign] for flag,sign in
               [('at entrance','equal'),('blocked','below'),('not there','equal')])
    return dict(distinct_states_by_depth=widths, histories_by_depth=totals,
                complete_orders=final[0][1], independent_count=expected,
                terminal_states=len(final), all_states=sum(widths),
                after_all_receipts_by_state={' / '.join(k):v for k,v in sorted(after.items())},
                examples=witnesses)


if __name__ == '__main__':
    print(json.dumps(dict(arrivals=RECEIPTS, schedules=schedules(),
                          arbitrary=interleavings()),indent=2))

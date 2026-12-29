"""Checks prompted by the results review. See agenda/one-or-two.md revision 5."""
from copy import deepcopy
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from circuit import Circuit, allow, compare, primary
from uses import install, view, OBSTRUCTION, RULES
from checked import subsets
from reconstruct import predict

FIXED, OUT, BACK = ('Y2','X1'), ('Y1','X3'), ('Y3','X1')


def recount():
    # New calculation. Count available next rises instead of generating permutations.
    def count(reports):
        sites = frozenset().union(*reports)
        required = {v:frozenset(u for u,w in reports if v == w) for v in sites}

        @lru_cache(None)
        def extend(seen):
            if seen == sites:
                return 1
            return sum(extend(seen|{v}) for v in sites-seen if required[v] <= seen)
        return extend(frozenset())

    rows = []
    for optional in ((),(OUT,),(BACK,),(OUT,BACK)):
        reports = primary(3) + (FIXED,) + optional
        n = count(reports + (('X1','Y1'),('X3','Y3')))
        rows.append(dict(optional=optional, joint_strict_orders=n))
    assert [r['joint_strict_orders'] for r in rows] == [55,8,17,0]
    return rows


def twice_first(m):
    # Stronger than simply refusing to inspect the second payload. Presence
    # of the other input is unnecessary to this rival's numerical response.
    ok = not m.alarms and 1 in m.shared_inputs
    return compare((m.shared_inputs[1],)*2 if ok else (), 2)


def ordinary_paths(m):
    # Rival with access to the original marks and short inputs at the sample,
    # but none of the extra monitor. Applicable to the two stated close uses.
    if not (1 in m.usable(1) and 3 in m.usable(3)):
        return compare((),2)
    if 'Y1' in m.marks['X3'] and 'Y3' in m.marks['X1']:
        return compare((),2)
    return compare((m.cells[1,1], m.cells[3,3]),2)


def copy_checks():
    cases, cuts = [], []
    for levels in product((1,3),repeat=3):
        for additional in ((BACK,), (BACK,OUT)):
            m = install(3, levels=levels, more=additional, together=(1,3))
            read = m.on_both()
            assert read[0] == ((levels[0],levels[2]) if len(additional)==1 else ())
            assert m.shared_inputs == {1:levels[0],3:levels[2]}
            assert ordinary_paths(m) == read
            assert (twice_first(m) == read) == (levels[0]==levels[2] or len(additional)==2)
            cases.append(dict(levels=levels, added=additional, local=view(m),
                              copies=m.shared_inputs, joint=read, twice_first=twice_first(m)))
    for i in (1,3):
        m = Circuit(3, together=(1,3))
        for j,amount in enumerate((1,3,3),1):
            m.level(j,amount)
        for e in m.line+(BACK,):
            m.edge(*e)
        allow(m, hold=lambda op: op==('copy',i))
        row = dict(held=i, joint=m.on_both(), rival=twice_first(m), local=view(m))
        assert not row['joint'][0] and bool(row['rival'][0]) == (i==3)
        allow(m)
        assert m.on_both()[0] == (1,3) and view(m)==row['local']
        cuts.append(dict(**row, restored=m.on_both()))
    return dict(vary_each=cases, hold=cuts)


def rivals():
    trials = 0
    for extras in subsets(sorted(set(product(('Y1','Y2','Y3'),('X1','X2','X3')))
                                 -set(primary(3)))):
        m = install(3, more=extras, together=(1,3))
        assert ordinary_paths(m) == m.on_both() == twice_first(m)
        trials += 1
    assert trials==128
    m = install(3, more=(FIXED, OUT, ('Y3','N')), together=(1,3))
    m.edge('N','X1')
    allow(m,hold=lambda op: op[0]=='other' and op[2:]==('N','X1'))
    held = [m.on_both(),ordinary_paths(m)]
    assert held[0][0]==(1,1) and not held[1][0]
    allow(m)
    assert m.on_both()==ordinary_paths(m)
    return dict(matched_at_131=trials, held_auxiliary_only=held, restored=m.on_both())


def exact_access():
    m = install(2,more=OBSTRUCTION)
    available = m.gates.copy()
    amounts = {1:1,2:3}
    def read():
        indices = predict(2,m.gates,amounts,'close')[2]
        return dict(local=m.test(2), late=compare([amounts[i] for i in indices],2))
    rows = dict(full=read())
    m.gates.remove(OBSTRUCTION[1])
    rows['without_last'] = read()
    m.gates.clear()
    rows['without_reports'] = read()
    m.gates.update(available)
    assert read() == rows['full']
    m.blocked.clear()
    rows['without_local_block'] = read()
    assert [(r['local'][0],r['late'][0]) for r in rows.values()]==[
        ((3,),(3,)), ((3,),(1,3)), ((3,),()), ((1,3),(3,))]
    return rows


def availability():
    results = {}
    ports = tuple(product(('A1','A2','A3'), ('B1','B2','B3')))
    for rule in RULES:
        start, end = ('R','L') if rule=='pulse' else ('Y1','X1')
        counts = {}
        for a,b in ports:
            m = Circuit(1, rule, extra=set().union(*ports))
            for e in (*m.line,(a,b)):
                m.edge(*e)
            m.level(1,1)
            allow(m)
            assert a in m.marks[b] and m.test(1)[0]==(1,)
            rows = {}
            for edit in ('keep','remove_gate','clear_mark','remove_after_block'):
                copy = deepcopy(m)
                if edit=='remove_gate':
                    copy.gates.remove((a,b))
                if edit=='clear_mark':
                    copy.marks[b].remove(a)
                copy.edge(start,a)
                copy.edge(b,end)
                allow(copy)
                if edit=='remove_after_block':
                    copy.gates.remove((a,b))
                assert a in copy.marks[b]
                read = copy.test(1)
                assert bool(read[0])==(edit=='remove_gate')
                rows[edit]=read
            counts[a+'-'+b]=rows
        assert all(v==counts['A1-B1'] for v in counts.values())
        results[rule]=dict(cases=len(counts), readings=counts['A1-B1'])
    return results


if __name__=='__main__':
    print(json.dumps(dict(counts=recount(), copies=copy_checks(), rivals=rivals(),
                          access=exact_access(), later=availability()),indent=2))

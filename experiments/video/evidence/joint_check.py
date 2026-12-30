"""Compare the supplied local network with independent lit-pixel assignments.

Before simulations. Use every recorded value of the single-contact table,
two link graphs, a zero mark and a distinct mark. Check full conflict and
locations. Equity on the collapsed outputs alone cannot verify a route.
For the two-contact extension, keep each case's T and F, compute the extra
restriction by a cycle and compare actual assignment possibilities. Cases
remain separate until testing both contacts. Only the single-contact test
in this file runs the explicit local delivery network.
"""
import sys, json
from pathlib import Path
from collections import Counter
from itertools import combinations
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import neighbor as n
import orbit as o


def check_inputs():
    reference = json.loads((HERE/'distribution.json').read_text())['network_table']
    rows = {}
    for name,films in reference.items():
        m,y = (int(s,16) for s in name.split(','))
        count = Counter()
        outcomes = {}
        for first, expected in films.items():
            x = int(first,16)
            state = n.prepare(x,m,y)
            assert all(rec == state.at[0] for rec in state.at)
            tests = [(None,None,expected['silence'])]+[
                (i,bit,ans) for bit,field in enumerate(['dark','light'])
                for i,ans in enumerate(expected[field])]
            assert len(tests)==33
            for z,value,(conflict,sites) in tests:
                outcomes[first,z,value] = (conflict,tuple(sites))
                count['questions_from_examiner'] += 1
                count['conflicts'] += int(conflict)
                for graph in (False,True):
                    for payload in (0,17):
                        result = n.delivery(state,z,value,payload,graph)
                        assert result==(conflict,tuple((d,payload) for d in sites))
                        count['deliveries'] += 1
        if m==0x005f:
            legal = ['02af','012f','0aaf']
            def at_zero(first,v):
                fail,sites = outcomes[first,10,v]
                return None if fail else 0 in sites
            assert [at_zero(x,0) for x in legal] == [True]*3
            assert [at_zero(x,1) for x in legal] == [False,None,True]
            for v in (0,1):
                assert outcomes['02ad',10,v]==outcomes['0aad',10,v]
                assert outcomes['02ad',14,v]!=outcomes['0aad',14,v]
        else:
            assert outcomes['3020',3,0]==outcomes['7020',3,1]==(False,(5,13))
            assert outcomes['3020',3,1]==outcomes['7020',3,0]==(True,())
        rows[name] = dict(count,starts=len(films))
    return rows


def cycle(velocity_pair,i):
    u,v = velocity_pair
    current = i
    seen = set()
    while current not in seen:
        seen.add(current)
        current = n.shift(n.shift(current,u,-1),v,1)
    return frozenset(seen)


def together(records,dark,lit):
    if dark & lit:
        return None
    outcomes = set()
    ok = False
    for case in records:
        if case.F & dark or lit & ~case.T:
            continue
        optional = [i for i in range(16) if (dark & case.T) >> i & 1]
        if len({cycle(case.h,i) for i in optional})<len(optional):
            continue
        outcomes.update(target for crossing,target in case.routes if not (dark>>crossing)&1)
        ok = True
    return sorted(outcomes) if ok else None


def two_samples(film):
    x,m,y = film
    part = n.prepare(x,m,y).at[0]
    oracles = {H:o.assignment_reader(table) for H in o.PAIRS
               if (table:=o.by_coset(H, film)) is not None}
    counts = Counter()
    cases = {}
    for kind,D,P in o.contacts():
        actual = together(part,D,P)
        legal = [s for read in oracles.values() if (s:=read(D,P)) is not None]
        expected = sorted({n.shift(1,v,3) for s in legal for v in s}) if legal else None
        assert actual==expected,(film,D,P,actual,expected)
        counts[kind]+=1
        cases[D,P]=actual
    assert sum(counts.values())==529
    return cases


def merged():
    rows = []
    for a,b,sites in [((65535,)*3,(0xfff7,65535,65535),(6,12)),
                      ((0xe0e3,0xf0f3,0xf0f3),(0xf0e3,0xf0f3,0xe0f3),(5,13))]:
        left,right=two_samples(a),two_samples(b)
        sep = [key for key in left if left[key]!=right[key]]
        assert all(d.bit_count()==2 and not p for d,p in sep)
        example = {}
        for label,positions in [('none',()),('a',sites[:1]),('b',sites[1:]),('both',sites)]:
            key = sum(1<<i for i in positions),0
            example[label]=[left[key],right[key]]
            assert (left[key]!=right[key])==(label=='both')
        rows.append(dict(movies=[a,b], probes=sites, different_dark_pairs=len(sep),
                         outputs=example, all_conditions=529))
    assert [r['different_dark_pairs'] for r in rows]==[17,4]
    return rows


if __name__=='__main__':
    print(json.dumps(dict(contacts=check_inputs(), two=merged()),indent=2,sort_keys=True))

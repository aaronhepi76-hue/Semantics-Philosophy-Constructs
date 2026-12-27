"""Finite checks on the claims about information in anonymous counts.
Standard Python only. There is no cognitive model in this file.
Run python3 -ISB count.py, optionally saving its JSON output.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import comb
import json

ATTRS = (('red', 'blue'), ('circle', 'square'), ('large', 'small'))
KINDS = tuple(product(range(2),repeat=3))
PAIRS = ((0,1), (0,2), (1,2))
POINT = (0,0,0)
A = ((0,0,0),(0,1,1),(1,0,1),(1,1,0))
B = ((0,0,1),(0,1,0),(1,0,0),(1,1,1))


def project(x, fields):
    return tuple(x[i] for i in fields)


def picture(scene):
    return [' '.join(ATTRS[i][row[i]] for i in (2,0,1)) for row in scene]


def reports(scene, views=PAIRS, exact=True):
    def report(view):
        cells=[project(row,view) for row in scene]
        return tuple(sorted(cells if exact else set(cells)))
    return tuple(report(v) for v in views)


def remove(scene, n):
    return scene[:n]+scene[n+1:]


def summary(groups):
    return dict(scenes=sum(map(len,groups.values())), different_reports=len(groups),
                ambiguous_reports=sum(len(group)>1 for group in groups.values()),
                scenes_in_ambiguous_groups=sum(len(group) for group in groups.values() if len(group)>1),
                ambiguous_even_about_kinds_present=sum(len({frozenset(z) for z in group})>1
                                                      for group in groups.values()))


def basic():
    results={}
    for n in range(0,9):
        groups={k:defaultdict(list) for k in ('pairs','presence_only','pairs_plus_one_presence',
                                              'pairs_plus_one_count','presence_with_no_repeats')}
        for scene in combinations_with_replacement(KINDS,n):
            r=reports(scene)
            pres=reports(scene,exact=False)
            groups['pairs'][r].append(scene)
            groups['presence_only'][pres].append(scene)
            if len(set(scene))==n:
                groups['presence_with_no_repeats'][pres].append(scene)
            groups['pairs_plus_one_presence'][r,POINT in scene].append(scene)
            groups['pairs_plus_one_count'][r,scene.count(POINT)].append(scene)
        res={key:summary(v) for key,v in groups.items()}
        assert res['pairs']['scenes']==comb(n+7,7)
        assert bool(res['pairs']['ambiguous_reports'])==(n>=4)
        assert bool(res['pairs_plus_one_presence']['ambiguous_reports'])==(n>=5)
        assert not res['pairs_plus_one_count']['ambiguous_reports']
        if n==4:
            double=[v for v in groups['pairs'].values() if len(v)>1]
            assert len(double)==1 and set(double[0])=={A,B}
        if n==5:
            both=groups['pairs_plus_one_presence'][reports((POINT,)+A),True]
            assert (POINT,)+A in both and (POINT,)+B in both
        results[n]=res
    return results


def subset_families():
    # All 128 choices of a collection of the seven nonempty views of
    # three attributes. The number of figures is fixed in each comparison.
    fields=range(3)
    views=[v for k in range(1,4) for v in combinations(fields,k)]
    table=Counter()
    rows={n:[reports(x,views) for x in combinations_with_replacement(KINDS,n)]
          for n in range(1,5)}
    for include in product((False,True),repeat=len(views)):
        selected=[i for i,x in enumerate(include) if x]
        missing=next((len(w) for w in views
                      if all(not set(w).issubset(views[i]) for i in selected)),None)
        observed=None
        for n,entries in rows.items():
            keys={tuple(e[i] for i in selected) for e in entries}
            if len(keys)<len(entries):
                observed=n
                break
        predicted=2**(missing-1) if missing is not None else None
        assert predicted==observed
        table['whole view' if missing is None else 'first ambiguity at '+str(observed)]+=1
    assert sum(table.values())==128
    return dict(table)


def four_fields():
    # A separate method. Each triple count occupies one base-nine place.
    # Every digit stays within 0..8. Adding the codes pools the counts.
    items=list(product(range(2),repeat=4))
    fields=list(combinations(range(4),3))
    codes=[sum(9**(8*j+4*x[i]+2*x[k]+x[l]) for j,(i,k,l) in enumerate(fields))
           for x in items]
    rows={}
    for n in range(1,9):
        keys={sum(s) for s in combinations_with_replacement(codes,n)}
        num=comb(n+15,15)
        assert num-len(keys)==(1 if n==8 else 0)
        rows[n]=dict(scenes=num, different_reports=len(keys))
    return rows


def difference(before,after):
    out=[]
    for old,new in zip(before,after):
        assert not Counter(new)-Counter(old)
        lost=list((Counter(old)-Counter(new)).elements())
        assert len(lost)==1
        out.append(lost[0])
    return out


def missing_figure():
    # Here each of the three readers sees the same whole scene.
    count=0
    for n in range(1,6):
        for scene in combinations_with_replacement(KINDS,n):
            before=reports(scene)
            for i,item in enumerate(scene):
                lost=difference(before,reports(remove(scene,i)))
                candidates=[x for x in KINDS if [project(x,v) for v in PAIRS]==lost]
                assert candidates==[item]
                count+=1
    # Same before/after reports. In B each reader can lose a different item.
    post_A=reports(remove(A,0))
    lost_in_B=[0,1,2]
    post_B=tuple(reports(remove(B,n))[j] for j,n in enumerate(lost_in_B))
    assert post_A==post_B and reports(A)==reports(B)
    assert POINT not in B and POINT in A
    # Alternatively the other three objects could all have changed size.
    after_B=tuple((x,y,1-z) for x,y,z in remove(B,0))
    assert after_B==remove(A,0)
    # A whole removal from the other scene cannot do it with the rest fixed.
    assert post_A not in [reports(remove(B,j)) for j in range(4)]
    return dict(single_whole_removals_checked=count,whole_missing_in_A=picture(A[:1]),
                missed_by_each_reader_in_B=picture([B[i] for i in lost_in_B]),
                initial_reports_by_pair=reports(A),later_reports_by_pair=post_A,
                independent_losses_give_identical_reports=True,
                removal_with_survivors_changing_size_gives_identical_reports=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O.')
    print(json.dumps(dict(
        meaning='Enumeration by the investigator. No model was run.',
        figures_A=picture(A),figures_B=picture(B),attributes=ATTRS,
        reports_in_order=['colour and shape','colour and size','shape and size'],
        binary_3=basic(),all_families_of_three_qualities=subset_families(),
        binary_4_all_triples=four_fields(),changes=missing_figure()),
        indent=2,sort_keys=True))

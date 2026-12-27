"""Investigator's checks of earlier contact and present combinations.
Python 3.10 or later, standard library only. No cognitive model.
"""
from collections import Counter, defaultdict
from itertools import product, permutations
from math import factorial, prod
import json


def lower_upper(counts, width):
    return max(0, sum(counts)-(len(counts)-1)*width), min(counts)


def histories():
    # Give each contact a list of appearances encoded by a small integer.
    # Reverse the second sense's order to avoid assuming alignment.
    runs = fixed = 0
    for width in range(1,5):
        orders = list(permutations(range(width)))
        for occasions in range(4):
            for row in product(range(2**occasions), repeat=width):
                other = row[::-1]
                admissible = [p for p in orders
                              if tuple(other[i] for i in p) == row]
                multiplicities = Counter(row)
                assert len(admissible) == prod(factorial(k)
                                             for k in multiplicities.values())
                assert (len(admissible)==1) == (len(multiplicities)==width)
                fixed += len(admissible)==1
                runs += 1
    return dict(histories=runs, unique_matching=fixed)


def one_group():
    # List all sets of routes carrying each requested quality. Grouping
    # by their sizes gives every possible value of the joint count.
    rows={}
    for senses in range(1,5):
        patterns = intervals = 0
        for width in range(1,6):
            seen = defaultdict(set)
            for masks in product(range(2**width),repeat=senses):
                common = masks[0]
                for mask in masks[1:]:
                    common &= mask
                seen[tuple(u.bit_count() for u in masks)].add(common.bit_count())
                patterns += 1
            for counts, observed in seen.items():
                lo,hi = lower_upper(counts,width)
                assert observed == set(range(lo,hi+1))
                intervals += 1
            if width==3 and senses==2:
                assert seen[2,2]=={1,2}
        rows[senses] = dict(quality_assignments=patterns,count_combinations=intervals)
    return rows


def coupled():
    # Use actual possible connections, rather than just comparing totals.
    # Three routes, two earlier occasions, up to three senses.
    width=3
    orders=list(permutations(range(width)))
    cases=0
    profile_cases=0
    for senses in (2,3):
        for earlier in product(range(4),repeat=width):
            past=[earlier[i:]+earlier[:i] for i in range(senses)]
            possibles = [[p for p in orders if tuple(h[i] for i in p)==earlier]
                         for h in past[1:]]
            maps = [((0,1,2),)+rest for rest in product(*possibles)]
            assert len(maps)==prod(factorial(k) for k in Counter(earlier).values())**(senses-1)
            groups = [[tuple(j for j,x in enumerate(h) if x==mark) for h in past]
                      for mark in sorted(set(earlier))]
            for masks in product(range(2**width),repeat=senses):
                present = [[(m>>i)&1 for i in range(width)] for m in masks]
                observed, profiles = set(),set()
                for maps_for_senses in maps:
                    joined = tuple(tuple(q[p[i]] for q,p in zip(present,maps_for_senses))
                                   for i in range(width))
                    observed.add(sum(all(row) for row in joined))
                    profiles.add(tuple(sorted(joined)))
                low=high=0
                unique=True
                for group in groups:
                    counts=[sum(q[j] for j in pos) for q,pos in zip(present,group)]
                    size=len(group[0])
                    a,b=lower_upper(counts,size)
                    low+=a
                    high+=b
                    unique &= sum(0<c<size for c in counts)<=1
                assert observed==set(range(low,high+1))
                assert (len(profiles)==1)==unique
                cases +=1
                profile_cases += unique
    return dict(combinations_of_past_and_present=cases,unique_complete_collection=profile_cases)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O.')
    print(json.dumps(dict(meaning='Investigator checks only. No Ada was run.',
                          two_senses=histories(),one_group=one_group(),
                          multiple_groups=coupled()),indent=2,sort_keys=True))

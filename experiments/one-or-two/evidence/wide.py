"""Apply the actual local circuit on every consistent small complete-line record.

Generate records as subsets of total rise orders with fixed primary reports.
The alternative rebuilds a whole constrained diagram independently per stretch.
"""
from itertools import permutations, combinations
from collections import Counter
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from circuit import primary
from uses import RULES, install
from checked import check


def all_sets(line, k):
    sites = tuple(sorted(set().union(*line) | ({'N'} if k == 1 else set())))
    free = sorted(set(permutations(sites, 2)) - set(line))
    codes = set()
    for seq in permutations(sites):
        edges = set(combinations(seq,2))
        if not set(line) <= edges:
            continue
        possible = [0]
        for edge in sorted(edges-set(line)):
            bit = 1 << free.index(edge)
            possible += [code | bit for code in possible]
        codes.update(possible)
    for code in sorted(codes):
        yield tuple(edge for i, edge in enumerate(free) if code >> i & 1)


def compare(k):
    line = primary(k)
    levels = {1:1} if k == 1 else {1:1,2:3}
    results = {r:Counter() for r in RULES}
    cases = 0
    for additions in all_sets(line,k):
        cases += 1
        record = set(line + additions)
        for rule in RULES:
            local = install(k, rule, more=additions)
            seen = check(local, record, levels)
            mask = ''.join(str(int(i in seen[i])) for i in range(1,k+1))
            if k == 2:
                mask += str(int(1 in seen[2]))
            results[rule][mask] += 1
    return dict(records=cases, permissions=results,
                numerical_comparisons=cases*k*len(RULES))


if __name__ == '__main__':
    print(json.dumps({'bits':'singleton reads in order, then long use if present',
                      'one':compare(1),'two':compare(2)},sort_keys=True,indent=2))

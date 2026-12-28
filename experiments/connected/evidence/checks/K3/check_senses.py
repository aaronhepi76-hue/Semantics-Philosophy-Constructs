"""K3 r1. Run with Python 3.9+ and a study root. No study code is executed."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations, product, permutations
from pathlib import Path
import gzip
import json

BIT = (0, 1)
PAIRS = tuple(product(BIT, repeat=2))
BASIC = ('aA', 'bB')
RULES = {'plain': BASIC, 'extended': BASIC + ('aaaBBB',)}


def check(condition, *where):
    if not condition:
        raise ValueError(where)


def lines(folder, name):
    with gzip.open(folder / (name + '.jsonl.gz'), 'rt') as stream:
        return [json.loads(line) for line in stream]


@lru_cache(None)
def remainder(word, rules):
    # Enumerate every possible single erasure and check agreement recursively.
    results = {remainder(word[:i]+word[i+len(r):], rules)
               for i in range(len(word)) for r in rules if word.startswith(r, i)}
    check(len(results) <= 1, 'ambiguous reduction', word, rules)
    return next(iter(results), word)


def answer(bits):
    if not bits:
        return '!'
    return bits[0] if min(bits) == max(bits) else '?'


def unpaired_options(cycle):
    # Rebuild all matches consistent with the two unlinked multisets.
    left, right = zip(*cycle)
    return [set(zip(left, ys)) for ys in permutations(right)]


def register(folder):
    earlier, after = [lines(folder, '22-'+p) for p in ('before', 'after')]
    before, replies = [lines(folder, '23-'+p) for p in ('before', 'after')]
    check(len(earlier) == len(after) == len(before) == len(replies) == 576, 'size')
    src = [(j, e) for j,e in enumerate(earlier) if e['old'] == e['current']]
    check(len(src) == 288, 'stable subset')
    counts, codes, cross = Counter(), Counter(), Counter()
    for idx, (row, receipt) in enumerate(zip(before, replies)):
        si, gain = divmod(idx, 2)
        j, e = src[si]
        w = e['world']
        check((si, gain, w) == (row['source_index'], row['gain'], row['world']), idx)
        read = lambda s: int(remainder(s, RULES[w]) == '')
        forms = [remainder(s, BASIC) for s in e['raw']]
        check(set(forms) == {'aB', 'bA'} and forms == row['forms'], idx, 'forms')
        ref = [read('aa'+s+'BB') for s in forms]
        b = ref[e['old']]
        check(e['received'] == [0,b] and e['components']['fixed']['calibrated'] ==
              [[0,0],ref] and e['components']['fixed']['forms'] == forms, idx, '22')
        classes = [[list(p) for p in PAIRS if (p[0] != p[1]) == k] for k in BIT]
        groups = [classes[k] for k in ref]
        cycle = [classes[b][gain], classes[b][1-gain]]
        crossed = [[cycle[i][0], cycle[1-i][1]] for i in BIT]
        check(groups == row['populations'] and cycle == row['cycle']
              and crossed == row['changed'] and cycle[0] == row['query'], idx, 'pairs')
        feasible = unpaired_options(cycle)
        check(len(feasible) == 2 and set(map(tuple, crossed)) in feasible, idx, 'crossing')
        words = ['baa'+s+'BBB' for s in forms]
        # Derive each survivor directly from the challenge observation.
        def select(allow):
            return [a for i,a in enumerate(words) if allow(i)]
        def project(indices):
            def view(pair):
                return tuple(pair[q] for q in indices)
            return select(lambda i: view(cycle[0]) in set(map(view,groups[i])))
        expected = {
            'direct': select(lambda i: ref[i] == b),
            'full': project((0,1)),
            'serial': select(lambda i: cycle[0] in groups[i]),
            'first': project((0,)), 'second': project((1,)), 'repeated': project((0,0)),
            'unpaired': select(lambda i: set(map(tuple, groups[i])) in feasible),
            'crossed': select(lambda i: crossed[0] in groups[i]),
            'restored': select(lambda i: cycle[0] in groups[i]),
            'no_coverage': words, 'partial': words,
            'false_coverage': select(lambda i: cycle[0] == groups[i][0]),
        }
        check(expected == row['settings'], idx, 'before')
        results = {k: answer(list(map(read, opts))) for k, opts in expected.items()}
        check(receipt == [idx,results], idx, 'after')
        check(expected['direct'] == expected['full'] == expected['serial']
              == expected['restored'] == e['later']['fixed'], idx, 'identity')
        check(after[j]['index'] == j and after[j]['common']['fixed'] ==
              after[j]['correct_old_result'] == results['full'], idx, 'source consequence')
        check(results['unpaired'] == (0 if w == 'plain' else '?')
              and results['crossed'] == ('!' if w == 'plain' else 1-b)
              and results['false_coverage'] == ('!' if gain else b), idx, 'control')
        codes[(w, b, gain)] += 1
        counts[(w,len(expected['full']),len(expected['unpaired']))] += 1
        cross[(w, results['full'], results['crossed'])] += 1
    check(codes == Counter({(w,b,g): (144 if w == 'plain' else 72)
                             for w in RULES for b in BIT for g in BIT if w == 'extended' or not b}),
          'mask coverage')
    print('288 stable sources, 576 rows, 6912 settings and outcomes checked')
    print('World, received bit, mask:', dict(codes))
    print('World, full and unpaired option counts:', dict(counts))
    print('World, full and crossed results:', dict(cross))


def bounds(folder):
    shots = json.loads((folder / '23-bounds.json').read_text())
    check([s['n'] for s in shots] == list(range(1,8)), 'widths')
    total = 0
    for shot in shots:
        n = shot['n']
        expected = [[], []]
        for value in range(2**n):
            raw = format(value, '0%db' % n)
            expected[raw.count('1') % 2].append(list(map(int, raw)))
        check(expected == shot['profiles'], n, 'profiles')
        actual = {}
        for cols,a,b,c in shot['projections']:
            key = tuple(cols)
            check(key not in actual, n, 'repeated projection')
            actual[key] = (a,b,c)
        check(len(actual) == 2**n, n, 'missing projection')
        for r in range(n+1):
            for key in combinations(range(n),r):
                a,b = (Counter(tuple(x[k] for k in key) for x in group) for group in expected)
                if r < n:
                    check(a == b and len(a) == 2**r and set(a.values()) == {2**(n-r-1)},
                          n,key,'proper projection')
                else:
                    check(not a.keys() & b.keys(), n,key,'full intersection')
                check(actual[key] == (len(a),len(b),len(a.keys() & b.keys())),n,key,'projection')
                total += 1
    print(total, 'coordinate subsets checked at widths 1 to 7, including all 247 proper subsets')


def limits(folder):
    p = json.loads((folder / '23-partial.json').read_text())
    check(p['first'] == [[[0,0]],[[0,1]]] and p['unseen'] == [1,1], 'partial input')
    # Assume a disjoint total table with one tuple per first bit per candidate.
    completions, complete_columns = [], []
    for x,y in permutations(([1,0],[1,1])):
        groups = [p['first'][0]+[x],p['first'][1]+[y]]
        who = next(i for i,g in enumerate(groups) if p['unseen'] in g)
        completions.append(groups)
        if all(set(col) == set(BIT) for g in groups for col in zip(*g)):
            complete_columns.append(who)
    check(p['alternatives'] == completions[::-1] and complete_columns == [0], 'partial worlds')
    print('11 fits either opaque completion, only candidate 0 under full individual supports')
    for n in range(1,8):
        marginals = [{(sum(first),sum(int(a != b) for a in first))
                      for first in product(BIT,repeat=n)} for b in BIT]
        check(set.intersection(*marginals) == (set() if n%2 else {(n//2,n//2)}),
              n,'marginal collision')
    print('Lengths 1 to 7, fixed bit: column counts collide exactly for balanced even blocks')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('STUDY_ROOT', type=Path)
    folder = parser.parse_args().STUDY_ROOT / 'records'
    register(folder)
    bounds(folder)
    limits(folder)

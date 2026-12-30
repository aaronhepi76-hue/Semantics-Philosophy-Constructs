"""Examine alternative designs, with fixed offers (0, 1) and no receiver imports.

Each candidate is a pair of maps, indexed by the mark. A map gives the new
pair for each old pair in binary order. The examiner alone tracks the job.
"""
import json
from collections import Counter, deque
from itertools import combinations, permutations, product


BITS = (0, 1)
PAIRS = tuple(product(BITS, repeat=2))
FOUR = range(4)
ROWS = tuple(product(BITS, repeat=4))

# For each job, next route, successor on 0, successor on 1. Start in class 0.
# Adjacent: neither, trailing high only, permanent double.
# Position: unmarked, then 0, 1, 2 lows modulo three since the last mark.
# Runs: unmarked, even lows, odd lows with even tail, odd lows with odd tail.
JOBS = {
    'adjacent': ((0, 1, 1),       ((0, 0, 2),    (1, 2, 2))),
    'position': ((None, 1, 1, 0), ((0, 2, 3, 1), (1, 1, 1, 1))),
    'runs':     ((0, 1, 1, 0),    ((0, 2, 1, 1), (1, 1, 3, 2))),
}
ABSENT = {
    'adjacent': (0, 1, 1, 1),  # own OR mark
    'position': (1, 1, 0, 1),  # toggle on low, set on high
    'runs':     (0, 1, 1, 0),  # own XOR mark
}


def digits(row):
    return ''.join(map(str, row))


def follow(maps, word):
    state = 0
    for x in word:
        state = maps[int(x)][state]
    return state


def inspect(job, maps, read_A=BITS):
    """Saturate the reachable product, retaining a shortest past per vertex.

    Before the first position mark we still explore both successors. Only
    the route is free. A joint reader exists iff no observed pair has two
    different required routes across the entire product.
    """
    routes, steps = JOBS[job]
    todo = deque([(0, 0)])
    past = {(0, 0): ''}
    required = {}
    private_failure = joint_failure = None
    while todo:
        q, c = todo.popleft()
        word = past[q, c]
        want = routes[c]
        if want is not None:
            if read_A[PAIRS[q][0]] != want and private_failure is None:
                private_failure = word
            prior, first = required.setdefault(q, (want, word))
            if prior != want and joint_failure is None:
                joint_failure = [first, word]
        for x in BITS:
            vertex = maps[x][q], steps[x][c]
            if vertex not in past:
                past[vertex] = word + str(x)
                todo.append(vertex)
    decoder = None
    if joint_failure is None:
        decoder = ''.join(str(required[q][0]) if q in required else '-' for q in FOUR)
    return len(past), private_failure, joint_failure, decoder


def one_row(job):
    fixed = ABSENT[job]
    accepted = []
    rejected = Counter()
    for a, change in product(ROWS, FOUR):
        b = tuple(value ^ (i == change) for i, value in enumerate(a))
        # A and B use the same row convention, own bit first, mark second.
        maps = tuple(tuple(2 * (a if t else fixed)[2*s + x]
                           + (b if s else fixed)[2*t + x]
                           for s, t in PAIRS) for x in BITS)
        size, failure, _, _ = inspect(job, maps)
        if failure is None:
            accepted.append({'A': digits(a), 'B': digits(b), 'reachable_product': size})
        else:
            rejected[failure] += 1
    count = len(accepted) + rejected.total()
    assert count == 64
    return {'tested': count, 'partner_low': digits(fixed), 'private_A': len(accepted),
            'partner_high_solutions': accepted, 'first_wrong_past_counts': rejected}


def ordered_maps(upstream):
    """One mark. The first store in the order sees itself, the other sees both."""
    for unary, binary in product(PAIRS, ROWS):
        yield tuple(2 * unary[a] + binary[i] if upstream == 'A'
                    else 2 * binary[i] + unary[b]
                    for i, (a, b) in enumerate(PAIRS))


def ordered(upstream):
    maps = tuple(ordered_maps(upstream))
    assert len(maps) == len(set(maps)) == 64
    disagreements = []
    for f in maps:
        for start in FOUR:
            q = f[f[start]]
            if q != f[f[f[f[q]]]]:
                disagreements.append({'map': digits(f), 'start': digits(PAIRS[start])})

    words = ('001000000', '000000100')
    merged = sum(follow(pair, words[0]) == follow(pair, words[1])
                 for pair in product(maps, repeat=2))
    results = {}
    for job in JOBS:
        private, joint = [], []
        wrong_depth, conflict_depth = Counter(), Counter()
        tested = 0
        for pair in product(maps, repeat=2):
            tested += 1
            _, wrong, conflict, decoder = inspect(job, pair)
            if wrong is None:
                private.append(list(map(digits, pair)))
            else:
                wrong_depth[len(wrong)] += 1
            if conflict is None:
                joint.append({'maps': list(map(digits, pair)), 'reader': decoder})
            else:
                # BFS takes the shorter past first. These are the least
                # bounds on past length that already defeat every reader.
                conflict_depth[len(conflict[1])] += 1
        assert tested == 4096 and len(private) <= len(joint)
        results[job] = {'tested': tested, 'private_A': len(private), 'joint': len(joint),
                        'private_solutions': private, 'joint_solutions': joint,
                        'first_wrong_length_counts': wrong_depth,
                        'first_conflict_length_counts': conflict_depth}
    return {'one_mark_maps': len(maps), 'F2_F6_state_checks': len(maps) * 4,
            'F2_F6_differences': disagreements, 'position_pasts': words,
            'position_pasts_merged': merged, 'jobs': results}


def strict_delay():
    """B copies A even on a high. Permit any fixed reading of A alone."""
    words = ('1', '10', '11', '100', '110')
    routes, steps = JOBS['position']
    demands = [routes[follow(steps, word)] for word in words]
    results = {}
    for read in PAIRS:
        counts = Counter()
        after_two = Counter()
        failures = Counter()
        full = []
        for low, high in product(ROWS, repeat=2):
            maps = tuple(tuple(2 * row[i] + a for i, (a, _) in enumerate(PAIRS))
                         for row in (low, high))
            states = [follow(maps, word) for word in words]
            acts = [read[PAIRS[q][0]] for q in states]
            for n in (1, 3, 5):
                counts[n] += acts[:n] == demands[:n]
            if acts[:3] == demands[:3]:
                after_two[digits(PAIRS[states[1]]) + '/' + digits(PAIRS[states[2]])] += 1
            wrong = next((w for w, y, z in zip(words, acts, demands) if y != z), 'none')
            failures[wrong] += 1
            if inspect('position', maps, read)[1] is None:
                full.append([digits(low), digits(high)])
        assert failures.total() == 256
        results[digits(read)] = {'A_rules': failures.total(), 'through_1': counts[1],
                                 'through_10_and_11': counts[3],
                                 'pairs_after_10_and_11': after_two,
                                 'through_100_and_110': counts[5],
                                 'first_failure_counts': failures, 'full_A_solutions': full}
    return {'pasts': words, 'required': digits(demands), 'read_A': results}


def column(code, bit):
    return tuple(PAIRS[q][bit] for q in code)


def divisions_and_codings():
    """Runs. Permit even a different bijection at each successive length."""
    routes, steps = JOBS['runs']
    starts = ('000', '011', '110', '101')
    assert [follow(steps, w) for w in starts] == list(FOUR)
    assert [follow(steps, '0' + w) for w in starts] == list(FOUR)
    suffixes = {}
    for i, j in combinations(FOUR, 2):
        suffixes[starts[i] + '/' + starts[j]] = next(
            w for w in ('', '0', '1')
            if routes[follow(steps, starts[i] + w)] != routes[follow(steps, starts[j] + w)])

    # A balanced column up to complementation specifies one division.
    # On each mark, test equality inside each old group directly.
    groups = [r for r in ROWS if r[0] == 0 and sum(r) == 2]
    assert len(groups) == 3
    compatible = {}
    for x, old in product(BITS, groups):
        compatible[x, old] = [new for new in groups if all(
            old[i] != old[j] or new[steps[x][i]] == new[steps[x][j]]
            for i, j in combinations(FOUR, 2))]
    common = [(digits(lo), digits(hi), digits(new))
              for lo, hi, new in product(groups, repeat=3)
              if new in compatible[0, lo] and new in compatible[1, hi]]

    # Separate exhaustive check. For each pair of codings, each target bit
    # and each mark, try all four unary functions of either old bit.
    codes = list(permutations(FOUR))
    attempts = Counter()
    fits = Counter()
    survivors = []
    for old, new, target in product(codes, codes, BITS):
        out = column(new, target)
        usable = {}
        for x, source in product(BITS, repeat=2):
            inp = column(old, source)
            usable[x, source] = [digits(f) for f in PAIRS
                                 if all(f[inp[c]] == out[steps[x][c]] for c in FOUR)]
            fits[x] += bool(usable[x, source])
        for lo, hi in PAIRS:
            name = 'AB'[target] + '<-' + 'AB'[lo] + 'AB'[hi]
            attempts[name] += 1
            if usable[0, lo] and usable[1, hi]:
                survivors.append([name, digits(old), digits(new),
                                  usable[0, lo], usable[1, hi]])
    assert len(codes) == 24 and attempts.total() == 24**2 * 2 * 4
    return {'class_order_by_past': starts, 'distinguishing_suffixes': suffixes,
            'divisions': {digits(row): [list(map(digits, compatible[x, row])) for x in BITS]
                          for row in groups},
            'division_triples_checked': len(groups)**3, 'compatible_triples': common,
            'successive_coding_pairs': len(codes)**2, 'unary_maps': list(map(digits, PAIRS)),
            'single_mark_source_target_checks_per_mark': len(codes)**2 * 4,
            'single_mark_fits': fits, 'target_from_low_high_sources': attempts,
            'fits_both_marks': survivors}


def main():
    return {
        'scope': {
            'initial': '00', 'levels': [0, 1],
            'cut': 'After each past, before the next mark. Position free if no past high.',
            'one_row': 'Both keep the absent rule on a low partner. One row differs on a high partner.',
            'upstream': 'This store sees itself and the mark. The other sees both old bits and the mark.',
            'private_A': 'A directs the act. Strict delay also tests other fixed readers of A.',
            'strict_delay': 'B always copies old A. Reader digits give the route for A low then high.',
            'joint': 'Some fixed reader of both bits at the cut. Dash means free.',
            'conflict_length': 'Least bound on past length ruling out every joint reader for that design.',
            'rows': 'Local rows use own bit then mark, in order 00 01 10 11.',
            'maps': 'Low then high, each lists successors of 00 01 10 11 as 0 1 2 3.',
            'runs': 'A division is a bit column in class order. Its two lists give next columns on low and high.',
            'sources': 'A<-AB tests writing A from old A on low and old B on high, with any unary map per mark.',
        },
        'one_row': {job: one_row(job) for job in JOBS},
        'upstream': {first: ordered(first) for first in 'AB'},
        'position_strict_delay': strict_delay(),
        'runs_codings': divisions_and_codings(),
    }


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

"""Cross-check the recorded claims against bodies followed directly by the examiner."""
import json
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import physical
import theory
from receiver import Receiver


def words(edges, limit):
    for length in range(limit + 1):
        yield from product(edges, repeat=length)


def stock(word, pattern, n):
    starts = [0] * n
    for i, body in enumerate(pattern):
        if body not in pattern[:i]:
            starts[word[i][0]] += 1
    return tuple(starts)


def direct(pattern):
    last = {}
    edges = set()
    for j, body in enumerate(pattern):
        if body in last:
            edges.add((last[body], j))
        last[body] = j
    return edges


def forced_pairs(patterns):
    first = next(iter(patterns))
    return {(i, j) for i, j in combinations(range(len(first)), 2)
            if all(p[i] == p[j] for p in patterns)}


@lru_cache(None)
def outside(word, k):
    return tuple(h for h in physical.histories(word) if len(set(h)) <= k)


def receive(word, k):
    device = Receiver(k)
    emitted, positions = set(), {}
    for j, (x, y) in enumerate(word):
        grade = j % 3 + 1
        record, used = device.accept(x, y, grade)
        patterns = outside(word[:j + 1], k)
        assert device.conflict == (not patterns), (word, k, j, 'conflict')
        if not patterns:
            assert record is None and not used
            continue
        positions[record] = j
        needed = set.intersection(*(direct(h) for h in patterns))
        here = set()
        for op in used:
            a, b = positions[op.earlier], positions[op.later]
            assert (a, b) not in emitted | here
            here.add((a, b))
            left, right = a % 3 + 1, b % 3 + 1
            assert (op.left, op.right) == (left, right)
            assert op.direction == (right > left) - (right < left)
        assert emitted <= needed and here == needed - emitted, (word, k, j, needed, here)
        emitted.update(here)
    return emitted


def exact(n, edges, limit):
    tally = Counter()
    for word in words(edges, limit):
        tally['words'] += 1
        assignments = physical.histories(word)
        starts = {stock(word, a, n) for a in assignments}
        least = tuple(map(min, zip(*starts)))
        assert least in starts and least == theory.demand(word, n), word
        assert sum(least) == min(len(set(a)) for a in assignments)
        for k in (1, 2, 3):
            patterns = outside(word, k)
            answers = theory.classify(word, n, k)
            tally['bound_checks'] += 1
            emitted = receive(word, k)
            if not patterns:
                assert answers is None
                tally['inconsistent'] += 1
                continue
            assert answers is not None and len(answers) == len(word) * (len(word)-1) // 2
            assert emitted == set.intersection(*(direct(h) for h in patterns))
            reach = set(emitted)
            for mid in range(len(word)):
                reach.update({(i, j) for i, u in reach for v, j in reach if u == v == mid})
            assert reach == forced_pairs(patterns)
            for (i, j), predicted in answers.items():
                options = {a[i] == a[j] for a in patterns}
                actual = 'same' if options == {True} else 'different' if options == {False} else 'open'
                assert predicted == actual, (word, k, i, j, predicted, actual)
                tally[actual] += 1
            tally['direct_comparisons'] += len(emitted)
            if edges == DRAINS:
                gap = k - sum(least)
                ext = word + ((3, 2),) * gap
                projections = {a[:len(word)] for a in outside(ext, k)}
                assert projections == set(outside(word, sum(least)))
                tally['full_vessel_extensions'] += 1
    return dict(tally)


def subsets(items):
    for width in range(len(items)+1):
        for sub in combinations(items, width):
            yield frozenset(sub)


def all_futures():
    tally = Counter()
    for graph in subsets(ALL_EDGES):
        tally['directed_graphs'] += 1
        for word in words(sorted(graph), 4):
            k = 2
            originals = set(outside(word, k))
            nodes = list(physical.futures(word, graph, (0, 1), k))
            if not originals:
                assert not nodes
                continue
            assert nodes[0] == ((), originals)
            tally['valid_prefixes_in_graphs'] += 1
            least = theory.demand(word, 2)
            base = set(outside(word, sum(least)))
            paths = theory.stretches(word, least)
            assert paths.keys() == forced_pairs(base)
            remaining = list(theory.cuts(word, least))[-1]
            families = []
            for suffix, patterns in nodes:
                tally['reachable_sets_including_start'] += 1
                assert base <= patterns <= originals, (word, suffix)
                assert patterns == {a[:len(word)] for a in outside(word + suffix, k)}
                after = theory.demand(word + suffix, 2)
                forced = forced_pairs(patterns)
                assert forced == theory.settled_by(paths, least, after, k)
                families.append(forced)
            pairs = tuple(combinations(range(len(word)), 2))
            for required in subsets(pairs):
                if not required:
                    continue
                tally['nonempty_collections'] += 1
                actual = any(required <= f for f in families)
                predicted = theory.can_settle_together(required, paths, remaining,
                                                        k - sum(least), graph)
                assert actual == predicted, (word, required, graph, actual)
                if actual:
                    tally['settleable'] += 1
                elif all(any(p in f for f in families) for p in required):
                    tally['separately_only'] += 1
    return dict(tally)


ALL_EDGES = tuple(product(range(2), repeat=2))
DRAINS = ((1, 0), (2, 1), (3, 2))


if __name__ == '__main__':
    physical.self_check()
    print(json.dumps({
        'two_states_to_length_five': exact(2, ALL_EDGES, 5),
        'unit_drains_to_length_six': exact(4, DRAINS, 6),
        'future_closure_two_bodies': all_futures(),
    }, sort_keys=True, indent=2))

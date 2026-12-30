"""Known pairs, unrestricted contacts and one fixed observed site.

The examiner constructs each continuation offline. Replay receives a fixed
list of contacts and records just the outlet bit at each step.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from access import flatten, reduced
from bench import all_middle, blank, drive, emit, force, frame, label, on


def classes(n):
    # Every possible pulse group can be forced, with the same load increment.
    groups = defaultdict(dict)
    for length in range(3):
        for history in product(range(1 << n), repeat=length):
            s = force(blank(n), history)
            groups[reduced(s), all_middle(s).pulses].setdefault(s, history)
    return list(groups.values())


def below_mean(s, t, i):
    difference = [b - a for a, b in zip(s.loads[i], t.loads[i])]
    d = len(difference) - 1
    total = sum(difference)  # zero diagonal
    return next((j for j, x in enumerate(difference) if j != i and d*x < total), None)


def prepare(s, t, history, i, j):
    masks = tuple(flatten(history, len(s.loads), i)) + (1 << j,)
    assert drive(force(s, masks), i) == 0 < drive(force(t, masks), i)
    return masks


def construct(s, history, t, o):
    n = len(s.loads)
    read = (0, (1 << n) - 1)
    j = below_mean(s, t, o)
    prefix = []
    route = 'outlet_row'
    if j is None:
        different = all_middle(s).pulses ^ all_middle(t).pulses
        if different >> o & 1:
            return 'outlet_sign', [read]
        if different:
            # Use the current sign immediately, before any forced preparation.
            route = 'other_sign'
            i = on(different)[0]
        else:
            route = 'other_row'
            i = next(k for k in range(n) if below_mean(s, t, k) is not None)
            masks = prepare(s, t, history, i, below_mean(s, t, i))
            prefix.extend((mask, 0) for mask in masks)
            s, t = force(s, masks), force(t, masks)
            history += masks

        # Only i can vary. In exactly one candidate it writes with o.
        pair = (1 << o, 1 << i)
        prefix.append(pair)
        s, t = frame(s, *pair), frame(t, *pair)
        assert {s.pulses, t.pulses} == {1 << o, (1 << o) | (1 << i)}
        history += (s.pulses,)  # include the actual intermediate response
        j = below_mean(s, t, o)
        assert j is not None

    masks = prepare(s, t, history, o, j)
    return route, prefix + [(mask, 0) for mask in masks] + [read]


def replay(s, contacts, o):
    trace = []
    for high, medium in contacts:
        s = frame(s, high, medium)
        trace.append(str(s.pulses >> o & 1))
    return ''.join(trace)


def check(n):
    groups = classes(n)
    counts, lengths, examples = Counter(), Counter(), {}
    first_writes = 0
    states = sum(map(len, groups))
    cross_pairs = comb(states, 2) - sum(comb(len(group), 2) for group in groups)
    for o in range(n):
        checked = 0
        for a, b in combinations(groups, 2):
            s, history = next(iter(a.items()))
            t, other = next(iter(b.items()))
            route, contacts = construct(s, history, t, o)
            # Replay on every member of both classes with the same inputs.
            left, right = [{replay(u, contacts, o) for u in group} for group in (a, b)]
            assert len(left) == len(right) == 1
            x, y = left.pop(), right.pop()
            assert x[:-1] == y[:-1] and x[-1] != y[-1]
            checked += len(a) * len(b)
            counts[route] += 1
            lengths[len(contacts)] += 1
            # At four sites illustrate rotations and, for a differing current
            # sign elsewhere, a write in the copy whose history is rotated.
            if route == 'other_sign':
                writes = bool(all_middle(s).pulses & contacts[0][1])
                first_writes += writes
                if n == 4 and not writes:
                    continue
            if route not in examples and (n == 3 or history):
                examples[route] = {
                    'outlet': o + 1,
                    'forced_histories': [list(map(label, path)) for path in (history, other)],
                    'high_medium': [[label(h), label(m)] for h, m in contacts],
                    'outlet_traces': [x, y]}
        assert checked == cross_pairs
    assert sum(counts.values()) == n * comb(len(groups), 2)
    assert 0 < first_writes < counts['other_sign'] and examples.keys() == counts.keys()
    return {'states': states, 'classes': len(groups), 'outlets': n,
            'class_pairs_per_outlet': comb(len(groups), 2),
            'cross_class_state_pairs_per_outlet': cross_pairs,
            'continuations': sum(counts.values()), 'by_route': dict(counts),
            'other_sign_with_write_in_first_copy': first_writes,
            'by_length_including_readout': dict(lengths), 'examples': examples}


if __name__ == '__main__':
    emit({n: check(n) for n in (3, 4)})

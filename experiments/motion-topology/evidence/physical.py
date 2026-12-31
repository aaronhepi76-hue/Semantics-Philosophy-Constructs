"""Vary only the two contacts presented to a single two-square field."""
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wire import Board
from run_field import Run

SQUARES = {(x, y) for i in (0, 1) for x in (2*i-1, 2*i) for y in (-i, 1-i)}
P, Q = (0, 0), (1, 0)
CENTRE = P, Q


def subsets(items):
    for size in range(len(items)+1):
        yield from combinations(items, size)


def colours(steps, red):
    return {('D', step, 'r' if step[0] in red else 'b') for step in steps}


def receives(deliveries):
    return {('Y', e[1], c) for _, e, c in deliveries}


def predict(b, edges):
    """Reference using explicit traversals from occupied points, no neural rows."""
    singles, turns, arrivals, rejected = set(), set(), set(), set()
    inc = {x: sorted(e for e in edges if x in e) for x in b.V}
    for v in b.V:
        if len(inc[v]) == 1:
            sole, = inc[v]
            singles.add(('F', 1, v, sole))
            rejected.update(e for e in edges if e != sole and set(sole).intersection(e))
        if len(inc[v]) == 2:
            turns.add(('G', 1, v, tuple(inc[v])))
        for first in inc[v]:
            here, current = v, first
            for _ in b.V:
                x, = set(current) - {here}
                if x == v:
                    rejected.update(set(inc[v]) - {first, current})
                    break
                if len(inc[x]) != 2:
                    break
                arrivals.add(('Q', 1, v, first, x, tuple(inc[x])))
                other, = set(inc[x]) - {current}
                here, current = x, other
            else:
                raise AssertionError('no return or stop')
    return singles | turns | arrivals, edges - rejected


def all_pictures():
    b = Board(SQUARES)
    all_edges = set(b.edges)
    by_size = {}
    extra_links, extra_colours = [], []
    for k in range(len(b.E)+1):
        counts = Counter()
        for early in combinations(b.E, k):
            for late in combinations(b.L, k):
                present = {(x, y) for x in early for y in late if (x, y) in all_edges}
                ways = [set(zip(early, sequence)) for sequence in permutations(late)
                        if set(zip(early, sequence)) <= present]
                if not ways:
                    continue
                counts['films'] += 1
                counts['movements'] += len(ways)
                support = set.union(*ways)
                events, live = predict(b, present)
                assert support <= live
                if live != support:
                    extra_links.append([early, late, sorted(live-support)])
                    counts['films_with_extra_steps'] += 1
                for red in subsets(early):
                    counts['reads'] += 1
                    result = Run(b).form(red, set(early) - set(red), late).read()
                    assert result.blocks(0) == all_edges - present
                    assert events == {t for t in result.ever if t[0] in ('G', 'Q', 'F')}
                    assert result.blocks(1) == all_edges - live
                    assert result.delivery == colours(live, red)
                    assert result.answer == receives(result.delivery)
                    needed = receives(colours(support, red))
                    assert needed <= result.answer
                    if live != support:
                        if needed == result.answer:
                            counts['hidden_by_colours'] += 1
                        else:
                            counts['extra_colour'] += 1
                            extra_colours.append([early, late, red, sorted(result.answer-needed)])
        by_size[k] = counts
    return {'size': [b.n, b.base, len(b.edges)], 'by_early_count': by_size,
            'total': sum(by_size.values(), Counter()),
            'first_extra_step': extra_links[:1], 'first_visible_extra': extra_colours[:1]}


if __name__ == '__main__':
    print(json.dumps(all_pictures(), sort_keys=True, indent=2))

"""Record formation and use at a common later probe. Includes controls of the comparison."""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import panel, camera, corner_path, moves, marked_counts, types
from recipient import receiver, read, compare
from local import permissions


def films():
    for name in ('A', 'B', 'east_A', 'east_B'):
        yield name, panel(name)
    for name, positions, marks in (
        ('filled', set(product(range(4), repeat=2)),
         [((2, 0), (3, 0)), ((0, 2), (0, 3))]),
        ('rim', corner_path((0, 0), (2, 0), (2, 2), (0, 2)),
         [((2, 0), (2, 1)), ((0, 2), (1, 2))]),
        ('ladder', set(product(range(3), repeat=2)) - {(x, 2) for x in range(3)},
         [((0, 0), (0, 1)), ((1, 1), (1, 0))]),
        ('path', {(x, 0) for x in range(4)}, [((0, 0), (1, 0)), ((2, 0), (1, 0))])):
        sites, links = camera(positions)
        ids = tuple(links.index((sites.index(x), sites.index(y))) for x, y in marks)
        yield name, (sites, links, ids)


def union(ways):
    out = 0
    for word in ways:
        out |= word
    return out


def isolate(latch):
    """Give an identical new stimulus after discarding all earlier data from the read."""
    normal = []
    for signal in (False, True):
        interrupted = tuple(not v for v in latch)
        before = read(latch, signal)
        after = read(interrupted, signal)
        restored = read(latch, signal)
        assert before == restored and (after != before) == signal
        assert all(a == b for a, b in zip(before, after)) == (not signal)
        normal.append([before[0], after[0], restored[0]])
    return normal


def study(*, reuse=True):
    # Examiner reuses only completely identical inputs to the mark-blind kernel.
    # The cache can be disabled to repeat the identical calculations from scratch.
    settle = lru_cache(maxsize=24)(permissions) if reuse else permissions
    out = {}
    for name, (points, links, marks) in films():
        size = len(points)
        k = 34 if size >= 60 else 8
        choices = moves(size, links)
        counts = marked_counts(choices, marks)
        goal = bool(counts[1])
        opened = union(choices)
        result = dict(K=k, points=points, contacts=links, marks=marks,
                      uses=counts, runs={})
        for law in ('diagonal', 'vertical', 'reflected', 'reversed'):
            kinds = types(points, links, 'diagonal' if law == 'reversed' else law)
            if law == 'reversed':
                kinds = tuple(-s for s in kinds)
            latch, log = receiver(size, links, kinds, marks, k, settle=settle)
            assert latch == (goal,)*size and log['base']['permitted'] == opened
            for comparison in log['omissions']:
                initial = comparison['initial']
                remaining = [m for m in choices if m & ~initial == 0]
                assert remaining and union(remaining) == comparison['permitted']
            fast, method, recap = compare(size, links, kinds, marks, opened, 2*k, literal=False)
            assert all(log[x] == recap[x] for x in recap)
            assert fast == goal if fast is not None else log['kind'] == 'separate omissions'
            log.update(direction=[kinds[i] for i in marks], condition=latch[0],
                       read=isolate(latch))
            if law == 'diagonal' and name in ('east_A', 'east_B', 'rim', 'filled'):
                changed, test = receiver(size, links, kinds, marks, k, equalise=True, settle=settle)
                assert log['source_ranks'] == test['source_ranks'] and log['base'] == test['base']
                assert changed == (True,)*size and not test['omissions']
                log['comparison_made_equal'] = changed[0]
                log['unmodified_read_again'] = read(latch, True)[0]
            result['runs'][law] = log
        out[name] = result
    return dict(units='K bounds each time. Direction signs are measured early to late. '
                      'Diagonal uses x+y, reflected x-y, reversed negates x+y. '
                      'Read shows signal absent and present, for original, inverted and restored latches. '
                      'Bit j names contact j. Ranks begin at the initial marking.',
                films=out)


if __name__ == '__main__':
    print(json.dumps(study(), indent=2))

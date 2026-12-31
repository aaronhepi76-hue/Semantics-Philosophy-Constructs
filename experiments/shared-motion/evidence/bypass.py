"""A rival that omits the last permission operation, and two lists of arrivals."""
import json
import sys
from pathlib import Path
from itertools import product
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import ordered, rectangles
from board_exam import HEADINGS, displacement, list_movements
from views import moves, verify, mix, grants
from motion import from_possible, forced, read, compare
from pictures import films


def two_lists():
    early = [(1, 1), (2, 0), (2, 2), (3, 1)]
    later = [(1, 0), (1, 2), (3, 2)]
    result = []
    for extra in [(3, 0), (2, 1)]:
        matchings = list_movements(early, later+[extra])
        pairs = set()
        for m in matchings:
            table = dict((v, HEADINGS[displacement(u, v)]) for u, v in m)
            pairs.add(''.join(table[v] for v in later[:2]))
        assert [''.join(sorted({p[i] for p in pairs})) for i in range(2)] == ['NW', 'SW']
        result.append(dict(extra=extra, options=sorted(pairs), count=len(matchings)))
    assert [r['options'] for r in result] == [['NW','WS'], ['NW','WS','WW']]
    return result


def partial(size, links, K):
    # Keep each selected pair and every contact between the unpaired sites.
    chosen = forced(size, links, K)
    removed = {v for i, ends in enumerate(links) if chosen >> i & 1 for v in ends}
    return chosen | sum(1 << i for i, ends in enumerate(links) if not removed.intersection(ends))


def check_existing(pictures, prior, k):
    counts = Counter()
    for points in pictures:
        n, sites, links = ordered(points, prior)
        if n*2 != len(sites):
            continue
        choices = moves(len(sites), links)
        if not choices:
            continue
        counts['films'] += 1
        early = partial(len(sites), links, k)
        complete = 0
        for word in choices:
            complete |= word
        assert complete & ~early == 0
        counts['mask_differs'] += early != complete
        for grant in grants(sites, links):
            a, b = [from_possible(len(sites), links, k, x, **grant) for x in (early, complete)]
            for key in a:
                counts[key+'_changes_per_receiver'] += a[key] != b[key]
                if key != 'cases':
                    assert a[key] == b[key]
            assert (early != complete) == (a['cases'] != b['cases'])
    return dict(counts)


def decisive(points, edge, prior):
    n, sites, links = ordered(points, prior)
    assert n == 6 and len(sites) == 12
    result = []
    for ps, ls in [(sites, links), mix((sites, links), 63)[:2]]:
        choices = moves(len(ps), ls)
        assert len(choices) == 4
        e, = (i for i, (u,v) in enumerate(ls) if {ps[u], ps[v]} == set(edge))
        for grant in grants(ps, ls):
            b = verify(ps, ls, 6, choices, grant)
            early = b['timing']['after_singles']
            assert partial(12, ls, 6) == early == (1 << len(ls))-1
            a = from_possible(12, ls, 6, early, **grant)
            fixed = from_possible(12, ls, 6, b['timing']['permitted'], **grant)
            assert all(fixed[q] == b[q] for q in fixed)
            assert b['whole'] == a['whole'] == (False,)*12
            assert not a['required'][e] and b['required'][e]
            # Freeze the finished output and separately replace just one retained input.
            last = b['required']
            new = b['held'][:e]+(a['held'][e],)+b['held'][e+1:]
            altered = compare(new)
            assert [i for i, val in enumerate(last) if altered[i] != val] == [e]
            for pulse in [False, True]:
                assert read(last, pulse)[e] == pulse
                assert not read(altered, pulse)[e] and not read(a['required'], pulse)[e]
                assert read(compare(b['held']), pulse) == read(last, pulse)
            result.append(dict(early=a['held'][e], late=b['held'][e],
                               last_visit=b['timing']['settled']))
    assert result[:2] == result[2:]
    return result[:2]


def study():
    corner = set(product((0, 1), repeat=2))
    first = corner | set(product((2, 3), (3, 4))) | {(2,0),(3,0),(3,1),(3,2)}
    second = corner | set(product((4, 5), (3, 4))) | {(2,1),(3,1),(4,1),(4,2)}
    samples = [(first, ((3,1),(3,0))), (second, ((3,1),(4,1)))]
    evidence = {'separate_lists': two_lists(), 'cases': []}
    for prior in (0,1):
        row = dict(parity=prior,
                   board=check_existing(rectangles(4,4), prior, 8),
                   drawings=[check_existing(films(m).values(), prior, 4*m) for m in (3,5,9)],
                   decisive=[decisive(points, edge, prior) for points, edge in samples])
        assert row['board']['films'] == 3130 and row['board']['mask_differs'] == 60
        assert sum(v['films'] for v in row['drawings']) == 51
        assert sum(v['mask_differs'] for v in row['drawings']) == 3
        evidence['cases'].append(row)
    return evidence


if __name__ == '__main__':
    print(json.dumps(study(), indent=2))

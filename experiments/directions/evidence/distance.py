"""A fixed heading at every mark. The examiner also checks the earlier small example."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import camera, types, moves, marked_counts
from paired import support
from recipient import compare, read, receiver
from source_trials import isolate
from witness import drawings, inputs


def early_comparison():
    rows = ['##.....', '#####..', '..#.#..', '..#####', '.....##']
    points = {(x-2, y-1) for y, r in enumerate(rows) for x, c in enumerate(r) if c == '#'}
    result = []
    for swap, marks, expected in (
        (1, [((-1, 0), (-2, 0)), ((3, 2), (4, 2))], 'turn'),
        (0, [((0, 0), (1, 0)), ((2, 2), (1, 2))], 'straight')):
        sites, links = camera(points, swap)
        ids = tuple(links.index((sites.index(x), sites.index(y))) for x, y in marks)
        for i in ids:
            u, v = links[i]
            a, = (x for x, y in links if y == v and u != x)
            straight = all(x+y == 2*t for x, y, t in zip(sites[u], sites[a], sites[v]))
            assert straight == (expected == 'straight')
        counts = marked_counts(moves(len(sites), links), ids)
        assert counts == ([2, 4, 2] if swap else [4, 0, 4])
        result.append(dict(earlier_parity=swap, marks=marks, late_ends=expected, uses=counts))
    return result


def trial(g, b):
    name, points, a_ids, b_ids = inputs(g)
    sites, links = camera(points)
    size = len(sites)
    n = size//2
    ids = b_ids if b else a_ids
    pair = tuple(links.index((sites.index(x), sites.index(y))) for x, y in ids)
    allowed = support(n, links)
    assert allowed is not None
    answer = not b
    law = 'north' if name == 'north' else 'axis'
    kinds = types(sites, links, law)
    out, method, info = compare(size, links, kinds, pair, allowed, 2*n, literal=False)
    assert out is True and method == 'equal reports'
    bad = dict(law=law, marked_kinds=[kinds[j] for j in pair],
               branch=method, condition=out, difference=info['first_difference'])
    # Apply the actual law. The two sources may be interchangeable when A
    # uses two identical translated or reflected small loops.
    kinds = types(sites, links, 'diagonal')
    out, method, info = compare(size, links, kinds, pair, allowed, 2*n, literal=False)
    omissions = []
    if out is None:
        drop1, drop2 = method
        for drop, keep in [(drop1, drop2), (drop2, drop1)]:
            after = support(n, links, drop)
            assert after is not None
            omissions.append(bool(after >> keep & 1))
        out = any(omissions)
    assert out == answer
    good = dict(marked_kinds=[kinds[j] for j in pair], condition=out,
                difference=info['first_difference'], omissions=omissions)
    if name == 'same-1':
        K = 38
        assert n == K
        result, log = receiver(size, links, kinds, pair, K)
        assert result == (answer,)*size and log['base']['permitted'] == allowed
        assert all(log[k] == info[k] for k in info)
        for work in log['omissions']:
            drop = ((1 << len(links))-1-work['initial']).bit_length()-1
            assert work['permitted'] == support(n, links, drop)
        other, new = receiver(size, links, kinds, pair, K, equalise=True)
        restored, again = receiver(size, links, kinds, pair, K)
        assert restored == result and log == again
        assert other == (True,)*size and log['source_ranks'] == new['source_ranks']
        assert not new['omissions'] and new['base'] == log['base']
        good.update(K=K, local=log, forced_equal=new['kind'], read=isolate(result),
                    high_probe=[read(v, True)[0] for v in (result, other, restored)])
        wrong, log = receiver(size, links, types(sites, links, law), pair, K)
        assert wrong == (True,)*size and log['kind'] == bad['branch']
        bad['local'] = log
    return dict(drawing=name, index=g.offset, film='B' if b else 'A', expected=answer,
                points=size, marks=ids, inadequate=bad, diagonal=good)


if __name__ == '__main__':
    shapes = list(drawings())
    shapes.append(shapes[1]._replace(offset=1))
    results = [trial(g, b) for g in shapes for b in (False, True)]
    print(json.dumps(dict(
        key='First difference counts refinements. The start is zero. Null means equal '
            'through stability. Table masks are computed by a matching and cycle check. '
            'Only same-1 here also runs local gates, floods, omissions and the later read.',
        small=early_comparison(), same=results), indent=2))

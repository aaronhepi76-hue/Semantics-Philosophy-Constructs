"""Examiner for unit square-grid contact graphs. No movement data enter a recipient."""
from itertools import permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import ordered
from motion import full, read


def moves(size, links):
    """Enumerate the full reference before and after a wire renaming."""
    ports = [[] for _ in range(size)]
    for i, (u, v) in enumerate(links):
        ports[u].append((i, v))
        ports[v].append((i, u))

    def extend(available, current):
        if not available:
            yield current
            return
        v = min(available, key=lambda p: (sum(w in available for i, w in ports[p]), p))
        for i, w in ports[v]:
            if w in available:
                yield from extend(available-{w, v}, current | (1 << i))

    return sorted(extend(set(range(size)), 0))


def units(points, links):
    return tuple((points[b][0]-points[a][0], points[b][1]-points[a][1])
                 for a, b in links)


def grants(points, links):
    """Supply absolute axes or only comparisons between two wires at one meeting."""
    vectors = units(points, links)
    assert all(abs(x)+abs(y) == 1 for x, y in vectors)
    axes = tuple(1 if x else 2 for x, y in vectors)
    incident = [[] for p in points]
    for i, (u, v) in enumerate(links):
        incident[u].append((i, v))
        incident[v].append((i, u))
    meetings = []
    for (x, y), row in zip(points, incident):
        # Only this equality at each occurrence of the table reaches the second rule.
        meetings.append({(i, j): (points[v][0]+points[w][0], points[v][1]+points[w][1])
                         == (2*x, 2*y) for (i, v), (j, w) in permutations(row, 2)})
    return dict(axes=axes), dict(meetings=tuple(meetings))


def contrast(sites, links, movement):
    """The examiner knows the actual axes and origins of each movement."""
    vectors = units(sites, links)
    n = len(sites)//2
    allowed = 0
    common = movement[0]
    agreements = [set() for _ in links]
    whole = set()
    for word in movement:
        allowed |= word
        common &= word
        step = {}
        for i, (u, v) in enumerate(links):
            if word >> i & 1:
                step[u] = step[v] = vectors[i]
        assert len(step) == 2*n
        whole.add(len(set(step.values())) == 1)
        for (u, v), possible in zip(links, agreements):
            possible.add(step[u] == step[v])
    assert len(whole) == 1 and (True not in whole or len(movement) == 1)
    required = tuple(q == {False} for q in agreements)
    cases = tuple('possible' if allowed >> i & 1 else
                  'different' if q == {False} else
                  'equal' if q == {True} else 'optional' for i, q in enumerate(agreements))
    return dict(whole=(True in whole,)*len(sites), required=required, cases=cases,
                allowed=allowed, compulsory=common)


def verify(sites, links, K, choices, given):
    """The examiner reads the points and movements. The device receives neither."""
    n = len(sites)//2
    ref = contrast(sites, links, choices)
    actual = full(n*2, links, K, **given)
    for label in ('whole', 'required', 'cases'):
        assert ref[label] == actual[label]
    assert actual['timing']['permitted'] == ref['allowed']
    assert actual['leaf'] == actual['whole']
    assert actual['paired'] & ~ref['compulsory'] == 0
    assert (actual['paired'].bit_count() == n) == (len(choices) == 1)
    for label in ('whole', 'required', 'leaf'):
        held = actual[label]
        assert read(held, True) == held and not any(read(held, False))
    return actual


def mix(data, seed):
    """Permute inside each time role and reshuffle wires independently."""
    sites, links = data
    gen = Random(seed)
    n = len(sites)//2
    order = gen.sample(range(n), n)+gen.sample(range(n, 2*n), n)
    change = {old: new for new, old in enumerate(order)}
    wires = gen.sample(range(len(links)), len(links))
    new = tuple((change[links[i][0]], change[links[i][1]]) for i in wires)
    return tuple(sites[i] for i in order), new, wires


def run(points, prior, K, shuffle=True):
    n, sites, links = ordered(points, prior)
    if 2*n != len(sites):
        return
    choices = moves(n*2, links)
    if not choices:
        return
    results = [verify(sites, links, K, choices, g) for g in grants(sites, links)]
    named, relative = results
    assert named['required'] == relative['required'] and named['whole'] == relative['whole']
    for (a, b), (i, j), d in zip(named['held'], relative['held'], units(sites, links)):
        rev = {1: 2, 2: 1, 3: 3}
        assert ((a, b) if d[0] else (rev[a], rev[b])) == (i, j)
    if shuffle:
        ps, ls, ids = mix((sites, links), 137*len(sites)+17*len(links)+prior)
        alt = moves(len(ps), ls)
        assert len(alt) == len(choices)
        for g, ordinary in zip(grants(ps, ls), results):
            renamed = verify(ps, ls, K, alt, g)
            for label in ('required', 'held', 'cases'):
                assert renamed[label] == tuple(ordinary[label][i] for i in ids)
            assert renamed['whole'] == ordinary['whole']
    return sites, links, choices, named, relative

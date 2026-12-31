"""Examiner drawings and checks. Run with python3 -ISB pictures.py.

The proposed paths give the intended wiring. Reconstruct all unit contacts
from occupied points independently and search all pairings on those contacts.
Early differences in the neighbourhoods, extra contacts, missing or additional
movements or a wrong pair of headings at st would refute the preparations.
films(m) supplies occupied sites to the examiner. Coordinates increase right and down.
"""
from collections import Counter
from itertools import combinations, product
import json


S, T = (0, 0), (1, 0)
FIRST = ('old1', 'old2', 'old3', 'old4')
NINE = tuple(a+b for a, b in product('HVD', repeat=2))
GROUPS = (FIRST, NINE+('forced', 'variable'), ('straight', 'bent'))
COMPASS = {(1, 0): 'E', (-1, 0): 'W', (0, -1): 'N', (0, 1): 'S'}
OPPOSITE = dict(zip('EWNS', 'WESN'))
AXIS = dict(zip('EWNS', 'HHVV'))


def drawings(m):
    """Polylines including their corners. Every segment includes all unit steps."""
    if m < 3 or m % 2 != 1:
        raise ValueError('m must be odd and at least three')

    def arms(root, h, v):
        x, y = root
        sign = -1 if root == S else 1
        return [(x+sign*h, y), root, (x, y+sign*v)]

    def side(root, kind):
        if kind == 'H':
            return arms(root, 2*m-1, 2*m)
        if kind == 'V':
            return arms(root, 2*m, 2*m-1)
        a, _, b = arms(root, m, m)
        return [root, a, (a[0], b[1]), b, root]

    st = [S, T]
    result = {name: [[(-m, 0), S], st, side(T, k)]
              for name, k in zip(FIRST[:3], 'HVD')}
    result['old4'] = [[(-m-1, 0), S], st, arms(T, 2*m-2, 2*m)]
    for a, b in NINE:
        result[a+b] = [side(S, a), st, side(T, b)]
    result['forced'] = [arms(S, 2*m-2, 2*m), st, arms(T, 2*m, 2*m)]
    result['variable'] = [[S, (0, -m), (m+1, -m), (m+1, 0), S],
                          [(2-2*m, 0), S], [T, (1, 2*m)]]
    result['straight'] = [[(1-4*m, 0), (4*m, 0)]]
    result['bent'] = [[(1-4*m, 0), (4*m-1, 0), (4*m-1, 1)]]
    return result


def steps(paths):
    for path in paths:
        for (x, y), (a, b) in zip(path, path[1:]):
            length = abs(x-a)+abs(y-b)
            assert (x == a) != (y == b)
            dx, dy = (a-x)//length, (b-y)//length
            for _ in range(length):
                yield (x, y), (x+dx, y+dy)
                x, y = x+dx, y+dy


def films(m):
    """Return the occupied point set of each film, without a time assignment."""
    return {name: {p for edge in steps(paths) for p in edge}
            for name, paths in drawings(m).items()}


def contacts(points, paths):
    adj = {p: set() for p in points}
    for p, q in combinations(points, 2):
        if abs(p[0]-q[0])+abs(p[1]-q[1]) == 1:
            adj[p].add(q)
            adj[q].add(p)
    intended = sorted(tuple(sorted(e)) for e in steps(paths))
    assert intended == sorted((p, q) for p in adj for q in adj[p] if p < q)
    assert T in adj[S]
    return adj


def shells(adj, prior):
    """Distance from {s,t}. Record every incident wire even at the boundary."""
    seen, fringe = set(), {S, T}
    out = []
    while fringe:
        out.append({(p, sum(p) % 2 == prior, frozenset(adj[p])) for p in fringe})
        seen.update(fringe)
        fringe = set().union(*(adj[p] for p in fringe))-seen
    assert seen == set(adj)
    return out


def distances(group, layers):
    def sites(shell):
        return {(p, role) for p, role, wires in shell}

    counts = Counter()
    for a, b in combinations(group, 2):
        left, right = layers[a], layers[b]
        d = next(i for i, (x, y) in enumerate(zip(left, right)) if x != y)
        # Induced contacts within a ball are determined by its occupied sites.
        assert sites(left[d]) == sites(right[d])
        assert sites(left[d+1]) != sites(right[d+1])
        counts[d] += 1
    return dict(sorted(counts.items()))


def pairings(adj, early, late):
    """Try every available partner of a chosen early point, with no axis test."""
    if not early:
        assert not late
        yield frozenset()
        return
    p = min(early, key=lambda x: (len(adj[x] & late), x))
    for q in sorted(adj[p] & late):
        for rest in pairings(adj, early-{p}, late-{q}):
            yield rest | {(p, q)}


def heading(p, q):
    return COMPASS[q[0]-p[0], q[1]-p[1]]


def prediction(name, prior):
    options = dict(H='W', V='N', D='WN')
    if name in NINE:
        pairs = [a+b for a, b in product(*(options[k] for k in name))]
    else:
        pairs = dict(old1=['WW'], old2=['WN'], old3=['WW', 'WN'], old4=['EE'],
                     forced=['EE'], variable=['EE', 'NW'],
                     straight=['WW'], bent=['WW'])[name]
    if prior:
        pairs = [OPPOSITE[b]+OPPOSITE[a] for a, b in pairs]
    return sorted(pairs)


def check_contacts(edges, moves, reports, axes, totals):
    components = {p: {p} for p in axes}
    for p, q in set().union(*moves):
        joined = components[p] | components[q]
        for z in joined:
            components[z] = joined
    for p, q in edges:
        pairs = {row[p]+row[q] for row in reports}
        used = sum((p, q) in move for move in moves)
        differences = {a != b for a, b in pairs}
        assert (differences == {True}) == axes[p].isdisjoint(axes[q])
        if not used:
            assert q not in components[p]
            left, right = {a for a, b in pairs}, {b for a, b in pairs}
            assert pairs == {a+b for a, b in product(left, right)}
            assert all(a != OPPOSITE[b] for a, b in pairs)
            assert (differences == {False}) == (axes[p] == axes[q] and len(axes[p]) == 1)
        use = 'impossible' if not used else 'compulsory' if used == len(moves) else 'variable'
        relation = 'optional'
        if len(differences) == 1:
            relation = 'always_different' if True in differences else 'always_equal'
        totals[use+'_'+relation] += 1


def examine(adj, name, prior, m, totals):
    early = {p for p in adj if sum(p) % 2 == prior}
    late = set(adj)-early
    assert len(early) == len(late)
    edges = {(p, q) for p in early for q in adj[p]}
    assert all(q in late for p, q in edges)
    cycles = name.count('D') if name in NINE else int(name in ('old3', 'variable'))
    assert len(edges) == len(adj)-1+cycles
    moves = list(pairings(adj, early, late))
    assert len(moves) == len(set(moves)) == 2**cycles
    totals.update(films=1, sites=len(adj), contacts=len(edges), movements=len(moves))
    reports, common = [], []
    for move in moves:
        at = {z: heading(p, q) for p, q in move for z in (p, q)}
        assert move <= edges and set(at) == set(adj)
        reports.append(at)
        if len(set(at.values())) == 1:
            common.append(at[S])
        if name == 'bent':
            assert Counter(at[p] for p in early) == (
                Counter(E=4*m-1, S=1) if prior else Counter(W=4*m-1, N=1))
    assert common == (['E' if prior else 'W'] if name == 'straight' else [])
    axes = {z: {AXIS[row[z]] for row in reports} for z in adj}
    assert bool(common) == (len(set().union(*axes.values())) == 1)
    check_contacts(edges, moves, reports, axes, totals)

    u, v = (T, S) if prior else (S, T)
    pairs = sorted(row[u]+row[v] for row in reports)
    used = sum((u, v) in move for move in moves)
    assert pairs == prediction(name, prior)
    assert used == int(name in ('old4', 'forced', 'variable'))
    return set(moves), ' '.join(pairs), used, ''.join(common)


def check():
    totals, distances_by_size, at_st = Counter(), {}, {}
    for m in (3, 5, 9):
        plans = drawings(m)
        points = films(m)
        assert tuple(points) == sum(GROUPS, ())
        graphs = {name: contacts(ps, plans[name]) for name, ps in points.items()}
        runs, current = {}, {}
        for prior in (0, 1):
            layers = {name: shells(adj, prior) for name, adj in graphs.items()}
            first = [distances(group, layers) for group in GROUPS]
            assert [min(d) for d in first] == [m, m, 4*m-2]
            if prior:
                assert distances_by_size[m] == first
            else:
                distances_by_size[m] = first
            for name, adj in graphs.items():
                assert len(adj) == (5*m+1 if name in FIRST else 8*m)
                moves, pairs, used, common = examine(adj, name, prior, m, totals)
                if prior:
                    assert moves == {frozenset((q, p) for p, q in f) for f in runs[name]}
                else:
                    runs[name] = moves
                row = current.setdefault(name, dict(used=used))
                key = 'odd' if prior else 'even'
                row[key] = pairs
                assert row['used'] == used
                if common:
                    row['common_'+key] = common
        assert not at_st or current == at_st
        at_st = current
    return dict(totals=totals,
                scope='Both role orders at m = 3, 5, 9. Contact counts classify use and '
                      'equality of the two selected displacements across all movements.',
                radius_key='Unordered film pairs by first differing radius from {s,t} '
                           'including boundary incidences. Sites alone differ one step later. '
                           'Groups in order: first four, nine plus two controls, straight/bent. '
                           'Identical counts for each time order.',
                radii=distances_by_size,
                st_key='Same at all sizes. Parity names the earlier sites. One pair of compass '
                       'headings per movement, departure then arrival. Used counts movements '
                       'using this contact. Only whole-film translations have a common entry.',
                st=at_st)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2, sort_keys=True))

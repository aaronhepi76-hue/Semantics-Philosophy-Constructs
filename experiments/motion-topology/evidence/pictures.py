"""Independent finite picture checks for moving-square, a84b6dc, tests.md §3.

The inputs are positions. Every axial contact is eligible and every point
must be used exactly once. Compare direct assignments with an independent
fixed-source recurrence, then test the proposed examples against both.
This is an investigator's calculation with no field, relays or interventions.
Run with python3 -ISB pictures.py > pictures.json
"""
from collections import Counter
from functools import cache
from itertools import combinations, pairwise
import json


def walk(*corners):
    """All lattice points in order. Repeat the first corner to close a path."""
    result = [corners[0]]
    for (x, y), (xx, yy) in pairwise(corners):
        n = abs(xx - x) + abs(yy - y)
        assert n and (x == xx or y == yy)
        dx, dy = (xx - x) // n, (yy - y) // n
        result.extend((x + j * dx, y + j * dy) for j in range(1, n + 1))
    return result


def intended(*paths):
    return {frozenset(pair) for path in paths for pair in pairwise(path)}


def components(neighbours, omit=()):
    remaining = neighbours.keys() - set(omit)
    n = 0
    while remaining:
        n += 1
        pending = [remaining.pop()]
        while pending:
            new = neighbours[pending.pop()] & remaining
            remaining -= new
            pending.extend(new)
    return n


def assignments(neighbours, sources, free):
    """Expand every choice of the source with fewest destinations left."""
    if not sources:
        yield {}
        return
    u = min(sources, key=lambda s: (len(neighbours[s] & free), s))
    for v in sorted(neighbours[u] & free):
        for tail in assignments(neighbours, sources - {u}, free - {v}):
            yield {u: v, **tail}


def recount(sources, targets):
    """Alternate count, fixed x,y order. Rebuild contacts by displacements."""
    ordered = sorted(sources)
    options = [{(x+1, y), (x-1, y), (x, y+1), (x, y-1)} for x, y in ordered]

    @cache
    def suffix(free):
        if not free:
            return 1
        i = len(ordered) - len(free)
        return sum(suffix(free - {v}) for v in free & options[i])

    start = frozenset(targets)
    total = suffix(start)
    # Count assignments through each step using every prefix and its suffixes.
    prefixes = Counter({start: 1})
    through = {}
    for u, possible in zip(ordered, options):
        following = Counter()
        for v in possible & targets:
            through[u, v] = 0
            for free, count in prefixes.items():
                if v in free:
                    after = free - {v}
                    through[u, v] += count * suffix(after)
                    following[after] += count
        prefixes = following
    assert total == prefixes[frozenset()]
    suffix.cache_clear()
    return total, through


class Film:
    """Coordinates are disjoint between times in all these examples."""
    def __init__(self, early, late):
        self.early, self.late = set(early), set(late)
        assert len(early) == len(self.early) == len(self.late) == len(late)
        assert self.early.isdisjoint(self.late)
        self.adj = {p: set() for p in self.early | self.late}
        for x, y in self.early:
            for a, b in self.late:
                if abs(a - x) + abs(b - y) == 1:
                    self.adj[x, y].add((a, b))
                    self.adj[a, b].add((x, y))
        self.moves = list(assignments(self.adj, self.early, self.late))
        self.hits = {(u, v): sum(m[u] == v for m in self.moves)
                     for u in self.early for v in self.adj[u]}
        assert recount(self.early, self.late) == (len(self.moves), self.hits)
        self.edges = {frozenset(pair) for pair in self.hits}
        self.degrees = Counter(map(len, self.adj.values()))

    def patterns(self, marks):
        assert set(marks) <= self.hits.keys()
        return Counter(''.join('1' if m[u] == v else '0' for u, v in marks)
                       for m in self.moves)

    def stats(self):
        return dict(per_side=len(self.early), edges=len(self.edges),
                    components=components(self.adj), degrees=self.degrees,
                    assignments=len(self.moves),
                    excluded=sorted(e for e, n in self.hits.items() if not n),
                    compulsory=sorted(e for e, n in self.hits.items()
                                      if n and n == len(self.moves)))


def grid(points, early_parity):
    early = {p for p in points if sum(p) % 2 == early_parity}
    return Film(early, set(points) - early)


def line_cases():
    results = {}
    for targets in ('2468', '0246'):
        f = Film([(int(x), 0) for x in '1357'], [(int(x), 0) for x in targets])
        assert f.edges == intended(sorted(f.adj))
        # The smallest ring with distinct labels 0 through 8 gives the same
        # contacts. Neither picture pair occupies both sides of the seam.
        assert f.hits.keys() == {(u, v) for u in f.early for v in f.late
                                 if (u[0] - v[0]) % 9 in (1, 8)}
        assert len(f.moves) == 1
        result = {}
        for x in (4, 6):
            mark = (3, 0), (x, 0)
            result[f'3->{x}'] = dict(adjacent=mark in f.hits, uses=f.hits.get(mark, 0))
        assert result['3->4'] == dict(adjacent=True, uses=int(targets == '2468'))
        assert not result['3->6']['adjacent']
        results['1357->' + targets] = dict(f.stats(), queries=result)
    return results


def fixed_square():
    late = {(1, 0), (0, 1), (1, 2), (2, 1), (2, 3), (3, 2)}
    common = {(0, 0), (1, 1), (1, 3), (2, 2), (3, 1)}
    u, v = (1, 1), (2, 1)
    result = {}
    for extra in ((3, 3), (0, 2)):
        f = Film(common | {extra}, late)
        assert intended([u, v, (2, 2), (1, 2), u]) <= f.edges
        assert f.moves
        suppliers = f.adj[1, 0] | f.adj[0, 1]
        if extra == (3, 3):
            assert suppliers == {(0, 0), u} and not f.hits[u, v]
            first = f
        else:
            assert any(m[u] == v and m[extra] == (0, 1) for m in f.moves)
            assert all(f.adj[p] == first.adj[p] for p in (u, v))
            assert len(f.edges) == len(first.edges)
            assert components(f.adj) == components(first.adj)
        result[str(extra)] = dict(f.stats(), marked_uses=f.hits[u, v],
                                  suppliers_for_pair=sorted(suppliers))
    return dict(mark=[u, v], neighbours=[sorted(f.adj[p]) for p in (u, v)],
                by_added_early=result)


def colours(f, red, targets):
    # Letters list what the targets receive in the given order.
    received = Counter()
    for m in f.moves:
        reached = {m[u] for u in red}
        received[''.join('R' if t in reached else 'B' for t in targets)] += 1
    return received


def ladders():
    early = [(i, i % 2) for i in range(4)]
    late = [(i, 1 - i % 2) for i in range(4)]
    f = Film(early, late)
    films = {}
    for code in ('RBRB', 'BRRB'):
        red = {u for u, c in zip(early, code) if c == 'R'}
        received = colours(f, red, late)
        candidates = [sorted(x for x, y in red & f.adj[t]) for t in late[:2]]
        joint = sum(n for s, n in received.items() if s.startswith('RR'))
        assert (joint > 0) == (code == 'RBRB')
        assert any(a != b for a in candidates[0] for b in candidates[1])
        films[code] = dict(received=received, red_candidates_by_column=candidates,
                           red_in_first_two=joint)
    assert f.patterns([(early[1], late[0]), (early[0], late[1])]).keys() == {'00', '11'}
    return dict(f.stats(), by_early_colours=films)


def perimeter():
    path = walk((0, 0), (2, 0), (2, 2), (0, 2), (0, 0))
    early, late = path[1::2], path[:-1:2]
    f = Film(early, late)
    assert f.edges == intended(path)
    red = {path[1], path[5]}
    received = colours(f, red, late)
    assert all({s[i] for s in received} == {'R', 'B'} for i in range(4))
    assert red & f.adj[path[2]] == {path[1]} and red & f.adj[path[4]] == {path[5]}
    both = {f'2,{j}': sum(n for s, n in received.items() if s[1] == s[j//2] == 'R')
            for j in (4, 6)}
    assert both == {'2,4': 0, '2,6': 1}
    return dict(f.stats(), received_at_0246=received, both_red=both)


def triple():
    places = {name: (x, y) for y, row in enumerate(('AaBb', 'cCdD', 'EeFf'))
              for x, name in enumerate(row)}
    early = [places[c] for c in 'abcdef']
    late = [places[c] for c in 'ABCDEF']
    f = Film(early, late)
    names = ['cA', 'bB', 'dC']
    marks = [(places[u], places[v]) for u, v in names]
    joint = f.patterns(marks)
    witnesses = {'000': 'ADEBCF', '110': 'CBADEF', '101': 'BDACEF', '011': 'ABECFD'}
    for bits, word in witnesses.items():
        m = dict(zip(early, (places[c] for c in word)))
        assert m in f.moves
        assert bits == ''.join(str(int(m[u] == v)) for u, v in marks)
    absent = sorted({format(i, '03b') for i in range(8)} - joint.keys())
    assert absent == ['001', '111'] and f.adj[places['a']] == {v for u, v in marks}
    pairs = {}
    for i, j in combinations(range(3), 2):
        counts = f.patterns([marks[i], marks[j]])
        assert counts.keys() == {'00', '01', '10', '11'}
        pairs[names[i] + ',' + names[j]] = counts
    return dict(f.stats(), marks=names, joint=joint, absent=absent, pairs=pairs,
                checked_witnesses_abcdef=witnesses)


P, Q, FIRST = (0, 1), (-1, 1), (1, 1)


def terminal(side, variant, extra):
    """Build a proposed path and circle. All contacts are rederived below."""
    def place(x, y):
        return (2 + extra + x if side == 'right' else -4 - extra - x, y)
    start = P if side == 'right' else Q
    a, b, c = place(-1, 1), place(0, 0), place(1, 1)
    if variant == 'E':
        last = place(0, 1)
        path = walk(start, a, last)
    else:
        last = place(1, 0)
        path = walk(start, a, place(-1, 0), b)
    loop = walk(b, place(0, -2), place(3, -2), place(3, 1), c, last, b)
    assert len(set(loop)) == len(loop) - 1 == 12
    assert set(path) & set(loop) == {path[-1]}
    return path, loop, a


def three_circles(extra):
    square = [P, Q, (-1, 2), (0, 2), P]
    results = {}
    for right, left in [('E', 'FG'), ('FG', 'E')]:
        r, r_loop, a = terminal('right', right, extra)
        l, l_loop, _ = terminal('left', left, extra)
        paths = square, r, r_loop, l, l_loop
        f = grid(set().union(*paths), 1)
        assert f.edges == intended(*paths)
        assert f.degrees == {2: len(f.adj) - 4, 3: 4} and components(f.adj) == 1
        lengths = [len(r) - 1, len(l) - 1]
        if right == 'E':
            first = f
            assert lengths == [2 + extra, 4 + extra]
            assert len(f.moves) == f.hits[P, FIRST] == 4 and f.hits[P, Q] == 0
        else:
            assert lengths == [3 + extra, 3 + extra]
            assert len(f.moves) == 8 and f.hits[P, Q] == 4 and f.hits[P, FIRST] == 0
            assert first.late == f.late and first.degrees == f.degrees
            assert first.adj[P] == f.adj[P] and first.adj[Q] == f.adj[Q]
        assert (a == FIRST) == ((P, a) in f.hits) == (extra == 0)
        assert a in f.late and (not extra or all(m[P] != a for m in f.moves))
        results[right + '/' + left] = dict(
            f.stats(), approach_lengths_right_left=lengths,
            red_from_P=[[v, f.hits[P, v]] for v in sorted(f.adj[P])],
            red_at_Q=f.hits[P, Q], blue_at_Q=len(f.moves) - f.hits[P, Q],
            red_at_first=f.hits[P, FIRST], red_at_right_A=f.hits.get((P, a), 0))
    changed = first.early ^ f.early
    nearest = min(abs(x-a0) + abs(y-b0) for x, y in changed for a0, b0 in (P, Q))
    assert nearest == extra + 2
    return dict(added_per_side=extra, right_A=a, first=FIRST,
                loops=[len(set(loop)) for loop in (r_loop, square, l_loop)],
                changed_early=sorted(changed), nearest_change_to_P_or_Q=nearest,
                same_late=first.late == f.late,
                by_right_left=results)


def tight_group(f, matching, outside, destination):
    """Least tight source side whose neighbours contain destination.

    In a tight set the matching partners exhaust its neighbourhood, so it
    contains the owner of every neighbour. Conversely this closure gives
    tightness. Test uniqueness by trying every additional source as a seed.
    """
    owner = {v: u for u, v in matching.items()}

    def closure(seed):
        group = {seed}
        pending = [seed]
        while pending:
            for v in f.adj[pending.pop()]:
                if owner[v] not in group:
                    group.add(owner[v])
                    pending.append(owner[v])
        return group

    least = closure(owner[destination])
    if outside in least:
        return None
    reached = set().union(*(f.adj[u] for u in least))
    assert destination in reached and len(reached) == len(least)
    assert all(outside in closure(s) for s in matching.keys() - least)
    return least


def linked(d, w, W):
    a = walk((0, 0), (-w, 0), (-w, d), (0, d), (0, 0))
    b = walk((1, 0), (2, 0), (2, d), (1, d), (1, d+2),
             (1+W, d+2), (1+W, -2), (1, -2), (1, 0))
    left, right = set(a), set(b)
    assert len(left) == len(a) - 1 == 2 * (w + d)
    assert len(right) == len(b) - 1 == 2 * (d + W + 5)
    f = grid(left | right, 0)
    links = sorted(((u, v) for u, v in f.hits if (u in left) != (v in left)),
                   key=lambda pair: pair[0][1])
    assert [set(e) for e in links] == [{(0, y), (1, y)} for y in (0, d)]
    assert f.edges == intended(a, b, *links)
    assert f.degrees == {2: len(f.adj) - 4, 3: 4}
    assert all(components(f.adj, [p]) == 1 for p in f.adj)
    patterns = f.patterns(links)
    assert patterns == ({'00': 4, '11': 1} if d % 2 else {'00': 4})
    assert {e for e, n in f.hits.items() if not n} == (set() if d % 2 else set(links))
    u, v = links[0]
    for m in f.moves:
        early = tight_group(f, m, u, v)
        late = tight_group(f, {y: x for x, y in m.items()}, v, u)
        if d % 2:
            assert early is late is None
        else:
            assert early == right & f.early and late == left & f.late
            assert len(early) == d + W + 5 and len(late) == d + w
    groups = None if d % 2 else [len(early), len(late)]
    return dict(f.stats(), d_w_W=[d, w, W], lengths=[len(left), len(right)],
                links=links, joint=patterns, unique_tight_sizes_early_late=groups,
                connected_after_each_vertex_deletion=True)


def group_range():
    results = []
    for k in range(20, 30):
        r = linked(2, k // 2 - 2, (k + 1) // 2 - 7)
        assert r['per_side'] == k and min(r['unique_tight_sizes_early_late']) == k // 2
        results.append({key: r[key] for key in ('per_side', 'd_w_W', 'lengths', 'links',
                                                 'joint', 'unique_tight_sizes_early_late')})
    return results


def strip_witness():
    # After the two crossings the occupied rows have staggered gaps.
    pairs = [((3, 2), (3, 1)), ((7, 2), (7, 3))]
    for y in (0, 3):
        pairs.extend(((x, y), (x, y+1)) for x in (0, 1, 2, 8, 9))
        pairs.extend(((x, y), (x+1, y)) for x in (3, 5))
        pairs.extend(((x, y+1), (x+1, y+1)) for x in (4, 6))
    return dict((u, v) if sum(u) % 2 else (v, u) for u, v in pairs)


def strips():
    points = {(x, y) for x in range(10) for y in (0, 1, 3, 4)}
    points -= {(3, 4), (7, 4)}
    points |= {(3, 2), (7, 2)}
    u, v = (3, 2), (3, 1)
    other = (7, 2), (7, 3)
    results = {}
    for moved in (False, True):
        f = grid((points - {(7, 0)}) | {(7, 4)} if moved else points, 1)
        deleted = Film(f.early - {u}, f.late - {v})
        assert min(deleted.degrees) >= 2
        assert f.hits[u, v] == len(deleted.moves)
        assert all((m | {u: v}) in f.moves for m in deleted.moves)
        if not moved:
            first = f
            upper = {p for p in f.early if p[1] < 2}
            assert len(upper) == len(set().union(*(f.adj[p] for p in upper))) == 10
            assert not f.hits[u, v] and not f.hits[(7, 2), (7, 1)]
        else:
            assert first.late == f.late
            assert first.early - f.early == {(7, 0)} and f.early - first.early == {(7, 4)}
            assert strip_witness() in f.moves
        results['after' if moved else 'before'] = dict(
            f.stats(), marked_uses=f.hits[u, v], joint=f.patterns([(u, v), other]),
            after_deletion=dict(degrees=deleted.degrees, assignments=len(deleted.moves),
                                edges=len(deleted.edges), components=components(deleted.adj)))
    return dict(marks=[(u, v), other], checked_witness=sorted(strip_witness().items()),
                **results)


def main():
    return dict(lines=line_cases(), fixed=fixed_square(), ladders=ladders(),
                perimeter=perimeter(), triple=triple(),
                three_circles=[three_circles(i) for i in (0, 2, 6)],
                linked=[linked(2, 3, 4), linked(3, 2, 3)], groups=group_range(),
                strips=strips())


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, separators=(',', ':')))

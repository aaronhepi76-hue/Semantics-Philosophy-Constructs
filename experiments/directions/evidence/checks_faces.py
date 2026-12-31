"""Examiner for signed-turn routing. Run python3 -ISB checks_faces.py."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import basis, camera, marked_counts, moves, ordered, panel, rectangles
from local import incidence
from packets import COMPULSORY, IMPOSSIBLE, VARIABLE, Routing, prepare, read


def turns(sites, links, handed=1, flipped=()):
    """Supply only relative turns. Positive means left with x east, y south."""
    exits = [[] for _ in sites]
    for i, (u, v) in enumerate(links):
        exits[u].append((2*i, v))
        exits[v].append((2*i+1, u))
    table = {}
    for i, link in enumerate(links):
        for b in (0, 1):
            u, v = link[b], link[1-b]
            x, y = sites[v]
            dx, dy = x-sites[u][0], y-sites[u][1]
            assert abs(dx)+abs(dy) == 1
            direction = -handed if sites[v] in flipped else handed
            table[2*i+b] = tuple(
                (e, direction*(dy*(sites[w][0]-x)-dx*(sites[w][1]-y)))
                for e, w in exits[v] if w != u)
    return table


def boundaries(machine):
    """Examiner only. Check disjoint simple circuits and one full turn."""
    pending = set(machine.next)
    assert {e for e, s in machine.next.values()} == pending
    sides = {}
    while pending:
        d = first = min(pending)
        vertices, total = set(), 0
        while True:
            assert machine.at[d] not in vertices
            pending.remove(d)
            vertices.add(machine.at[d])
            sides[d] = first
            d, s = machine.next[d]
            total += s
            if d == first:
                break
        assert abs(total) == 4 and len(vertices) <= 2*machine.K
    return sides


def check(sites, links, K, counts, inherited=None):
    size = len(sites)
    choices = moves(size, links)
    if not choices:
        return None
    union, common = 0, choices[0]
    for word in choices:
        union |= word
        common &= word
    if inherited is None:
        machine, log = prepare(size, links, turns(sites, links), K)
        opened = log['permitted']
        counts['permission_runs'] += 1
    else:
        opened = inherited
        machine = Routing(size, links, turns(sites, links), opened, K)
    assert opened == union
    mirror = Routing(size, links, turns(sites, links, -1), opened, K)
    assert machine.status == mirror.status
    for i, status in enumerate(machine.status):
        assert status == (COMPULSORY if common >> i & 1 else
                          VARIABLE if union >> i & 1 else IMPOSSIBLE)
    sides = boundaries(machine)
    boundaries(mirror)
    for d, (e, turn) in machine.next.items():
        assert mirror.next[e ^ 1] == (d ^ 1, turn)

    graph = incidence(size, links, opened)
    seen, queue = {0}, [0]
    while queue:
        for v, _ in graph[queue.pop()]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    counts['legal'] += 1
    counts['movements'] += len(choices)
    counts['separated_after_permissions'] += int(len(seen) < size)
    counts['branch_after_permissions'] += int(max(map(len, graph)) > 2)
    counts['different_routing_under_reflection'] += int(any(
        machine.next[d][0] != mirror.next[d][0] for d in machine.next))
    for i, j in combinations(range(len(links)), 2):
        marks = i, j
        used = marked_counts(choices, marks)
        mixed = bool(used[1])
        both_neither = bool(used[0] and used[2])
        proposed = machine.form(marks)
        reflected = mirror.form(marks)
        expected = (mixed,)*size
        assert proposed == reflected == expected, (sites, links, marks, used, proposed, reflected)
        assert read(proposed, True) == expected
        assert not any(read(proposed, False))
        counts['pairs'] += 1
        counts['mixed'] += mixed
        counts['shared_end'] += int(bool(set(links[i]) & set(links[j])))
        counts['both_and_neither'] += both_neither
        counts['both_and_neither_and_mixed'] += both_neither and mixed
        if both_neither:
            # A boundary through one mark alone is then necessary and sufficient.
            assert mixed == ({sides[2*i], sides[2*i+1]} != {sides[2*j], sides[2*j+1]})
        names = {VARIABLE: 'variable', COMPULSORY: 'compulsory', IMPOSSIBLE: 'impossible'}
        counts[' + '.join(sorted(names[machine.status[k]] for k in marks))] += 1
    return opened


def placements(sites, images):
    """Keep contact numbers to transport a single unmarked permission result.
    Translation to least point (0,0) can exchange the roles of all vertices.
    """
    pending = set(images)
    for swap, a, b in product((False, True), (-1, 1), (-1, 1)):
        ps = [(a*y, b*x) if swap else (a*x, b*y) for x, y in sites]
        x0, y0 = min(ps)
        transformed = tuple((x-x0, y-y0) for x, y in ps)
        key = tuple(sorted(transformed))
        if key in pending:
            pending.remove(key)
            yield transformed, (x0+y0) % 2
    assert not pending


def families():
    reps, reverse, every, board = (Counter() for _ in range(4))
    for points, images in basis():
        reps['shapes'] += 1
        reverse['shapes'] += 1
        every['shapes'] += len(images)
        sites, links = camera(points)
        opened = check(sites, links, 7, reps)
        swapped = tuple((v, u) for u, v in links)
        assert check(sites, swapped, 7, reverse, opened) == opened
        for transformed, flip in placements(sites, images):
            wiring = swapped if flip else links
            assert all(sum(transformed[u]) % 2 == 0 for u, v in wiring)
            assert check(transformed, wiring, 7, every, opened) == opened
    for ps in rectangles():
        board['shapes'] += 1
        n, sites, links = ordered(ps)
        if n*2 == len(sites):
            check(sites, links, 7, board)
    large = {}
    for name in ('A', 'east_A'):
        counts = Counter(shapes=1)
        sites, links, _ = panel(name)
        check(sites, links, 34, counts)
        large[name] = counts
    return dict(representatives=reps, reversed_representatives=reverse,
                all_orientations=every, subsets=board, large_unmarked_layouts=large)


def controls():
    square = set(product(range(2), repeat=2))
    path = {(x, 0) for x in range(4)}
    ladder = set(product(range(3), range(2)))
    out = {}
    for name, points, first, second in (
        ('path', path, ((0, 0), (1, 0)), ((2, 0), (1, 0))),
        ('opposite', square, ((0, 0), (1, 0)), ((1, 1), (0, 1))),
        ('adjacent', square, ((0, 0), (1, 0)), ((0, 0), (0, 1))),
        ('ladder', ladder, ((0, 0), (0, 1)), ((1, 1), (1, 0)))):
        sites, links = camera(points)
        size = len(sites)
        marks = tuple(links.index((sites.index(x), sites.index(y))) for x, y in (first, second))
        machine, log = prepare(size, links, turns(sites, links), 7)
        ways = moves(size, links)
        counts = marked_counts(ways, marks)
        latch = machine.form(marks)
        assert latch == (bool(counts[1]),)*size
        response = dict(marks=[first, second], uses=counts, ordinary=latch[0],
                        without_role=machine.form(marks, use_role=False)[0],
                        without_fixed=machine.form(marks, use_fixed=False)[0])
        if name == 'path':
            assert latch[0] and not response['without_fixed']
        if name == 'adjacent':
            assert latch[0] and not response['without_role']
        if name == 'opposite':
            flipped = ((0, 0), (1, 0))
            bad = Routing(size, links, turns(sites, links, flipped=flipped), log['permitted'], 7)
            assert not latch[0] and all(bad.form(marks))
            response.update(flipped=flipped, inconsistent=bad.form(marks)[0])
        if name == 'ladder':
            separate = [sum(bool(w >> i & 1) and not (w >> j & 1) for w in ways)
                        for i, j in (marks, marks[::-1])]
            assert separate == [1, 0] and latch[0]
            response['alone_in_mark_order'] = separate
        out[name] = response
    return out


if __name__ == '__main__':
    print(json.dumps(dict(
        scope='K=7 on small films, K=34 on both large layouts. Connected board subsets '
              'retain position. All orientations include the representatives. '
              'Each pair checks both global conventions at every site. No mismatches.',
        permission='Local singleton and integer gates once per legal representative, '
                   'board subset and large layout. Reuse the unmarked bits on relabelled '
                   'wires under isometries or time reversal. Check each support again '
                   'against direct enumeration. Omit fixed tails only.',
        controls=controls(), groups=families()), indent=2, sort_keys=True))

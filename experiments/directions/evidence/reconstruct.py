"""Replay with python3 -ISB reconstruct.py. Only the examiner uses coordinates."""
from collections import Counter
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import basis, ordered, panel, rectangles, types
from local import incidence
from rebuild import acquire, rebuild


BOUND = 80  # Strictly greater than the size of every film, including the two copies.
PROJECTIONS = {'diagonal': (1, 1), 'reflected': (1, -1),
               'reversed': (-1, -1), 'vertical': (0, 1)}


def supply(points, prior=0):
    split, sites, links = ordered(points, prior)
    roles = tuple((int(i >= split),) for i in range(len(sites)))
    return sites, roles, links


def grant(sites, links, law, tags=None):
    signs = types(sites, links, 'diagonal' if law == 'reversed' else law)
    if law == 'reversed':
        signs = tuple(-s for s in signs)
    if tags is None:
        return tuple((s,) for s in signs)
    assert len(tags) == len(links)
    return tuple(zip(signs, tags))


def receive(graph, labels, kinds, literal):
    history, tables = acquire(graph, labels, kinds, BOUND, literal=literal)
    table = tables[0]
    assert all(t == table for t in tables)
    sizes, contacts = rebuild(table)
    if literal:
        # Run the final deterministic computation at every site as well.
        for t in tables[1:]:
            assert rebuild(t) == (sizes, contacts)
    # Inspect the received records and reconstructed incidence before
    # introducing the examiner's correspondence.
    assert history[-1] == history[-2]
    ranks = history[-1]
    for u, wires in enumerate(graph):
        row = tuple(sorted((kinds[k], ranks[v]) for v, k in wires))
        assert table[ranks[u]] == (ranks[u], labels[u], row)
    assert len({(a, b) for a, b, _ in contacts}) == len(contacts)
    return history, table, sizes, contacts


def correspondence(sites, labels, links, kinds, law, result):
    history, table, sizes, contacts = result
    groups = [[] for _ in table]
    for u, i in enumerate(history[-1]):
        groups[i].append(u)
    # Check the actual populations independently of the normalisation.
    actual = tuple(map(len, groups))
    assert actual == sizes and gcd(*actual) == min(actual) == 1
    assert all(n & (n - 1) == 0 for n in actual)
    a, b = PROJECTIONS[law]
    height = [a*x+b*y for x, y in sites]
    address = [None for _ in sites]
    for i, members in enumerate(groups):
        assert len({height[u] for u in members}) == 1
        assert len({sites[u][0] for u in members}) == len(members)
        assert max(Counter(table[i][2]).values(), default=0) <= 2
        for j, u in enumerate(sorted(members, key=lambda v: sites[v][0])):
            assert labels[u] == table[i][1]
            address[u] = (i, j)
    expected = []
    for k, (u, v) in enumerate(links):
        assert labels[u][0] == 0 and labels[v][0] == 1
        assert height[v] - height[u] == kinds[k][0]
        expected.append((address[u], address[v], kinds[k]))
    assert tuple(sorted(expected)) == contacts
    return address


def check(frame, kinds, law, *, literal=False, rename=False):
    sites, labels, links = frame
    graph = incidence(len(sites), links)
    result = receive(graph, labels, kinds, literal)
    address = correspondence(sites, labels, links, kinds, law, result)
    if literal:
        assert receive(graph, labels, kinds, False) == result
    if rename:
        # Scramble time roles in the site list and shuffle wires separately.
        # Each supplied kind travels with its original contact.
        rng = Random(247 + 101*len(sites) + len(links))
        old = list(range(len(sites)))
        edges = list(range(len(links)))
        rng.shuffle(old)
        rng.shuffle(edges)
        new = {u: v for v, u in enumerate(old)}
        sites2 = tuple(sites[u] for u in old)
        labels2 = tuple(labels[u] for u in old)
        links2 = tuple((new[links[k][0]], new[links[k][1]]) for k in edges)
        kinds2 = tuple(kinds[k] for k in edges)
        copy = receive(incidence(len(sites2), links2), labels2, kinds2, literal)
        assert copy[1:] == result[1:]
        assert copy[0] == [[row[u] for u in old] for row in result[0]]
        assert correspondence(sites2, labels2, links2, kinds2, law, copy) == [
            address[u] for u in old]
    return result


def disconnected():
    # The disjoint union has no shared contact. Keep the same bound as
    # the one-square trial and perform all broadcasts on the actual wires.
    points = set(product(range(2), repeat=2))
    single = supply(points)
    sites, labels, links = single
    kinds = grant(sites, links, 'diagonal')
    history, table, sizes, contacts = check(single, kinds, 'diagonal', literal=True)
    assert all(row[2] == row[3] for row in history)
    sites2, labels2, links2 = supply(points | {(x+6, y) for x, y in points})
    kinds2 = grant(sites2, links2, 'diagonal')
    doubled = receive(incidence(len(sites2), links2), labels2, kinds2, True)
    assert doubled[1:] == (table, sizes, contacts)
    for step, row in enumerate(doubled[0]):
        for u, (x, y) in enumerate(sites2):
            assert row[u] == history[step][sites.index((x % 6, y))]
    actual = tuple(doubled[0][-1].count(i) for i in range(len(table)))
    assert actual == tuple(2*n for n in sizes) and gcd(*actual) == 2
    assert len(links2) == 2*len(contacts)
    return dict(actual_classes=actual, received_classes=sizes,
                actual_contacts=len(links2), recovered_contacts=len(contacts),
                equal_records_at_all_rounds=True,
                lost='Multiplicity of disconnected components. Each site recovers one square.')


def examples():
    square = set(product(range(2), repeat=2))
    fork = {(0, 0), (1, 0), (0, 1), (2, 0), (0, 2),
            (3, 0), (2, 1), (1, 2), (0, 3)}
    cases = {name: (supply(ps), ()) for name, ps in (
        ('singleton', {(0, 0)}), ('square', square), ('fork', fork),
        ('path', {(i, 0) for i in range(4)}), ('ladder', set(product(range(3), range(2)))),
        ('filled', set(product(range(4), repeat=2))))}
    for name in ('A', 'B', 'east_A', 'east_B'):
        sites, links, marks = panel(name)
        frame = supply(sites)
        assert frame[2] == links
        cases[name] = frame, marks
    results, worked = {}, {}
    for name, (frame, marks) in cases.items():
        sites, labels, links = frame
        tags = dict(unmarked=None)
        if marks:
            tags['marked'] = tuple(int(k in marks) for k in range(len(links)))
        runs = {}
        for law, (mode, values) in product(PROJECTIONS, tags.items()):
            kinds = grant(sites, links, law, values)
            result = check(frame, kinds, law, literal=True, rename=True)
            history, table, sizes, contacts = result
            runs[law+' '+mode] = dict(classes=len(table), sizes=Counter(sizes),
                                       rounds=len(history)-1)
            if law == 'diagonal' and name in ('square', 'fork'):
                worked[name] = dict(sites=sites, inputs=links, kinds=kinds,
                                    ranks=history, table=table, counts=sizes,
                                    recovered=contacts,
                                    examiner_order=correspondence(*frame, kinds, law, result))
        results[name] = dict(points=len(sites), contacts=len(links), marks=marks, runs=runs)
    assert sorted(worked['fork']['counts']) == [1, 2, 2, 4]
    assert sorted(worked['square']['counts']) == [1, 1, 2]
    return results, worked


def summarise(stats, key, result):
    history, _, sizes, contacts = result
    row = stats.setdefault(key, dict(inputs=0, contacts=0, repeated=0,
                                     max_rounds=0, class_sizes=Counter()))
    row['inputs'] += 1
    row['contacts'] += len(contacts)
    row['repeated'] += int(max(sizes) > 1)
    row['max_rounds'] = max(row['max_rounds'], len(history)-1)
    row['class_sizes'].update(sizes)


def survey(placements):
    stats = {}
    for ps in placements:
        for prior in (0, 1):
            frame = supply(ps, prior)
            sites, _, links = frame
            for law in PROJECTIONS:
                base = grant(sites, links, law)
                result = check(frame, base, law, rename=True)
                summarise(stats, law, result)
            # Artificial extra step kinds are fixed before renaming.
            tags = tuple(k % 3 for k in range(len(links)))
            extra = grant(sites, links, 'diagonal', tags)
            result = check(frame, extra, 'diagonal', rename=True)
            summarise(stats, 'diagonal with three extra labels', result)
    return stats


def marked(placements):
    stats = {}
    for ps in placements:
        frame = supply(ps)
        sites, _, links = frame
        signs = types(sites, links, 'diagonal')
        for marks in combinations(range(len(links)), 2):
            kinds = tuple((s, int(k in marks)) for k, s in enumerate(signs))
            result = check(frame, kinds, 'diagonal')
            summarise(stats, 'diagonal with two identical marks', result)
    return stats


def study():
    local, worked = examples()
    copies = disconnected()
    reps = list(basis(7))
    images = [im for _, variants in reps for im in variants]
    board = list(rectangles())
    assert (len(reps), len(images), len(board)) == (634, 4630, 1126)
    return dict(
        bound=BOUND,
        scope='Original contacts. No legality or balance filter on the board subsets. '
              'The minimum-degree-two family has equal parity counts through seven of each.',
        projections=PROJECTIONS,
        method='Examples use local minimum broadcasts for ranking and set union on '
               'the wires for delivery. Unchanging suffixes are skipped, including '
               'dummy sweeps. Every site rebuilds its table. Direct sorting of distinct '
               'tuples and union of rows on a connected input are cross-checked there '
               'and used for the surveys and pair census, rebuilding once per common table. '
               'Disconnected copies use only local broadcasts.',
        key='Ranks start with initial labels and end with one unchanged refinement. '
            'A table row is [rank, label, repeated [kind, neighbour rank] pairs]. '
            'Labels begin with time role (0 earlier), kinds with signed change. '
            'Recovered triples use [class, ordinal] at each end, then the kind. '
            'Examiner order maps each input site to the corresponding abstract point.',
        units='Surveys count each placement in both time assignments. Examples and '
              'surveys check a deterministic shuffle of points and wires as well. '
              'Totals exclude shuffles and repeated local calculations. Class sizes '
              'give numbers of classes of each size. Repeated counts inputs with a '
              'non-singleton class. Pair census uses even earlier, every unordered '
              'contact pair, with no shuffle and one orientation per representative.',
        examples=local, worked=worked, disconnected=copies,
        representatives=len(reps), oriented=len(images), board_subsets=len(board),
        surveys=dict(oriented=survey(images), board=survey(board)),
        pair_census=dict(representatives=marked(p for p, _ in reps), board=marked(board)))


if __name__ == '__main__':
    print(json.dumps(study(), indent=2))

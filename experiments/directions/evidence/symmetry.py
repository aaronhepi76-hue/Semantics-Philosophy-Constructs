"""Test the consequence in roles.md on the original connected films.

The earlier recovery check gave incidence and class sizes, including four
tied leaves. Ties could still hide different roles. A missing image, changed
kind or unreachable class member would defeat the proposed flip argument.
Compare fixed movements directly with unions of complete relations.

The apparatus receives time, height change and any extra kinds before
refinement. Coordinates, permutations and movement lists are examiner tests.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import basis, moves, rectangles
from lattice import orbit
from local import incidence
from reconstruct import BOUND, correspondence, grant, receive, supply


LAWS = ('diagonal', 'vertical')


def groups(keys):
    members = defaultdict(set)
    for i, key in enumerate(keys):
        members[key].add(i)
    return list(members.values())


def transitive(classes, permutations):
    for members in classes:
        for x in members:
            assert {p[x] for p in permutations} == members


def flips(frame, law, marks=(), *, literal=False):
    sites, labels, links = frame
    tags = tuple(int(k in marks) for k in range(len(links))) if marks else None
    kinds = grant(sites, links, law, tags)
    graph = incidence(len(sites), links)
    result = receive(graph, labels, kinds, literal)
    if literal:
        assert receive(graph, labels, kinds, False) == result
    address = correspondence(*frame, kinds, law, result)
    history, _, sizes, _ = result
    ranks = history[-1]
    classes = groups(ranks)
    relations = groups((ranks[u], ranks[v], kinds[k]) for k, (u, v) in enumerate(links))
    for relation in relations:
        for k in relation:
            u, v = links[k]
            i, x = address[u]
            j, y = address[v]
            a, b = sizes[i], sizes[j]
            assert len(relation) == max(a, b) <= 2 * min(a, b)
            assert x * min(a, b) // a == y * min(a, b) // b

    # The highest bits act on the shortest nonempty words. Look up the
    # images on the actual wires, independently of the rebuilt contact list.
    place = {a: u for u, a in enumerate(address)}
    wire = {e: k for k, e in enumerate(links)}
    widths = [n.bit_length() - 1 for n in sizes]
    width = max(widths)
    sites_by_mask, links_by_mask = [], []
    for mask in range(max(sizes)):
        p = tuple(place[i, x ^ (mask >> (width - widths[i]))]
                  for i, x in address)
        q = tuple(wire[p[u], p[v]] for u, v in links)
        for perm, kinds_before in ((p, labels), (q, kinds)):
            assert sorted(perm) == list(range(len(kinds_before)))
            assert all(kinds_before[k] == kinds_before[j] for k, j in enumerate(perm))
        assert all(all(row[u] == row[v] for u, v in enumerate(p)) for row in history)
        sites_by_mask.append(p)
        links_by_mask.append(q)
    transitive(classes, sites_by_mask)
    transitive(relations, links_by_mask)
    return classes, relations, sites_by_mask, links_by_mask


def movements(frame):
    sites, _, links = frame
    return {frozenset(k for k in range(len(links)) if word & (1 << k))
            for word in moves(len(sites), links)}


def fixed(choices, relations, permutations):
    stable = set(choices)
    for perm in permutations:
        for m in choices:
            image = frozenset(perm[k] for k in m)
            assert image in choices
            if image != m:
                stable.discard(m)
    assert stable == {m for m in choices
                      if all(r <= m or r.isdisjoint(m) for r in relations)}
    return stable


def examples():
    square = set(product(range(2), repeat=2))
    fork = {(0, 0), (1, 0), (0, 1), (2, 0), (0, 2),
            (3, 0), (2, 1), (1, 2), (0, 3)}
    tail = square | {(-1, 0), (-2, 0)}
    ladder = set(product(range(3), range(2))) | {(1, -1), (1, -2), (2, -2), (3, -2)}
    assert len(orbit(tail)) == len(orbit(ladder)) == 8
    records = {}
    for name, points in [('fork', fork), ('fork with site kind', fork),
                         ('square', square), ('square with mark', square),
                         ('tail', tail), ('ladder', ladder)]:
        sites, labels, links = supply(points)
        if name == 'fork with site kind':
            labels = tuple(label + (int(s == (2, 0)),) for s, label in zip(sites, labels))
        marks = (0,) if name == 'square with mark' else ()
        frame = sites, labels, links
        choices = movements(frame)
        early = sum(t[0] == 0 for t in labels)
        row = dict(earlier=early, later=len(sites)-early, sites=sites, contacts=links,
                   marked=marks, movements=sorted(map(sorted, choices)))
        for law in LAWS:
            classes, relations, pp, qq = flips(frame, law, marks, literal=True)
            stable = fixed(choices, relations, qq)
            row[law] = dict(site_classes=list(map(sorted, classes)),
                            contact_classes=list(map(sorted, relations)),
                            sites_after_nonzero_masks=pp[1:], contacts_after_nonzero_masks=qq[1:],
                            fixed=sorted(map(sorted, stable)))
            if name == 'fork' and law == 'diagonal':
                # Swap the two leaves of just one branch. The simultaneous
                # flips already reach all ties but do not exhaust the group.
                p = list(range(len(sites)))
                a, b = sites.index((0, 3)), sites.index((1, 2))
                p[a], p[b] = p[b], p[a]
                assert tuple(p) not in pp and labels[a] == labels[b]
                kinds = grant(sites, links, law)
                assert {(p[u], p[v], k) for (u, v), k in zip(links, kinds)} == {
                    (u, v, k) for (u, v), k in zip(links, kinds)}
                row[law]['extra_symmetry_outside_masks'] = p
        records[name] = row
    assert sorted(map(len, records['fork']['diagonal']['site_classes'])) == [1, 2, 2, 4]
    assert len(records['square']['movements']) == 2
    assert not records['square']['diagonal']['fixed']
    assert len(records['square with mark']['diagonal']['fixed']) == 2
    assert records['tail']['diagonal']['sites_after_nonzero_masks']
    assert records['ladder']['vertical']['sites_after_nonzero_masks']
    assert len(records['ladder']['movements']) == 3
    assert len(records['ladder']['vertical']['fixed']) == 1
    return records


def survey(placements, *, marked=False):
    totals = {law: dict(inputs=0, site_classes=Counter(), contact_classes=Counter(),
                        nonzero_masks=0, legal=0, movements=0, fixed=0,
                        zero=0, one=0, several=0) for law in LAWS}
    for ps in placements:
        for prior in ((0,) if marked else (0, 1)):
            frame = supply(ps, prior)
            choices = movements(frame) if prior == 0 else set()
            options = combinations(range(len(frame[2])), 2) if marked else [()]
            for marks in options:
                for law, row in totals.items():
                    classes, relations, pp, qq = flips(frame, law, marks)
                    row['inputs'] += 1
                    row['site_classes'].update(map(len, classes))
                    row['contact_classes'].update(map(len, relations))
                    row['nonzero_masks'] += len(pp) - 1
                    if choices:
                        n = len(fixed(choices, relations, qq))
                        row['legal'] += 1
                        row['movements'] += len(choices)
                        row['fixed'] += n
                        row[('zero', 'one', 'several')[min(n, 2)]] += 1
    return totals


def study():
    worked = examples()
    images = [im for _, variants in basis(7) for im in variants]
    board = list(rectangles())
    assert (len(images), len(board)) == (4630, 1126)
    return dict(
        bound=BOUND,
        method='Examples use local ranks and row delivery, skipping constant suffixes '
               'and checking against direct sorting and union. Surveys use the latter '
               'on connected inputs, rebuilding once. '
               'The examiner flips the same initial bits of the x-ordered indices in all '
               'classes. Every site and contact must reach its entire class, preserving '
               'labels. Permute every movement and compare fixed sets to unions of relations. '
               'A movement list can be reused across marks on the same input graph.',
        counts='Unmarked inputs use both time assignments. The marked board uses every '
               'unordered pair of identical marks with even earlier. Class histograms count '
               'classes of each size. Legal counts and movement checks use even earlier only. '
               'Zero, one and several count legal inputs by number of fixed movements.',
        oriented=survey(images), board=survey(board), marked_board=survey(board, marked=True),
        key='Examples use zero-based indices, earlier sites first. Contacts list endpoints, '
            'movements list contacts. Masks are in increasing order. A site kind singles '
            'out (2,0) in one fork. The tail and '
            'ladder each have eight distinct grid images up to translation. A nonidentity '
            'flip there cannot be a symmetry of the drawing.',
        examples=worked)


def render(value, indent=''):
    """Keep short lists of permutations and classes together."""
    if not isinstance(value, dict) or isinstance(value, Counter):
        return json.dumps(value)
    rows = [indent + '  ' + json.dumps(key) + ': ' + render(item, indent + '  ')
            for key, item in value.items()]
    return '{\n' + ',\n'.join(rows) + '\n' + indent + '}'


if __name__ == '__main__':
    print(render(study()))

"""Replay with python3 -ISB action.py. Geometry and movement lists stay here.

The earlier replay recovered incidence. Can counted reports also set exactly
one movement on a later common pulse? Supply the roles, kinds, common bound,
search order and final operation on each contact, leaving the pairing to be
formed before the pulse. Check every bit against whole relations in complete
movements. A missing or extra pairing, order-dependent feasibility or a high
wire in silence would conflict. On the marked path try a broadcast alone.
On the square with arms try equal sizes without testing the two counts.
These controls and their predicted differences are in contact-output.md.
"""
from collections import Counter, namedtuple
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from act import announce, broadcast, eligible, gate, pairings
from boards import basis, camera, moves, ordered, rectangles, types
from local import incidence
from rebuild import acquire


BOUND = 16
Result = namedtuple('Result', 'invariant readings ranks messages shortcut')


def word(bits):
    return sum(value << k for k, value in enumerate(bits))


def read(links, kinds, messages):
    return tuple(word(gate(messages[u], messages[v], kind, pulse)
                      for (u, v), kind in zip(links, kinds))
                 for pulse in (0, 1))


def deliver(size, links, kinds, literal):
    labels = [(int(u >= size//2),) for u in range(size)]
    graph = incidence(size, links)
    history, tables = acquire(graph, labels, kinds, BOUND, literal=literal)
    ranks = history[-1]
    # Each point chooses before either value of the new signal is available.
    messages = [announce(i, table) for i, table in zip(ranks, tables)]
    readings = read(links, kinds, messages)
    assert all(t == tables[0] for t in tables)
    assert all(m[1] == messages[0][1] for m in messages)
    if literal:
        assert acquire(graph, labels, kinds, BOUND, literal=False) == (history, tables)
    return ranks, tables[0], messages, readings


def by_counts(table, blocks):
    """Expand every class pairing into actual wires for the comparison."""
    return [sum(blocks[t] for t in pairing) for pairing in pairings(table)]


def by_size(sizes, blocks):
    """Examiner's rival. Keep every equally populated pair whatever its degrees."""
    same = [t for t in blocks if sizes[t[0]] == sizes[t[2]]]
    choices = moves(len(sizes), [(i, j) for i, _, j in same])
    return [sum(blocks[t] for k, t in enumerate(same) if w >> k & 1)
            for w in choices]


def fixed(sites, links, kinds, ranks, choices, arms):
    """Check movement words under actual contact permutations independently."""
    groups = [[] for _ in set(ranks)]
    for u, i in enumerate(ranks):
        groups[i].append(u)
    if arms:
        # Exchange the later square corners alone.
        p = list(range(len(sites)))
        a, b = sites.index((1, 0)), sites.index((0, 1))
        p[a], p[b] = b, a
        permutations = [p]
    else:
        width = max(map(len, groups))
        # The examiner uses x only here. Flip the same initial bits in all classes.
        permutations = []
        for flip in range(1, width):
            p = list(range(len(sites)))
            for group in groups:
                ordered = sorted(group, key=lambda u: sites[u][0])
                mask = flip // (width // len(group))
                for j, u in enumerate(ordered):
                    p[u] = ordered[j ^ mask]
            permutations.append(p)
    unchanged = set(choices)
    for p in permutations:
        assert sorted(p) == list(range(len(sites)))
        assert [ranks[v] for v in p] == ranks
        images = [links.index((p[u], p[v])) for u, v in links]
        assert tuple(kinds[k] for k in images) == kinds
        moved = {w: sum(1 << j for k, j in enumerate(images) if w >> k & 1)
                 for w in choices}
        assert set(moved.values()) == set(choices)
        unchanged -= {w for w in choices if moved[w] != w}
    return unchanged


def check(sites, links, kinds, choices, arms, literal):
    ranks, table, messages, readings = deliver(len(sites), links, kinds, literal)
    sizes = Counter(ranks)
    blocks = {}
    for k, (u, v) in enumerate(links):
        triple = (ranks[u], kinds[k], ranks[v])
        blocks[triple] = blocks.get(triple, 0) | (1 << k)
    for u, i in enumerate(ranks):
        row = [(kinds[k], ranks[b if a == u else a])
               for k, (a, b) in enumerate(links) if u in (a, b)]
        assert table[i] == (i, (int(u >= len(sites)//2),), tuple(sorted(row)))
    assert set(eligible(table)) == {t for t, mask in blocks.items()
                                    if sizes[t[0]] == sizes[t[2]] == mask.bit_count()}
    # Start with individual movements, retaining exactly the unsplit blocks.
    invariant = {w for w in choices if all(w & mask in (0, mask)
                                          for mask in blocks.values())}
    assert invariant == fixed(sites, links, kinds, ranks, choices, arms)
    expanded = by_counts(table, blocks)
    assert sorted(expanded) == sorted(invariant)
    assert readings == (0, expanded[0] if expanded else 0)
    assert (messages[0][1] is not None) == bool(expanded)
    shortcut = by_size(sizes, blocks)
    if arms:
        assert list(sizes.values()) == [2]*4
        assert len(shortcut) == 1 and not invariant and shortcut[0] not in choices
    else:
        assert sorted(shortcut) == sorted(invariant)
        assert set(eligible(table)) == {t for t in blocks if sizes[t[0]] == sizes[t[2]]}
    return Result(sorted(invariant), readings, ranks, messages, shortcut)


def invert(kind):
    return tuple(-x for x in kind)


def transplant(normal, reverse):
    """Examiner changes only the choice, translating back to the original names."""
    original = dict(zip(reverse.ranks, normal.ranks))
    other = reverse.messages[0][1]
    choice = tuple(sorted((original[i], invert(kind), original[j]) for i, kind, j in other))
    assert choice != normal.messages[0][1]
    return [(rank, choice) for rank, _ in normal.messages]


def trial(sites, links, choices, law, marks=(), literal=False):
    signs = types(sites, links, law)
    kinds = tuple((s, int(k in marks)) if marks else (s,) for k, s in enumerate(signs))
    normal, reverse = [check(sites, links, alphabet, choices, law == 'plain', literal)
                       for alphabet in (kinds, tuple(map(invert, kinds)))]
    assert normal.invariant == reverse.invariant
    assert sorted(normal.shortcut) == sorted(reverse.shortcut)
    correspond = set(zip(normal.ranks, reverse.ranks))
    assert len(correspond) == len(set(normal.ranks)) == len(set(reverse.ranks))
    if not literal:
        return len(normal.invariant), normal.readings != reverse.readings

    def screen(w):
        return ''.join(str(w >> k & 1) for k in range(len(links)))

    out = dict(law=law, sites=sites, links=links, signs=signs, marks=marks,
               classes=normal.ranks, classes_reversed=reverse.ranks,
               movements=list(map(screen, choices)),
               invariant=list(map(screen, normal.invariant)),
               pulse_0_1=list(map(screen, normal.readings)),
               reversed_0_1=list(map(screen, reverse.readings)))
    if law == 'plain':
        out['size_only'] = list(map(screen, normal.shortcut))
    if normal.readings != reverse.readings:
        changed = read(links, kinds, transplant(normal, reverse))
        assert changed == reverse.readings
        out['substituted_0_1'] = list(map(screen, changed))
    if len(links) == 3:
        # The path. Connect each earlier output directly to every outgoing wire.
        reports = normal.messages
        direct = [word(broadcast(reports[u], pulse) for u, _ in links) for pulse in (0, 1)]
        possible = [word(bits[u] for u, _ in links) for bits in product((0, 1), repeat=2)]
        assert direct == [0, 7] and choices == [5] and 5 not in possible
        out.update(bypass_0_1=list(map(screen, direct)),
                   every_broadcast=list(map(screen, possible)))
    if 'substituted_0_1' in out or 'bypass_0_1' in out:
        again = read(links, kinds, normal.messages)
        assert again == normal.readings
        out['restored_0_1'] = list(map(screen, again))
    return out


def examples():
    square = set(product(range(2), repeat=2))
    arms = square | {(-2, 0), (-1, 0), (2, 1), (3, 1)}
    path = [(1, 0), (0, 0), (0, 1), (0, 2)]
    frames = {}
    cases = [
        ('path', path, 'diagonal', [((0, 0), (1, 0)), ((0, 0), (0, 1))]),
        ('arms', arms, 'plain', [((-2, 0), (-1, 0)), ((3, 1), (2, 1))]),
        ('square', square, 'diagonal', []),
        ('marked_square', square, 'diagonal', [((0, 0), (1, 0))]),
        ('short_ladder', set(product(range(3), range(2))), 'vertical', []),
        ('turned_ladder', set(product(range(2), range(3))), 'vertical', []),
        ('long_ladder', set(product(range(5), range(2))), 'vertical', []),
    ]
    for name, points, law, tags in cases:
        sites, links = camera(points)
        if name == 'path':
            # Read wires in path order for the intervention.
            links = (links[1], links[0], links[2])
        marks = [links.index((sites.index(u), sites.index(v))) for u, v in tags]
        choices = moves(len(sites), links)
        frames[name] = trial(sites, links, choices, law, marks, literal=True)
    assert frames['path']['marks'] == [0, 1] and frames['path']['signs'] == (1, 1, -1)
    assert frames['path']['pulse_0_1'] == ['000', '101']
    assert frames['arms']['size_only'] == ['10111101']
    assert frames['square']['movements'] == frames['marked_square']['movements']
    assert [len(case['invariant']) for case in frames.values()] == [1, 0, 0, 2, 1, 3, 2]
    turned = frames['turned_ladder']
    assert turned['pulse_0_1'] != turned['reversed_0_1']
    return frames


def survey(placements):
    counts = {law: dict(films=0, zero=0, one=0, several=0, invariant=0,
                        movements=0, changed_choice=0) for law in ('diagonal', 'vertical')}
    for points in placements:
        split, sites, links = ordered(points)
        if 2*split != len(sites):
            continue
        choices = moves(len(sites), links)
        if not choices:
            continue
        for law, row in counts.items():
            n, changed = trial(sites, links, choices, law)
            row['films'] += 1
            row[('zero', 'one', 'several')[min(n, 2)]] += 1
            row['invariant'] += n
            row['movements'] += len(choices)
            row['changed_choice'] += changed
    return counts


def study():
    cases = examples()
    images = [im for _, variants in basis(7) for im in variants]
    board = list(rectangles())
    assert (len(images), len(board)) == (4630, 1126)
    return dict(
        bound=BOUND,
        scope='Even earlier. Unmarked legal films in each survey, counted separately. '
              'Oriented placements through seven per time have minimum degree two. '
              'Board subsets retain position on the four by three board.',
        method='Literal counted broadcasts on examples, direct ranking and union for '
               'the surveys. Every site selects from its table before the pulse. '
               'Compare complete movements fixed by the simultaneous flips with '
               'unions of relations and with all class pairings. For plain arms '
               'exchange only the two later square corners and test the size shortcut.',
        key='Indices start at zero. Earlier sites first. Screens read left to right '
            'in link order. Pulse 0 and 1 use the same prepared reports. '
            'Reverse the lexicographic order of supplied contact kinds, retaining '
            'the time order. Substitution puts the reversed choice into the original '
            'reports using their class and kind names. Changed choice counts films '
            'with different outputs. '
            'Zero, one and several count films by number of invariant movements.',
        examples=cases, oriented=survey(images), board=survey(board))


if __name__ == '__main__':
    print(json.dumps(study(), indent=2))

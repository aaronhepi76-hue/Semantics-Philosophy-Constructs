"""All fixed partitions. Contact numbers are just wiring."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import moves
from views import units, verify, grants

VECTORS = {'N': (0, -1), 'E': (1, 0), 'S': (0, 1), 'W': (-1, 0)}
Compass = {value: key for key, value in VECTORS.items()}
Axis = {name: 1 if dx else 2 for name, (dx, dy) in VECTORS.items()}
WIRES = ((0, 2), (1, 2), (1, 3))


def classes(rest, used=()):
    if not rest:
        yield used
        return
    x, rest = rest[0], rest[1:]
    yield from classes(rest, used+(x,))
    for j, group in enumerate(used):
        yield from classes(rest, used[:j]+(group+x,)+used[j+1:])


def path(h, f, labels):
    dx, dy = VECTORS[h]
    x, y = VECTORS[f]
    sites = ((0, 0), (2*dx, 2*dy), (dx, dy), (2*dx+x, 2*dy+y))
    induced = tuple((u, v) for u in range(2) for v in (2, 3)
                    if sum(abs(q-r) for q, r in zip(sites[u], sites[v])) == 1)
    assert len(set(sites)) == 4 and induced == WIRES
    headings = [Compass[z] for z in units(sites, WIRES)]
    assert (headings[0], headings[2]) == (h, f)
    assert moves(4, WIRES) == [5]
    return dict(positions=sites, headings=''.join(headings),
                received=[labels[j] for j in headings], whole=h == f,
                required_middle=h != f)


def all_paths():
    result = {}
    for blocks in classes('NESW'):
        name = '|'.join(blocks)
        labels = {h: i for i, block in enumerate(blocks) for h in block}
        separating = [(a, b) for a in VECTORS for b in VECTORS
                      if labels[a] == labels[b] and Axis[a] != Axis[b]]
        if separating:
            a, b = separating[0]
            runs = [path(a, last, labels) for last in (a, b)]
            assert runs[0]['received'] == runs[1]['received']
            assert runs[0]['whole'] != runs[1]['whole']
            result[name] = dict(counterexample=runs)
        else:
            table = [Axis[block[0]] for block in blocks]
            assert all(table[labels[h]] == Axis[h] for h in VECTORS)
            cases = 0
            for h, (dx, dy) in VECTORS.items():
                for f, (x, y) in VECTORS.items():
                    if (x, y) == (-dx, -dy):
                        continue
                    test = path(h, f, labels)
                    given = dict(axes=tuple(table[s] for s in test['received']))
                    assert given == grants(test['positions'], WIRES)[0]
                    actual = verify(test['positions'], WIRES, 2, [5], given)
                    assert actual['whole'] == (h == f,)*4
                    assert sum(actual['required']) == int(h != f)
                    cases += 1
            result[name] = dict(axis_codes=table, full_path_runs=cases)
    assert sum('axis_codes' in row for row in result.values()) == 4
    assert len(result) == 15
    return dict(key='Names in NESW order. Blocks receive successive codes from zero. '
                   'Axis 1 is horizontal, 2 vertical. Each negative pair has contact '
                   'indices 0-2,1-2,1-3, with early sites first. Only the two outside '
                   'steps can occur. The same supplied labels admit opposite answers.',
                cases=result)


if __name__ == '__main__':
    print(json.dumps(all_paths(), indent=2))

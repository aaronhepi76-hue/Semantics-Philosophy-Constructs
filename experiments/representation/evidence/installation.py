"""A downstream use with independent contacts during preparation."""
from collections import Counter
from itertools import combinations, product

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import emit
from images import nine, present

a, b = (1, 0), (0, 1)
X = (a, b, a)
Y = (a, a, b)
SWAP = (b, a, a)
V = ((0, 1), (0, 0), (1, 1))
PICTURES = ('45', '46') * 3


def run(pictures=PICTURES):
    fields = {'A': nine(), 'B': nine('13'), 'A_prime': nine(swap='89')}
    paths = {}
    for name in fields:
        path = []
        for pic in pictures:
            _, fields[name] = present(fields[name], pic, True)
            path.append(fields[name].pulses)
        paths[name] = tuple(path)
    return fields, paths


def flat(blocks):
    return sum(blocks, ())


def relay(path, reference, volts, override=None, only_first=False):
    # Winding values and the sticky trip are evaluated separately.
    trip = False
    log = []
    for i, (port, other) in enumerate(zip(path, flat(reference), strict=True)):
        v = volts[i // 2]
        actual = v[port] if override is None or i not in override else override[i]
        wanted = v[other]
        if not only_first or not i % 2:
            trip |= actual != wanted
        log.append((actual, wanted, int(trip)))
    return log


def connected(paths, ref, volts=V, include_prime=False, bypass=False,
              only_first=False, override=None):
    names = []
    for name, path in paths.items():
        if name == 'A_prime' and not include_prime:
            continue
        patch = (override or {}).get(name)
        log = relay(path, ref, volts, patch, only_first)
        if bypass or not log[-1][-1]:
            names.append(name)
    return names


def pair_tables(paths, x, y):
    columns = [PICTURES, paths['A'], paths['B'], flat(x), flat(y), tuple(v for v in V for _ in range(2))]
    return [Counter(zip(i, j, strict=True)) for i, j in combinations(columns, 2)]


def sweep(paths):
    schedules = list(product((a, b), repeat=3))
    volts = list(product(product((0, 1), repeat=2), repeat=3))
    hist = Counter()
    for v in volts:
        for x, y in product(schedules, repeat=2):
            results = []
            for ref in (x, y):
                lived = connected(paths, ref, v)
                expected = [name for name, word in (('A', a), ('B', b))
                            if all(v[j][0] == v[j][1] or block == word
                                   for j, block in enumerate(ref))]
                assert lived == expected == connected(paths, ref, v, only_first=True)
                assert ('A_prime' in connected(paths, ref, v, include_prime=True)) == ('A' in lived)
                results.append(''.join(lived) or 'none')
            hist[tuple(results)] += 1
    assert sum(hist.values()) == 4096 and len(hist) == 10
    return {x + '/' + y: v for (x, y), v in sorted(hist.items())}


def main():
    fields, paths = run()
    assert paths['A'] == paths['A_prime'] == a*3 and paths['B'] == b*3
    assert fields['A'] != fields['A_prime']
    pairs = pair_tables(paths, X, Y)
    schedules, survivors = {}, {}
    for label, x, y, expected in [('base', X, Y, ('A', 'A')), ('X_swap', SWAP, Y, ('B', 'A')),
                                  ('Y_swap', X, SWAP, ('A', 'B')), ('restored', X, Y, ('A', 'A'))]:
        assert pairs == pair_tables(paths, x, y)
        kept = [connected(paths, mount) for mount in (x, y)]
        assert kept == [[name] for name in expected]
        survivors[label] = kept
        schedules[label] = {kind: {name: relay(paths[name], mount, V) for name in ('A', 'B')}
                            for kind, mount in [('X', x), ('Y', y)]}
    assert connected(paths, X, bypass=True) == ['A', 'B']
    assert connected(paths, X, override={'A': {1: 1}}) == []
    assert connected(paths, X, override={'A': {1: 0}}) == ['A']
    assert connected(paths, X, include_prime=True) == ['A', 'A_prime']
    modified = ((1, 1), *X[1:])
    assert connected(paths, modified) == []
    assert connected(paths, modified, only_first=True) == ['A']
    assert relay(paths['A'], modified, V)[1] == (0, 1, 1)
    assert paths['A'][2] != flat(X)[2] and relay(paths['A'], X, V)[2] == (0, 0, 0)

    # Fresh use from the actual surviving fields, with both references absent.
    fresh = {}
    for pic in ('78', '79', '45'):
        fresh[pic] = {}
        for name, state in fields.items():
            _, final = present(state, pic, True)
            port = final.pulses
            readings = {f'{lo}{hi}': (lo, hi)[port] for lo, hi in product((0, 1), repeat=2)}
            fresh[pic][name] = {'address': port, 'samples': readings}
    installed = [fresh['78'][name]['samples']['01'] for name in ('A', 'B', 'A')]
    assert installed == [1, 0, 1]
    assert fresh['78']['A_prime'] == fresh['79']['A'] != fresh['78']['A']
    _, alt = run(('78', *PICTURES[1:]))
    assert connected(alt, X, include_prime=True) == ['A']
    return {'settings': {'X': X, 'Y': Y, 'swap': SWAP, 'volts': V},
            'addresses': paths, 'survivors_X_Y': survivors, 'all_15_pair_tables_preserved': True,
            'actual_reference_trip': schedules, 'grid_X_Y': sweep(paths), 'fresh_use': fresh,
            'sample_on_78_A_B_A_at_01': installed,
            'trip_only_on_second_in_A': relay(paths['A'], modified, V),
            'new_reference_full_vs_first_only': [connected(paths, modified),
                                                connected(paths, modified, only_first=True)],
            'three_candidates_before_after_78': [connected(p, X, include_prime=True)
                                                 for p in (paths, alt)]}


if __name__ == '__main__':
    emit(main())

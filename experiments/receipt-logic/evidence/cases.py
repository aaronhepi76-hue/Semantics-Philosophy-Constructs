"""Enumerate outside histories only. This file contains no learner."""
from itertools import product
from collections import defaultdict
import json

BITS = (0, 1)
PAIRS = tuple(product(BITS, repeat=2))
SEEN = ((1, 0), (0, 0), (0, 1))


def show(pair):
    return ''.join(map(str, pair))


def flash(lamps, opening):
    return tuple(int(i == opening and bit) for i, bit in enumerate(lamps))


def connection(when, left):
    return 'left' if when == left else 'right'


def histories():
    # 0 and 1 stand for the first and second time respectively.
    # Left reports open in every encounter. Its assigned time is the opening.
    for wiring in product(BITS, repeat=3):
        if sum(a != b for a, b in zip(wiring, wiring[1:])) > 1:
            continue
        for lights in product(PAIRS, repeat=3):
            if tuple(flash(pair, w) for pair, w in zip(lights, wiring)) == SEEN:
                for sent in BITS:
                    yield wiring, lights, sent


def main():
    groups = defaultdict(lambda: defaultdict(set))
    rows = []
    for route, lamps, sent in histories():
        when = ('first', 'second')[sent]
        path = connection(sent, route[1])
        middle = ('first', 'second')[route[1]]
        answer = (middle, show(lamps[1]))
        rows.append(dict(left_times=[i + 1 for i in route], lamps=list(map(show, lamps)),
                         marker=[when, path]))
        observations = {
            'ordinary': 'no marker', 'time_only': when, 'connection_only': path,
            'linked': when + ' ' + path,
            'later_test': 'left reports ' + ('first', 'second')[route[-1]]
        }
        for name, key in observations.items():
            groups[name][key].add(answer)
        # The other marker may have been sent at either instant independently.
        for other in BITS:
            key = when + ' ' + connection(other, route[1])
            groups['unrelated'][key].add(answer)
    assert len(rows) == 32
    assert {tuple(r['left_times']) for r in rows} == {(1, 1, 2), (1, 2, 2)}
    expected = {('first', '00'), ('first', '01'), ('second', '00'), ('second', '10')}
    for name in ('ordinary', 'time_only', 'connection_only', 'later_test', 'unrelated'):
        assert groups[name] and all(a == expected for a in groups[name].values())
    assert set(groups['linked']) == {'first left', 'first right', 'second left', 'second right'}
    for key, answers in groups['linked'].items():
        left_first = key in ('first left', 'second right')
        assert answers == ({('first', '00'), ('first', '01')} if left_first else
                           {('second', '00'), ('second', '10')})
    census = {k: {s: sorted(a) for s, a in v.items()} for k, v in groups.items()}
    print(json.dumps(dict(possible_middle=census, histories=rows), indent=2, sort_keys=True))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Leave Python assertions enabled.')
    main()

"""Keep one outer return silent throughout a longer series of rounds."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from groups import Groups
from physical import Board, colours, receives
from pictures import Film
from arms import points, P, Q, RIGHT, MARK


def trial(prior):
    extra = prior['extra']
    s = extra//2
    first = points(extra, True)
    second = points(extra, False)
    end = 5+2*s
    b = Board(first | second, rounds=end, parity=1, dense=False)
    lines = []
    for e_right, image in [(True, first), (False, second)]:
        early = set(b.E) & image
        f = Film(early, b.L)
        permitted = {e for e, count in f.hits.items() if count}
        for kind, cut in [('right', {(5+extra, -2)}),
                          ('left', {(-7-extra, -2)}),
                          ('right and centre', {(5+extra, -2), (-1, 2)})]:
            r = Groups(b).form({P}, early - {P}, b.L,
                               cut=lambda turn: turn[4] in cut)
            r.read(watch=('D', MARK, 'r'))
            assert r.shared == 0
            reached = set(b.edges) - r.blocks(end)
            assert permitted <= reached and r.delivery == colours(reached, {P})
            assert r.answer == receives(r.delivery)
            additions = [sorted(r.blocks(t) - r.blocks(t-1)) for t in range(1, end+1)]
            assert all(r.blocks(t-1) <= r.blocks(t) for t in range(1, end+1))
            position = {step: i for i, row in enumerate(additions, 1) for step in row}
            last = max(position.values())
            if e_right:
                original = 'right' if 'right' in kind else 'left'
                old = next(x for x in prior['cases'] if x['suppress'] == original)
                assert json.loads(json.dumps(additions[:prior['rounds']])) == old['new_blocks']
                assert last == end and reached == permitted
                assert position[MARK] == (2+s if kind == 'left' else 3+s)
                assert position[P, (0, 2)] == (2+s if kind == 'left' else 4+s)
                assert ('Y', RIGHT, 'r') in r.answer and ('Y', Q, 'r') not in r.answer
            else:
                assert MARK not in position and (P, (0, 2)) not in position
                link = (P, RIGHT) if 'right' in kind else ((-2, 1), Q)
                if kind == 'right and centre':
                    assert last == 2+s and link not in position and reached > permitted
                    assert ('Y', RIGHT, 'r') in r.answer
                    assert set(f.hits) - reached == set(position)
                    assert len(reached - permitted) == 2+s
                else:
                    assert last == end-1 and reached == permitted and position[link] == 3+s
                    assert ('Y', RIGHT, 'r') not in r.answer
                    # Check that the first signal around the central square
                    # actually contributes to the block at the surviving end.
                    step = position[link]
                    arrivals = [x for x in b.arrivals['B', step, link] if x in r.ever]
                    assert len(arrivals) == 2
                    assert all(x[2] == (P if kind == 'right' else Q) for x in arrivals)
                    assert not any(x in r.ever for x in b.terms['B', step, link])
            lines.append({'right': 'E' if e_right else 'FG', 'quiet': kind,
                          'last_new_block': last, 'rounds': end, 'sites': b.n,
                          'final_red': sorted(t[1] for t in r.answer if t[2] == 'r'),
                          'when_P_Q': position.get(MARK),
                          'when_P_to_0_2': position.get((P, (0, 2))),
                          'when_P_to_1_1': position.get((P, RIGHT)),
                          'extra': sorted(reached - permitted),
                          'checks': r.checked})
    return {'extra': extra, 'cases': lines}


if __name__ == '__main__':
    data = json.loads((HERE / 'arms.json').read_text())
    print(json.dumps([trial(item) for item in data], indent=2, sort_keys=True))

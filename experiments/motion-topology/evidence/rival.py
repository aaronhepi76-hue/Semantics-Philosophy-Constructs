"""An extra input can reproduce two trials and disagree on a third."""
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from origins import Board, B, D, Y, apply, P, Q, SQUARES
from pictures import Film
from physical import colours

ALT = {(-2, 2), (-2, 1), (-1, 1), (0, 1), P, Q, (2, 0), (2, -1)}


def alternatives():
    b = Board(SQUARES | ALT)
    a, = [q for q in b.arrivals[B]
          if q[2] == P and q[3] == (P, (-1, 0)) and q[4] == (0, 1)]
    w = ('Q', 1, (-2, 2), ((-2, 2), (-2, 1)), a[4], a[5])
    versions = {'a': a, 'w': w, 'tip': ('B', 0, ((-2, 2), (-2, 1))),
                'middle': ('B', 0, ((-1, 1), (-2, 1))),
                'left': ('B', 0, (P, (-1, 0)))}
    remove = [(q, B, -1) for q in b.arrivals[B]]
    rows = []
    for label, image in [('squares', SQUARES), ('chain', ALT), ('only_P_Q', {P, Q})]:
        runs = {}
        for key, contact in versions.items():
            r, previous = apply(b, image, changes=remove+[(contact, B, 1)])
            runs[key] = r
        for tag, rival in [('a', 'tip'), ('a', 'middle'), ('w', 'left')]:
            r, t = runs[tag], runs[rival]
            assert r.history[:40] == t.history[:40] and len(previous) == 40
            same = r.state == t.state and r.history == t.history
            if label == 'only_P_Q':
                assert not same and Y in r.answer and Y not in t.answer
            else:
                assert same
        x, y = runs['a'], runs['w']
        assert x.history[:40] == y.history[:40] == previous
        if image != {P, Q}:
            assert x.history[40] ^ y.history[40] == {b.index[B]}
        else:
            assert x.history == y.history
        rows.append({'film': label, 'group_at_40': len(previous[-1]),
                     'selection_and_substitute_identical': label != 'only_P_Q',
                     'red_at_Q': {k: Y in r.answer for k, r in runs.items()}})
    return rows


def chain():
    here = Film({p for p in ALT if not sum(p) % 2}, {p for p in ALT if sum(p) % 2})
    needed = colours({e for e, count in here.hits.items() if count}, {P})
    assert len(here.moves) == 1 and D in needed
    result = []
    for n in (1, 2):
        b = Board(SQUARES | ALT, rounds=n)
        r, _ = apply(b, ALT)
        extra = r.delivery - needed
        assert needed <= r.delivery and extra == ({('D', (P, (0, 1)), 'r')} if n == 1 else set())
        result.append({'rounds': n, 'sites': b.n, 'extra': sorted(extra)})
    return result


def count():
    edges = [(p, q) for p in sorted(SQUARES) for q in sorted(SQUARES)
             if sum(abs(i-j) for i, j in zip(p, q)) == 1]
    assert len(edges) == 18
    result = {}
    for allow in (True, False):
        movies, readings = 0, set()
        for k in range(9):
            for steps in combinations(edges, k):
                early, late = frozenset(p for p, q in steps), frozenset(q for p, q in steps)
                if len(early) != k or len(late) != k:
                    continue
                if not allow and any((q, p) in steps for p, q in steps):
                    continue
                movies += 1
                readings.add((early, late))
        result['allowed' if allow else 'forbidden'] = {
            'movements': movies, 'occupied_pairs': len(readings),
            'colourings': sum(2**len(early) for early, _ in readings)}
    assert result['allowed']['colourings'] == 47961
    return result


if __name__ == '__main__':
    print(json.dumps({'other_contacts': alternatives(), 'chain': chain(),
                      'swaps': count()}, indent=2, sort_keys=True))

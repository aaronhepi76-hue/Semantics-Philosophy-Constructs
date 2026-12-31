"""Distinguish adding an input from exchanging which of two relays can contribute."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from groups import Record
from physical import Board, P, Q, CENTRE, SQUARES, receives, colours
from pictures import Film

B = 'B', 1, CENTRE
D = 'D', CENTRE, 'r'
Y = 'Y', Q, 'r'


def apply(b, image, cut=lambda q: False, changes=()):
    e = set(b.E) & image
    l = set(b.L) & image
    r = Record(b).form({P}, e-{P}, l, cut=cut, divert=changes)
    prefix = list(r.history[:-1])  # through the read, just before the new block
    r.read(watch=D)
    return r, prefix


def extra_input():
    rect = {(x, y) for x in (0, 1) for y in (-1, 0, 1)}
    b = Board(rect)
    usual, _ = apply(b, rect)
    far, = [q for q in usual.arrived if q[2] == P and q[4] == (1, 1)]
    start, = [q for q in usual.arrived if q[2:4] == far[2:4] and q[4] == (0, 1)]
    missing = next(q for q in b.arrivals[B] if q not in usual.ever)
    rows = [apply(b, rect, changes=[(q, B, 1)])[0]
            for q in (far, start, ('bias',), missing)]
    assert all(Y not in r.answer and r.state == rows[0].state for r in rows[:3])
    assert Y in usual.answer and rows[-1].state == usual.state
    return {'sites': b.n, 'three_added_sources_identical': True,
            'inactive_matches_unaltered': True, 'red_ordinary': True,
            'red_with_either_relay_or_bias_added': False}


def exchange(extended):
    other = (-2, 2) if extended else (-1, 1)
    branch = (-2, 1) if extended else (0, 1)
    alternate = ({other, branch, (-1, 1), (0, 1), P, Q, (2, 0), (2, -1)}
                 if extended else {P, Q, (-1, 1), (0, 1)})
    b = Board(SQUARES | alternate)
    a, = [q for q in b.arrivals[B]
          if q[2] == P and q[3] == (P, (-1, 0)) and q[4] == (0, 1)]
    w = ('Q', 1, other, (other, branch), a[4], a[5])
    assert w in b.index and w not in b.arrivals[B]
    swap = [(a, B, -1), (w, B, 1)]
    quiet = [(q, B, -1) for q in b.arrivals[B] if q != a]
    out = []
    for full, image in [(True, SQUARES), (False, alternate)]:
        f = Film(set(b.E) & image, set(b.L) & image)
        assert len(f.moves) == (4 if full else 1)
        assert f.hits[CENTRE] == (0 if full else 1)
        if extended and not full:
            assert sorted(map(len, f.adj.values())) == [1, 1] + [2]*6

        def interrupt(q):
            return not extended and full and (q == w or (q in b.arrivals[B] and q != a))

        fixed = quiet if extended else []
        ordinary, _ = apply(b, image)
        unchanged, pre = apply(b, image, interrupt, fixed)
        swapped, check = apply(b, image, interrupt, fixed + swap)
        assert pre == check
        assert unchanged.arrived == swapped.arrived
        assert unchanged.arrived.get(a) == (3 if full else None)
        assert unchanged.arrived.get(w) == (None if full else (3 if extended else 1))
        assert (b.index[a] in pre[-1]) == full
        assert (b.index[w] in pre[-1]) != full
        assert (CENTRE in unchanged.blocks(1)) == full == (CENTRE not in swapped.blocks(1))
        assert (Y in unchanged.answer) == (not full) == (Y not in swapped.answer)
        assert unchanged.answer == ordinary.answer
        assert unchanged.answer ^ swapped.answer == {Y}
        assert unchanged.delivery ^ swapped.delivery == {D}
        assert unchanged.answer == receives(colours(set(f.hits) - unchanged.blocks(1), {P}))
        all_others, _ = apply(b, image, changes=swap)
        assert (Y in all_others.answer) is False
        out.append({'earlier': sorted(f.early), 'later': sorted(f.late),
                    'movies': len(f.moves), 'sites': b.n,
                    'matched_visits_before_block': len(pre),
                    'arrival_operations': [unchanged.arrived.get(a), unchanged.arrived.get(w)],
                    'red_at_Q_ordinary': Y in ordinary.answer,
                    'red_at_Q_select_a': Y in unchanged.answer,
                    'red_at_Q_select_w': Y in swapped.answer,
                    'red_at_Q_swap_unrelated_returns_intact': Y in all_others.answer,
                    'blue_at_Q_retained': ('Y', Q, 'b') in swapped.answer})
    return out


if __name__ == '__main__':
    print(json.dumps({'add': extra_input(), 'different_lengths': exchange(False),
                      'equal_lengths': exchange(True)}, indent=2, sort_keys=True))

"""Compare endings on the same potential geometry and late picture."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from groups import Groups
from physical import Board, colours, receives
from pictures import Film

P, Q = (0, 1), (-1, 1)
MARK = P, Q
RIGHT = (1, 1)


def points(extra, e_right):
    # Construct the pictures by rows independently of the movement enumeration.
    lit = {(-1, 1), (0, 1), (-1, 2), (0, 2)}
    lit.update((x, 1) for x in range(-3-extra, 2+extra))
    for right in (False, True):
        arm = {(0, -1), (3, -1), (3, 0), (0, 0), (2, 1), (3, 1), (1, 1)}
        arm.update((x, -2) for x in range(4))
        arm.update({(0, 1)} if right == e_right else {(-1, 0), (1, 0)})
        lit.update((2+extra+x if right else -4-extra-x, y) for x, y in arm)
    return lit


def reported(replay):
    return {'red': sorted(t[1] for t in replay.answer if t[2] == 'r'),
            'other_colour_at_Q': ('Y', Q, 'b') in replay.answer,
            'red_at_Q': ('Y', Q, 'r') in replay.answer,
            'mark_drive': replay.delivery_drive, 'receiving_drive_at_Q': replay.answer_drive}


def case(extra):
    first = points(extra, True)
    second = points(extra, False)
    rounds = 3 + extra//2
    b = Board(first | second, rounds=rounds, parity=1, dense=False)
    assert set(b.L) <= first & second
    d = 'D', MARK, 'r'
    right = (5+extra, -2)
    left = (-7-extra, -2)
    data = {'extra': extra, 'sites': b.n, 'rounds': rounds,
            'fixed_late': sorted(b.L), 'difference': sorted(first ^ second), 'cases': []}
    for e_right, image in [(True, first), (False, second)]:
        early = set(b.E) & image
        f = Film(early, b.L)
        support = {e for e, n in f.hits.items() if n}
        assert len(f.moves) == (4 if e_right else 8)
        for intervention in (('neither', 'left', 'right', 'both', 'first_only')
                             if e_right else ('neither',)):
            def interrupt(turn):
                _, r, _, _, x, _ = turn
                return ((x == left and intervention in ('left', 'both')) or
                        (x == right and (intervention in ('right', 'both') or
                                        (intervention == 'first_only' and r == 1))))
            formed = Groups(b).form({P}, early - {P}, b.L, cut=interrupt)
            changed = []
            for r in range(1, rounds + 1):
                assert formed.blocks(r-1) <= formed.blocks(r)
                changed.append(sorted(formed.blocks(r) - formed.blocks(r-1)))
            onset = next((i+1 for i, phase in enumerate(changed) if MARK in phase), None)
            if not e_right or intervention == 'both':
                assert onset is None
            else:
                assert onset == (rounds if intervention in ('right', 'first_only') else rounds-1)
            read = formed.continue_from_here().read(watch=d)
            assert not read.shared
            active = set(b.edges) - read.blocks(rounds)
            assert active >= support
            assert read.delivery == colours(active, {P}) and read.answer == receives(read.delivery)
            if intervention == 'neither':
                assert active == support
                assert (('Y', RIGHT, 'r') in read.answer) == e_right
                if extra:
                    assert ('Y', (1+extra, 1), 'r') not in read.answer
            record = {'right': 'E' if e_right else 'FG', 'suppress': intervention,
                      'onset_mark': onset, 'new_blocks': changed,
                      'delivered': reported(read), 'visits': read.ticks,
                      'intermediate_checks': read.checked}
            if intervention == 'neither':
                record['earlier'] = sorted(early)
                record['movements'] = len(f.moves)
                record['all_routes'] = sorted(f.hits)
                record['used'] = sorted(active)
                if e_right:
                    test = formed.continue_from_here().read(watch=d, omit=d)
                    assert test.answer == read.answer | {('Y', Q, 'r')}
                    assert test.delivery == read.delivery | {d} and d not in read.delivery
                    assert ('Y', RIGHT, 'r') in test.answer and ('Y', Q, 'b') in test.answer
                    record['omit_red_term'] = reported(test)
            data['cases'].append(record)
    return data


if __name__ == '__main__':
    print(json.dumps([case(k) for k in (0, 2, 6)], sort_keys=True, separators=(',', ':')))

"""Remove either or both earlier sources. Restore a single use or several."""
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from films import fixtures
from panel import Panel
from physical import U, V, R, colours, field

T = (0, 2)
KEEP = (U, V, (3, 3), (0, 1))


def choices(keys):
    for n in range(len(keys)+1):
        yield from map(frozenset, combinations(keys, n))


def altered(board, start, loss, restore, inhibit):
    """No answer signal enters the board. Force or suppress at the stated times."""
    seen = board.operation(start, ('early_Z', 'late_Z'),
                           withhold=[('Z', x) for x in loss])
    c = board.operation(seen, ('C',), force=[('C', p) for p in restore],
                        inhibit=[('C', p) for p in inhibit])
    b = board.operation(c, ('B',))
    end = board.operation(b, ('pass',))

    def fired(state, tag):
        return {label[1] for label in board.present(state) if label[0] == tag}

    return fired(c, 'C'), fired(b, 'B'), fired(end, 'pass'), end


def run():
    f = fixtures()
    board = Panel(f['A'] | f['B'] | f['A_prime'])
    points = f['A']
    intact, base, _ = field(board, points)
    assert base['Z'] == {R, T} and base['C'] == set(KEEP)
    state = board.initial
    for side in (board.early, board.late):
        state = board.visit(state, ['g']+[('place', p) for p in side if p in points])
    for roles in [('live',), ('H',), ('at_least_one', 'both'), ('L', 'Z')]:
        state = board.operation(state, roles)
    assert board.present(state) == {'g'} | {('L', x) for x in base['L']} | {('Z', R), ('Z', T)}
    interventions = [(loss, force, set()) for loss in choices([R, T]) for force in choices(KEEP)]
    interventions.extend((set(), set(), {x}) for x in KEEP)
    direct, response, rows = {}, {}, []
    for loss, force, off in interventions:
        c, b, passed, end = altered(board, state, loss, force, off)
        actual = colours(board, points, end, passed)
        expected = set(KEEP)
        if R in loss:
            expected -= {U, (3, 3)}
        if T in loss:
            expected -= {V, (0, 1)}
        expected = (expected | force) - off
        assert c == expected and b == c & {U, V}
        closed = {U, V} <= c
        assert base['live'] - passed == ({(U, V)} if closed else set())
        assert actual == response.setdefault(closed, actual)
        if not force and not off:
            direct[frozenset(loss)] = end
        rows.append(dict(withheld=sorted(loss), restored=sorted(force), suppressed_C=sorted(off),
                         responding_C=sorted(c), responding_B=sorted(b), closed=closed,
                         whole_state_as_before=end == intact, colourings=len(actual)))
    assert direct[frozenset()] == intact
    assert direct[frozenset([R])] != direct[frozenset([T])]
    diff = [sum(a[idx] != response[False][r][idx] for r, a in response[True].items())
            for idx in range(2)]
    assert diff == [32, 8]
    return dict(
        read='Fresh copies for each operation on A. R=(3,2), T=(0,2), u=(2,2), v=(1,2). '
             'The whole state includes connection loads after forming permissions. '
             'Restoring a response that is already active leaves it unchanged.',
        trials=len(rows), colourings=sum(row['colourings'] for row in rows),
        closed_trials=sum(row['closed'] for row in rows),
        whole_state_agreements=sum(row['whole_state_as_before'] for row in rows),
        changes_between_closed_and_open=dict(at_step=diff[0], at_later_place=diff[1]),
        operations=rows)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))

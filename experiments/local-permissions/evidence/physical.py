"""Use the dense changing field and compare with roles calculated separately."""
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from panel import Panel
from films import enumerate_moves, fixtures, grid, rectangle, union


U, V, W = (2, 2), (1, 2), (1, 1)
R, S = (3, 2), (1, 0)
EXTRA = (3, 4)
SWITCH = {(U, V), (W, V)}


def reference(board, points, act='base'):
    live = {e for e in board.edges if set(e) <= points}
    adjacent = {p: set() for p in board.vertices}
    for x, y in live:
        adjacent[x].add(y)
        adjacent[y].add(x)
    H = {x for x, a in adjacent.items() if len(a) >= 3}
    L = {x for x in H if len(adjacent[x] & H) >= 2}
    Z = {x for x, a in adjacent.items() if len(a) == 2 and a <= H}
    seen_z = Z.copy()
    if act == 'lower_Z':
        seen_z -= {R}
    if act == 'swap_Z':
        assert R in Z and S not in Z
        seen_z ^= {R, S}
    C = {x for x, a in adjacent.items() if a & seen_z}
    if act in ('write_C', 'swap_C'):
        assert len(C & {U, W}) == 1
        C ^= {U, W}
    B = C & L
    return {'place': set(points), 'live': live, 'H': H, 'L': L, 'Z': Z, 'C': C, 'B': B,
            'at_least_one': {e for e in live if set(e) & H},
            'both': {e for e in live if set(e) <= H},
            'early_Z': {e for e in live if e[0] in seen_z},
            'late_Z': {e for e in live if e[1] in seen_z},
            'pass': {e for e in live if not set(e) <= B}}


def substitutes(board, points, base, exchange=False):
    """Compare only calculated local reports. No substitutes in the dense board."""
    H, L, live = (base[k] for k in ('H', 'L', 'live'))
    no_low, count, spot = set(), set(), set(base['C'])-{U, W}
    spot.add(U if EXTRA in points else W)
    for x in H:
        near = {y for y in board.vertices if (x, y) in live or (y, x) in live}
        if not near & (H-L):
            no_low.add(x)
        l = len(near & L)
        if l >= 2 or (x not in L and l == 1):
            count.add(x)
    results = {}
    for name, c in [('local_absence', no_low), ('local_count', count), ('position', spot)]:
        if exchange:
            assert len(c & {U, W}) == 1
            c ^= {U, W}
        results[name] = dict(C=sorted(c), blocked=sorted(e for e in live if set(e) <= c & L))
    return results


def field(board, points, act='base'):
    """Present two occupancies. Permit red input only after all gates formed."""
    expected = reference(board, points, act)
    state = board.initial
    after_clear = None
    for side in (board.early, board.late):
        forced = ['g']+[('place', x) for x in side if x in points]
        state = board.visit(state, forced)
        assert board.present(state) == set(forced)
    for names in [('live',), ('H',), ('at_least_one', 'both'), ('L', 'Z'),
                  ('early_Z', 'late_Z'), ('C',), ('B',), ('pass',)]:
        options = {}
        if names == ('early_Z', 'late_Z'):
            if act == 'lower_Z':
                options['withhold'] = [('Z', R)]
            if act == 'lower_absent':
                assert S not in expected['Z']
                options['withhold'] = [('Z', S)]
        if names == ('C',) and act == 'write_C':
            options['inhibit'] = [('C', x) for x in (U, W) if x not in expected['C']]
            options['force'] = [('C', x) for x in (U, W) if x in expected['C']]
        state = board.operation(state, names, **options)
        want = {'g'} | {(k, x) for k in names for x in expected[k]}
        if names == ('C',) and act == 'swap_C':
            want ^= {('C', U), ('C', W)}
        assert board.present(state) == want, (act, names, board.present(state)^want)
        if names == ('L', 'Z') and act == 'swap_Z':
            state = board.exchange(state, 'Z', R, S)
        if names == ('C',):
            if act == 'swap_C':
                state = board.exchange(state, 'C', U, W)
            after_clear = board.visit(state, ('t',))
        if names == ('early_Z', 'late_Z') and act == 'lower_Z':
            copy = board.recall(state, [('Z', R)])
            assert board.present(copy) == {'bias', ('Z', R)}
    return state, expected, after_clear


def colours(board, points, state, passing):
    earlier = [x for x in board.early if x in points]
    results = {}
    for selected in product((0, 1), repeat=len(earlier)):
        red = {p for p, on in zip(earlier, selected) if on}
        start = board.visit(state, ['g']+[('red', x) for x in red])
        d = board.operation(start, ('signal',))
        y = board.operation(d, ('seen',))
        sent = {e for e in passing if e[0] in red}
        seen = {v for u, v in sent}
        assert board.present(d) == {'g'} | {('signal', e) for e in sent}
        assert board.present(y) == {'g'} | {('seen', v) for v in seen}
        results[tuple(sorted(red))] = (sent, seen)
    return results


def examine(board, points, name):
    early, late, pairs = grid(points)
    moves = enumerate_moves(len(early), pairs)
    allowed = union(moves)
    permitted = {(early[i], late[j]) for k, (i, j) in enumerate(pairs) if allowed >> k & 1}
    state, base, _ = field(board, points)
    blocked = base['live'] - base['pass']
    missing = permitted - base['pass']
    extra = base['pass'] - permitted
    assert not missing and (len(extra) == (name == 'squares'))
    if name == 'squares':
        assert extra == {((0, 0), (1, 0))}
    results = colours(board, points, state, base['pass'])
    trial = dict(sites=board.n, offset_base=board.base, potential_steps=len(board.edges),
                 early=early, late=late, live=len(pairs), movements=len(moves),
                 impossible=sorted(base['live']-permitted), blocked=sorted(blocked),
                 extra=sorted(extra), missing=sorted(missing), colourings=len(results),
                 high=sorted(base['H']), L=sorted(base['L']), Z=sorted(base['Z']),
                 C=sorted(base['C']), B=sorted(base['B']),
                 blocks_L_alone=sorted(e for e in base['live'] if set(e) <= base['L']))
    rivals = substitutes(board, points, base)
    if name in ('A', 'B', 'A_prime', 'C'):
        assert len(blocked) == 1 and len(trial['blocks_L_alone']) == 3
    for alt in ('local_absence', 'local_count'):
        if name == 'four':
            assert not blocked and len(rivals[alt]['blocked']) == 4
        else:
            assert rivals[alt]['C'] == trial['C']
            assert rivals[alt]['blocked'] == trial['blocked']
    if name == 'four':
        trial['rivals'] = {key: rivals[key] for key in ('local_absence', 'local_count')}
    if name not in ('A', 'B', 'A_prime'):
        return trial
    assert (rivals['position']['C'] == trial['C']) == (name != 'A_prime')
    trial['rivals'] = rivals
    trial['interruptions'] = {}
    changed, swapped, cleared = field(board, points, 'swap_C')
    written, forced, check = field(board, points, 'write_C')
    assert cleared == check and swapped == forced and written == changed
    assert (swapped['pass'] ^ base['pass']) == SWITCH
    after = substitutes(board, points, base, exchange=True)
    for alt in after:
        agree = (alt != 'position' or name != 'A_prime')
        assert (after[alt]['C'] == sorted(swapped['C'])) == agree
        assert (after[alt]['blocked'] == sorted(base['live'] - swapped['pass'])) == agree
    trial['rivals_after_C_exchange'] = after
    actions = ['swap_C']
    if name == 'A':
        actions.extend(('lower_absent', 'lower_Z', 'swap_Z'))
    for act in actions:
        if act != 'swap_C':
            changed, swapped, _ = field(board, points, act)
        delta = base['pass'] ^ swapped['pass']
        want = dict(swap_C=SWITCH, lower_Z={(U, V)}, lower_absent=set(), swap_Z=SWITCH)
        assert delta == want[act]
        if act == 'lower_absent':
            assert state == changed
        changed_results = colours(board, points, changed, swapped['pass'])
        at_input = at_output = 0
        examples = []
        for red, (before, outputs) in results.items():
            later, observed = changed_results[red]
            assert before ^ later == {e for e in delta if e[0] in red}
            assert outputs ^ observed <= {V}
            at_input += int(later != before)
            at_output += int(outputs != observed)
            if red in ((), (U,), (W,), tuple(early)):
                examples.append(dict(red=red, before=sorted(e for e in before if e[1] == V),
                                     after=sorted(e for e in later if e[1] == V),
                                     pooled=[V in outputs, V in observed]))
        trial['interruptions'][act] = dict(
            changed_C=sorted(base['C'] ^ swapped['C']), changed_gates=sorted(delta),
            blocked=sorted(base['live'] - swapped['pass']), colourings=len(changed_results),
            changed_delivery=at_input, changed_output=at_output, examples=examples)
    assert field(board, points)[0] == state
    return trial


def checks():
    f = fixtures()
    f['four'] = rectangle(0, -1, 2, 4)
    common = Panel(f['A'] | f['B'] | f['A_prime'])
    tests = {}
    for name in ('A', 'B', 'A_prime', 'single', 'four', 'C', 'squares'):
        board = Panel(f[name]) if name in ('C', 'squares') else common
        assert f[name] <= set(board.vertices)
        tests[name] = examine(board, f[name], name)
    return dict(
        scope='Even parity first. All colourings are fresh reads from copies after permission. '
              'The earlier and later pictures supply occupancy alone. C and squares have '
              'separate preparations. All other films share the union of A, B and A_prime.',
        interventions='R=(3,2), S=(1,0). Swap C gains at u=(2,2) and w=(1,1). '
                      'Forced C write gives the same full state after t. Lower Z recall at R '
                      'or the silent S, or swap R and S gains. Compare delivery to v=(1,2).',
        rivals='Local and position substitutes are alternative rule calculations only. '
               'All ignore the Z input to the two specified bits.',
        films=tests)


if __name__ == '__main__':
    print(json.dumps(checks(), indent=2))

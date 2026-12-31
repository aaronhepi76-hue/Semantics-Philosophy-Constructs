"""Use the two end values at one clock. Then interfere at the colour read."""
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from films import enumerate_moves, fixtures, grid, union
from gates import read, sample, Supply, update


def crossing(permanent):
    early, late, pairs = grid(fixtures()['A'])
    n = len(early)
    moves = enumerate_moves(n, pairs)
    source = early.index((2, 2))
    target = late.index((1, 2))
    other = early.index((1, 1))
    i = pairs.index((source, target))
    ends = [source, n+target]
    entry = 1 << i
    opened = (1 << len(pairs)) - 1
    permitted = union(moves)
    assert opened ^ permitted == entry and (other, target) in pairs
    grant = Supply(6, 3, permanent)
    _, q, _, _ = grant.constants()
    hit = []
    previous = []
    timeline = []

    def record(t, p, data):
        keep, y, x, _, _ = data
        if not keep & entry and not hit:
            hit.append((t, previous[:], p[:]))
        if t == 0 or (hit and t <= hit[0][0]+2):
            timeline.append((t, [p[j] for j in ends], y[i], x[i], bool(keep & entry)))
        previous[:] = p

    result = sample(n, pairs, grant, record=record)
    (when, before, during), = hit
    assert result['live'] == permitted
    cases = []
    for old_u, old_v in product((False, True), repeat=2):
        supplied = during[:]
        for use, j in zip((old_u, old_v), ends):
            if use:
                supplied[j] = before[j]
        keep, y, x, _, _ = update(supplied, pairs, opened, n, grant)
        assert keep & ~entry == permitted
        if old_u == old_v:
            assert bool(keep & entry) == old_u
        cases.append(dict(use_earlier_numbers=[old_u, old_v], endpoints=[supplied[j] for j in ends],
                          difference=y[i], report=x[i], passes=bool(keep & entry)))
    # A test of the same difference using the gate at the read on a copy
    # with the remembered closure erased, before allowing any more changes.
    final = result['p']
    regular, y, x, _, _ = update(final, pairs, result['live'], n, grant)
    recalculated = update(final, pairs, opened, n, grant)[0]
    assert regular == permitted
    before_y = before[source] - before[n+target]
    timeline.insert(1, (when-1, [before[j] for j in ends], before_y,
                        update(before, pairs, opened, n, grant)[2][i], True))
    timeline.append((result['settled'], [final[j] for j in ends], y[i], x[i], bool(regular & entry)))
    use = []
    # In the first rule only the output wire can be forced at delivery.
    # In the second the retained bit itself is changed, with no extra rounds.
    for has_red, competitor in product((False, True), repeat=2):
        colours = [False] * n
        colours[source], colours[other] = has_red, competitor
        sent, pooled = read(colours, pairs, regular, n)
        routed, changed = read(colours, pairs, regular | entry, n)
        recompute = read(colours, pairs, recalculated, n)
        assert not sent[i] and routed[i] == has_red
        assert pooled[target] == competitor and changed[target] == (competitor or has_red)
        assert [j for j in range(len(sent)) if sent[j] != routed[j]] == ([i] if has_red else [])
        assert all(a == b for j, (a, b) in enumerate(zip(pooled, changed)) if j != target)
        assert read(colours, pairs, regular, n) == (sent, pooled)
        use.append(dict(source=has_red, companion=competitor, at_step=[sent[i], routed[i]],
                        at_destination=[pooled[target], changed[target]],
                        gate_from_final_numbers_only=recompute[0][i]))
    delayed = None
    if permanent:
        control = sample(n, pairs, grant, hold=i)
        assert control['delayed'] == when
        delayed = dict(held_at=control['delayed'], closed_at=control['changes'][0][0],
                       final=bool(control['live'] & entry))
    return dict(rule='permanent' if permanent else 'first', K=6, D=3, unit=q,
                close_if_difference_at_most=-grant.K*q if permanent else -3*grant.K*q//2,
                times=timeline, same_tick=when, replacing_numbers=cases, hold_once=delayed,
                read_retested_from_final_numbers=bool(recalculated & entry),
                read_from_unaltered_rule=bool(regular & entry), delivery=use)


if __name__ == '__main__':
    print(json.dumps(dict(
        picture='A, even first. u=(2,2) to v=(1,2), with a second input w=(1,1)',
        times='Completed updates, earlier and later numbers, difference, report, permission',
        delivery='Each pair shows the normal read and opening the crossing just before delivery. '
                 'The alternative gate is formed afresh at the final numbers.',
        checks=[crossing(False), crossing(True)]), indent=2))

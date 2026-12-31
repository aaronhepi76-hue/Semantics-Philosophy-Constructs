"""Check joint use and individual changes in the cleared seven-place field."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from routes import layout, State
from field import drive
from histories import bits


N = 7
PLACES = range(N)
PROBES = (None, *PLACES)
FILMS = ('601', '603', '623', '612')
D = 7*N+1
TOTAL = Counter()


def code(text):
    return bits(map(int, text))


def measure(ring, state):
    answers = []
    for source in PROBES:
        action, through, out = ring.transmit(state, source)
        answers.append(ring.mask(out, 'V'))
    TOTAL['probes'] += len(answers)
    return answers


def permitted(open_mask):
    out = [0] * (N + 1)
    for e in PLACES:
        if open_mask >> e & 1:
            u, v = e, (e + 1) % N
            out[1+u] |= 1 << v
            out[1+v] |= 1 << u
    return out


def swap(base, s, t):
    change = base.copy()
    change[1+s] ^= 1 << t
    return change


def balanced(ring, state, edges):
    new = ring.change(state, edges)
    assert list(map(sum, new.loads)) == list(map(sum, state.loads))
    assert new.pulses == state.pulses
    TOTAL['edits_fixed_totals'] += 1
    restored = ring.change(new, [(a, b, -v) for a, b, v in edges])
    assert restored == state
    return new


def adjusted(ring, state, e, s, x):
    return balanced(ring, state, [(e,s,x),(e,'Z',-x),(s,'H',-x),('H','Z',x)])


def force_pair(ring, state, left, right):
    return ring.visit(ring.visit(state, (left, right)))


def rebuild(ring, state, select):
    changes = []
    for i, a in enumerate(ring.nodes):
        for j in range(i):
            b = ring.nodes[j]
            gain = F(state.loads[i][j] - ring.blank.loads[i][j], ring.unit)
            if select(a, b):
                changes.append((a, b, gain))
    return ring.change(ring.blank, changes)


def reduction(ring, state, open_mask):
    def special(a, b):
        return {a[0], b[0]} == {'E','S'}
    # Forget all changes other than E to S, then forget just these changes instead.
    keep = rebuild(ring, state, special)
    drop = rebuild(ring, state, lambda x, y: not special(x, y))
    whole = permitted(127)
    normal = permitted(open_mask)
    assert measure(ring, keep) == (permitted(0) if ring.rival else normal)
    assert measure(ring, drop) == (normal if ring.rival else whole)
    if ring.rival:
        assert keep == ring.blank and drop == state
        return
    # Read the mask directly from field increases. Only two ends per gap are retained.
    # All retained entries are set to a single unit, independently of the number closed.
    canon = []
    for e in PLACES:
        for s in (e, (e+1) % N):
            edge = ('E'+str(e), 'S'+str(s))
            if ring.link(state, *edge) > ring.link(ring.blank, *edge):
                canon.append((*edge, 1))
    recreated = ring.change(ring.blank, canon)
    assert measure(ring, recreated) == normal


def delivery(ring, opened, source, target, e):
    _, before, after = ring.transmit(opened, source)
    j = 'V'+str(target)
    assert j in ring.active(after) and e in ring.active(before)
    # Only this recipient sees a different pulse set, for its last drive.
    seen = State(before.pulses ^ (1 << ring.index[e]), before.loads)
    assert drive(seen, ring.index[j]) <= 0
    # Alternative intervention, same incoming pulses and same row sums everywhere.
    altered = balanced(ring, before, [(e,j,1),('H','Z',1),(e,'Z',-1),(j,'H',-1)])
    assert ring.amount(altered, j) == ring.amount(before, j) - 1
    out = ring.visit(altered, (), ring.group('V'))
    assert ring.active(out) == ring.active(after) - {j}
    # Setting the link to zero has the reverse effect on drive.
    q = ring.link(before, e, j)
    zeroed = ring.change(before, [(e, j, -q)])
    assert ring.amount(zeroed, j) > ring.amount(before, j)
    TOTAL['last_deliveries'] += 1


def incident(ring, state, open_mask, e, sender, target):
    edge, signal = 'E'+str(e), 'S'+str(sender)
    old = permitted(open_mask)
    one = swap(old, sender, target)
    is_open = bool(open_mask & (1 << e))
    if is_open:
        # This change is also possible by ordinary contact from any open gap.
        pair = force_pair(ring, state, edge, signal)
        assert measure(ring, pair) == one
        TOTAL['ordinary_closures'] += 1
        remote = (e+2) % N
        assert measure(ring, force_pair(ring, state, edge, 'S'+str(remote))) == old
    if ring.rival:
        return
    a = F(1, N+N-open_mask.bit_count()-1)
    prior = ring.link(state, edge, signal) - ring.link(ring.blank, edge, signal)
    assert prior == (0 if is_open else a)
    boundary = F(1,D) if is_open else F(2,D) - a
    for eps in (F(-1,100), 0, F(1,100)):
        altered = adjusted(ring, state, edge, signal, boundary + eps)
        new = measure(ring, altered)
        assert new == (old if (eps < 0) == is_open else one)
        probe = ring.visit(altered, (signal,))
        assert ring.amount(probe, edge) == -eps
        if not eps:
            TOTAL['exact_ties'] += 1
    if is_open:
        for delta, wanted in ((F(1,D), old), (F(1,D-1), one)):
            assert measure(ring, ring.change(state, [(edge,signal,delta)])) == wanted
    else:
        opened = adjusted(ring, state, edge, signal, -a)
        assert measure(ring, opened) == one
        delivery(ring, opened, sender, target, edge)
        restored = adjusted(ring, opened, edge, signal, a)
        assert restored == state and measure(ring, restored) == old
    TOTAL['incident_tests'] += 1


def named():
    stories = []
    for early, enabled in zip(FILMS, (3, 1, 2, 0)):
        normal = permitted(enabled)
        fields = []
        for rival in (False, True):
            ring = layout(N, 3, rival)
            history = []
            state = ring.blank
            for high, mid in ring.contacts(code(early), 7, None)[:5]:
                state = ring.visit(state, high, mid)
                history.append(sorted(ring.active(state)))
            assert measure(ring, state) == normal
            reduction(ring, state, enabled)
            for e in PLACES:
                left, right = e, (e+1) % N
                incident(ring, state, enabled, e, left, right)
                incident(ring, state, enabled, e, right, left)
            fields.append(dict(early=history, rival=rival, final_masks=normal,
                               ES_gain=[str(ring.link(state,'E'+str(e),'S0')
                                            - ring.link(ring.blank,'E'+str(e),'S0')) for e in PLACES]))
        stories.append(dict(first=early, second='012', fields=fields))
    return stories


def untouched():
    ring = layout(7,3)
    state = ring.before(code('612'),7)
    link = ring.link(state,'E0','S0')
    drives = []
    for count in range(3):
        assert measure(ring, state) == ([0,2,0,0,0,0,0,0] if count == 2 else [0]*8)
        assert ring.link(state,'E0','S0') == link
        source = ring.visit(state, ('S0',))
        value = ring.amount(source, 'E0')
        assert value == F(2+count,50) - F(1,13)
        drives.append(str(value))
        state = force_pair(ring, state, 'E0', 'S1')
    return dict(first='612', second='012', untouched_gain='1/13', drive_at_0_1_2_pairs=drives)


def other_views():
    for rival in (False, True):
        ring = layout(7,3,rival)
        def read(first, second, s):
            return measure(ring, ring.before(code(first), code(second)))[1+s]
        assert read('601', '501', 0) == 0 and read('601', '012', 0) == 2
        assert read('601', '012', 1) == 5 and read('012', '601', 1) == 1
        assert read('601', '501', 1) == 0
        # The last two lights can also be stationary, with 6 moving to 5.
        # The identical pictures do not tell a stay from a swap.
        small = layout(7,2,rival)
        result = measure(small, small.before(code('601'), code('012')))
        assert result[2] == 4
    return dict(same_ends=[0,2], reversed=[5,1], cap_too_small=4, actual=5)


if __name__ == '__main__':
    result = dict(named=named(), untouched=untouched(), other_views=other_views())
    result['counts'] = TOTAL
    print(json.dumps(result, indent=2, sort_keys=True))

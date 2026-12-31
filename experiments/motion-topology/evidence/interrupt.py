"""Physical four-return comparison. All tests begin from their prepared board."""
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from physical import Board, Run, SQUARES, P, Q, CENTRE, colours, receives

D = 'D', CENTRE, 'r'
Y = 'Y', Q, 'r'
B = 'B', 1, CENTRE


def run(b, active=None, **options):
    early = set(b.E) if active is None else set(b.E) & active
    late = set(b.L) if active is None else set(b.L) & active
    assert P in early and Q in late
    return Run(b).form({P}, early - {P}, late, **options).read(watch=D)


def summary(r):
    return {'blocked': CENTRE in r.blocks(r.b.rounds),
            'red_delivery': D in r.delivery, 'red_at_Q': Y in r.answer,
            'blue_at_Q': ('Y', Q, 'b') in r.answer, 'contacts': r.ticks,
            'red_recipients': sorted(t[1] for t in r.answer if t[2] == 'r')}


def check_four(b):
    original = run(b)
    assert original.blocks(1) == {CENTRE}
    assert original.delivery == colours(set(b.edges)-{CENTRE}, {P})
    assert original.answer == receives(original.delivery)
    arrivals = sorted(b.arrivals[B])
    times = {q: original.arrived[q] for q in arrivals if q in original.arrived}
    assert len(times) == 4
    assert set(times.values()) == {3, 4}
    assert all(t == 3 if q[2] == P else t == 4 for q, t in times.items())
    starts = sorted(q[2:4] for q in times)
    assert len(set(starts)) == 4
    assert [x for x, _ in starts] == [P, P, Q, Q]

    def response(result, wanted):
        assert {q for q in result.arrived if q in arrivals} == set(wanted)
        assert result.blocks(1) == ({CENTRE} if wanted else set())
        assert result.delivery == (original.delivery if wanted else original.delivery | {D})
        assert result.answer == (original.answer if wanted else original.answer | {Y})
        return summary(result)

    by_time = []
    for t in (0, 1, 2, 3, 4, len(b.V)):
        r = run(b, operations=t)
        remaining = [q for q, time in times.items() if time <= t]
        by_time.append({'operations': t, 'arrivals': len(remaining), **response(r, remaining)})
    portions = []
    for size in range(5):
        for keep in combinations(range(4), size):
            off = {start for i, start in enumerate(starts) if i not in keep}

            def interrupted(q):
                # Silence the first turn through the endpoint opposite the seed.
                return q[2:4] in off and q[4] in q[3]
            r = run(b, cut=interrupted)
            remaining = {q for q in times if q[2:4] not in off}
            portions.append({'preserve': keep, **response(r, remaining)})
    # Omit both directions through one physical point of a loop, including
    # relay sets with other origins, and compare with a paired omission.
    locations = {(-1, 1): P, (2, -1): Q}
    through = []
    for cut in ((), ((-1, 1),), ((2, -1),), tuple(locations)):
        r = run(b, cut=lambda q: q[4] in cut)
        off = {locations[x] for x in cut}
        through.append({'quiet_turns': cut, **response(r, [q for q in times if q[2] not in off])})
    assert run(b).state == original.state
    return {'by_time': by_time, 'directions': [
            {'origin': q[2], 'first': q[3], 'last_turn': q[4], 'operation': t}
            for q, t in times.items()], 'subsets': portions, 'cuts': through,
            'unchanged_preparation_recovers': True, 'baseline': summary(original)}


def local(b):
    only = run(b, {P, Q})
    assert only.answer == {Y} and only.delivery == {D}
    line = {(x, 0) for x in range(-1, 3)}
    r = run(b, line)
    changed = run(b, line, remove_singletons=True)
    assert r.arrived.keys().isdisjoint(b.arrivals[B])
    assert CENTRE in r.blocks(1) and r.blocks(1) - {CENTRE} == changed.blocks(1)
    assert Y not in r.answer and changed.answer == (r.answer | {Y})
    assert D not in r.delivery and changed.delivery == (r.delivery | {D})
    return {'only_endpoints': summary(only), 'line': summary(r),
            'line_without_F': summary(changed)}


def other_branch():
    b = Board([(x, y) for x in (0, 1) for y in (-1, 0, 1)])
    original = run(b)
    assert original.blocks(1) == set() and Y in original.answer
    assert not set(b.arrivals[B]).intersection(original.arrived)
    # P-originating signals at the last two turns before the other branch Q.
    wrong = sorted(q for q in original.arrived if q[2] == P and q[3] != CENTRE
                   and any(Q in f for f in q[5]))
    assert len(wrong) == 2 and all(original.arrived[q] == 2 for q in wrong)
    results = []
    for term in wrong:
        assert term not in b.arrivals[B]
        r = run(b, divert=[(term, B, 1)])
        assert r.blocks(1) == {CENTRE}
        assert r.arrived == original.arrived
        assert Y not in r.answer and r.answer == original.answer - {Y}
        assert r.delivery == original.delivery - {D}
        results.append({'wrong_last_turn': term[4], **summary(r)})
    return {'sites': b.n, 'ordinary': summary(original),
            'arrive_near_Q': [original.arrived[q] for q in wrong], 'diverted': results}


def perimeter_pair(w):
    left = {(x, y) for x in range(-w, 1) for y in range(3)
            if x in (-w, 0) or y in (0, 2)}
    right = {(x, y) for x in (1, 2) for y in (-1, 0)}
    b = Board(left | right)
    assert len(b.edges) == len(b.V) + 1
    # Suppress both returns on the right. Read timing on the left independently.
    r = run(b, cut=lambda q: q[4] == (2, -1))
    left_ops = [r.arrived[q] for q in b.arrivals[B] if q in r.arrived]
    assert left_ops == [len(left)-1]*2 and r.blocks(1) == {CENTRE}
    assert Y not in r.answer
    early = run(b, cut=lambda q: q[4] == (2, -1), operations=len(left)-2)
    assert early.blocks(1) == set() and Y in early.answer
    return {'left_length': len(left), 'right_length': len(right), 'sites': b.n,
            'left_return_operations': left_ops, 'one_operation_short': summary(early),
            'complete': summary(r)}


def main():
    b = Board(SQUARES)
    report = {'sites': b.n, 'two_squares': check_four(b), 'controls': local(b),
              'two_branches': other_branch(),
              'longer': [perimeter_pair(w) for w in (2, 3)]}
    twice = Board(SQUARES, rounds=2)
    first, second = run(b), run(twice)
    assert first.answer == second.answer and first.blocks(1) == second.blocks(2)
    assert first.delivery == second.delivery
    report['two_rounds'] = {'sites': twice.n, **summary(second)}
    return report


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))

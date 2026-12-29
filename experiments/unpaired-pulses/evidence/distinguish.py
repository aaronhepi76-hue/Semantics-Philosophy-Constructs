"""Checks after e7b535e, specified at 146a6c3. Run with Python 3.11+."""
from collections import Counter
import itertools as it
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from compare import measurement, IN, OUT, HOP, LAST, LEVELS
from outside import matched_histories, failure
from relay import Relay
from sweep import gates, changed, ROWS


def source_test():
    rows = []
    for start, replacement in ((1, 3), (3, 1)):
        for mode in ('carry', 'permission'):
            for when in ('before', 'after', 'restore'):
                r = Relay(mode)
                for e in (('level', 0, start), LEVELS[1], IN):
                    r.receive(e)
                if when == 'before':
                    r.cells[0, 0] = replacement
                first = r.transfer(HOP)
                r.gates.remove(IN[1:])  # Same isolation, directly after the hop.
                if when in ('after', 'restore'):
                    r.cells[0, 0] = replacement
                    if when == 'restore':
                        r.cells[0, 0] = start
                assert not list(r.ready())
                r.receive(OUT)
                second = r.transfer(LAST)
                m = measurement(r)
                if mode == 'carry':
                    expected = replacement if when == 'before' else start
                    assert first == second == (expected, expected)
                else:
                    expected = replacement if when != 'restore' else start
                    assert first == ('on', 'on') and second == ('on', expected)
                assert m['amount'] == expected and m['report'] == ('above' if expected == 1 else 'below')
                rows.append(dict(start=start, change_to=replacement, kind=mode, change=when,
                                 first=first, second=second, used=m, source=r.cells[0, 0]))
    return rows


def after_crossing():
    out = []
    # Inspect the argument at the receiving operation, not just the value returned.
    for name, ports in [('past_end', ('LR', 'RA'))] + [(k, changed(f)) for k, f in ROWS]:
        for level in (1, 3):
            r = Relay('permission')
            c = Relay('carry')
            for event in (('level', 0, level), LEVELS[1]) + gates(ports):
                r.receive(event)
                c.receive(event)
            received = []

            def inspector(frame, event, arg):
                if event == 'call' and frame.f_code is Relay.accept.__code__:
                    if frame.f_locals['self'] is r:
                        received.append(frame.f_locals['signal'])

            before = sys.getprofile()
            sys.setprofile(inspector)
            transferred = []
            try:
                while (move := next(r.ready(), None)) is not None:
                    assert move in set(c.ready())
                    sent, stored = r.transfer(move)
                    c.transfer(move)
                    transferred.append((move, sent, stored))
            finally:
                sys.setprofile(before)
            assert not list(c.ready()) and r.sample(2) == c.sample(2)
            assert received == ['on'] * len(transferred)
            if name == 'past_end':
                assert len(received) == 3 and r.cells[0, 2] == r.cells[1, 2] == 'on'
            out.append(dict(ports=ports, case=name, left=level, received=received,
                            transfers=transferred, result=r.sample(2)))
    return out


def outside_controls():
    cases = matched_histories()
    orig = cases['ordinary']['schedule']
    dropped = cases['reset']['schedule'].replace('>LM +M !L1', '>LM !L1')
    assert dropped.count('+M') == 1 and '-M' in dropped
    assert failure(dropped.split()) == 'forbidden drop'
    assert failure(dropped.split(), reset=True) is None
    switched = orig.replace('!L1 !R3', '!R3 !L1')
    assert switched != orig and failure(switched.split()) is None
    assert len({tuple(x for x in s.split() if x.startswith('@'))
                for s in (orig, switched, dropped)}) == 1
    return dict(ordinary=orig, earlier_strength_from_right=switched,
                middle_stays_down_after_drop=dropped)


def connects(reach, a, b):
    return bool(reach[a] & (1 << b))


def rules(reach, u, v, e, f):
    a, b = e
    c, d = f
    excluded = connects(reach, b, c) and connects(reach, d, a)
    linked = ((connects(reach, u, a) and connects(reach, b, c) and connects(reach, d, v)) or
              (connects(reach, u, c) and connects(reach, d, a) and connects(reach, b, v)))
    return excluded, linked


def two_reports(n):
    # Candidate orders form an independent oracle for each enlarged record.
    rises = list(it.permutations(range(n)))
    allows = {(a, b): sum(1 << i for i, order in enumerate(rises)
                          if order.index(a) < order.index(b))
              for a, b in it.permutations(range(n), 2)}
    wires = list(it.combinations(range(n), 2))
    totals = Counter()
    for states in it.product((0, 1, 2), repeat=len(wires)):
        valid = (1 << len(rises)) - 1
        reach = [1 << i for i in range(n)]  # Include zero-length paths.
        absent = []
        for w, s in zip(wires, states):
            if not s:
                absent.append(w)
                continue
            a, b = w if s == 1 else w[::-1]
            valid &= allows[a, b]
            reach[a] |= 1 << b
        if not valid:
            continue
        totals['legal_backgrounds'] += 1
        for k in range(n):
            for u in range(n):
                if connects(reach, u, k):
                    reach[u] |= reach[k]
        for ab, cd in it.combinations(absent, 2):
            for e, f in it.product((ab, ab[::-1]), (cd, cd[::-1])):
                totals['background_and_two_directed_reports'] += 1
                first, second = valid & allows[e], valid & allows[f]
                if not first or not second:
                    continue
                totals['each_possible'] += 1
                both = first & second
                conflict, _ = rules(reach, 0, 1, e, f)
                assert conflict == (not both), (states, e, f)
                if conflict:
                    totals['mutually_exclusive'] += 1
                    continue
                totals['both_possible'] += 1
                for u, v in ((0, 1), (1, 0)):
                    other = allows[v, u]
                    if first & other and second & other:
                        totals['eligible_directed_queries'] += 1
                        prediction = rules(reach, u, v, e, f)[1]
                        assert prediction == (not (both & other)), (states, e, f, u)
                        if prediction:
                            totals['jointly_settle_LR' if u == 0 else 'jointly_settle_RL'] += 1
        # The same wire in opposite directions is outside the main sweep.
        if n == 2 and len(absent) == 1:
            assert rules(reach, 0, 1, (0, 1), (1, 0))[0]
            assert not allows[0, 1] & allows[1, 0]
    return totals


if __name__ == '__main__':
    print(json.dumps(dict(active_source=source_test(), all_permission_signals=after_crossing(),
                          ordered_records=outside_controls(),
                          pair_checks={n: two_reports(n) for n in range(2, 6)}),
                     indent=2, sort_keys=True))

"""External test for device.py. Standard library only, run with assertions.

Pin and pulse addresses are zero-based in this file. The worked example in
the record labels the four places starting at one. Exhaust the balanced
records and partial assignments. Replay orders as described in the guide.
"""
from collections import defaultdict
from copy import copy
import itertools as it
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from device import Receiver

BITS = (0, 1)


def possible_orders(copies):
    # Actual objects have distinct indices, including identical mark-value pairs.
    objects = tuple(it.product(BITS, BITS, range(copies)))
    permitted = defaultdict(set)
    for order in it.permutations(objects):
        visible = tuple(obj[0] for obj in order)
        values = tuple(obj[1] for obj in order)
        for flip in BITS:
            permitted[tuple(v ^ flip for v in visible)].add(values)
    assert len(permitted) == math.comb(len(objects), len(objects)//2)
    return permitted


def allowed_pulses(options):
    # Build a truth table by hiding arbitrary entries of real orders.
    # Missing keys correspond to incompatible assertions. No signal or
    # grouping is available to this function.
    result = {}
    for values in sorted(options):
        for pins in it.product(*[(None, v) for v in values]):
            if pins not in result:
                result[pins] = [0] * len(values)
            for i, value in enumerate(values):
                result[pins][i] |= 1 << value
    return {p: tuple(bits) for p, bits in result.items()}


def prepare(signals, copies, rival):
    r = Receiver(copies, recompute=rival)
    for i, bit in enumerate(signals):
        r.arrive(bit)
        wanted = tuple(tuple(k for k, z in enumerate(signals[:i+1]) if z == v)
                       for v in signals[:i+1])
        assert r.links == wanted
    assert r.closed and not any(r.reads) and not any(v is not None for v in r.pins)
    assert r.signals == (signals if rival else None)
    return r


def observed(r):
    return tuple(int(r.pulse(i, 0)) + 2 * int(r.pulse(i, 1)) for i in range(len(r.pins)))


def all_states(r, start=0):
    # A partial assignment is reached once by adding its pins from left to
    # right. The two branches at each new address do not share mutable state.
    yield r
    for i in range(start, len(r.pins)):
        for value in BITS:
            child = copy(r)
            child.assert_value(i, value)
            yield from all_states(child, i + 1)


def test_recipient(r, answers, check_all_last_steps):
    # Observe first. Only the examiner can consult the reference calculation.
    fits = fails = transitions = 0
    n = len(r.pins)
    empty = (0,) * n
    known = {} if check_all_last_steps else None
    for now in all_states(r):
        reply = observed(now)
        if any(v is not None for v in now.pins):
            assert all(now.uses(i) == r.links[i] for i in range(n))
        assert reply == answers.get(now.pins, empty), (r.links, now.pins, reply)
        assert now.conflict == (now.pins not in answers)
        if now.conflict:
            fails += 1
        else:
            fits += 1
        if check_all_last_steps:
            known[now.pins] = now
    assert fits == len(answers) and fits + fails == 3**n
    if check_all_last_steps:
        # On one record per size per implementation, check each transition
        # from every reachable state. The entire stored state must reconverge.
        for pins, base in known.items():
            for i, old in enumerate(pins):
                if old is None:
                    for bit in BITS:
                        changed = copy(base)
                        changed.assert_value(i, bit)
                        assert changed.snapshot() == known[changed.pins].snapshot()
                        transitions += 1
        assert transitions == 2*n*(3**(n-1))
    return fits, fails, transitions


def distinguishing_checks(tables, n, copies):
    # The at-most-copies level suffices to separate every distinct full
    # preparation. Every common probe used here is compatible with both.
    probes = [p for p in it.product((None, *BITS), repeat=n)
              if n - p.count(None) <= copies]
    prefixes = {word: tuple(table[p] for p in probes) for word, table in tables.items()}
    classes = []
    for budget in range(copies + 1):
        allowed = [i for i, p in enumerate(probes) if n - p.count(None) <= budget]
        classes.append(len({tuple(profile[i] for i in allowed) for profile in prefixes.values()}))
    assert classes == [1] * copies + [len(tables)]
    separators = 0
    for left, right in it.combinations(prefixes.values(), 2):
        i = next(i for i, (a, b) in enumerate(zip(left, right)) if a != b)
        assert n - probes[i].count(None) == copies
        separators += 1
    return classes, separators


def survey(copies):
    n = 4 * copies
    permitted = possible_orders(copies)
    tables = {}
    central, recomputing = set(), set()
    fits = fails = all_steps = 0
    for k, (signals, values) in enumerate(sorted(permitted.items())):
        # Distinct signal records may admit the very same full orders of
        # values. Group only for the independent state count.
        worlds = frozenset(values)
        if worlds not in tables:
            tables[worlds] = allowed_pulses(worlds)
        answers = tables[worlds]
        r = prepare(signals, copies, False)
        rival = prepare(signals, copies, True)
        assert r.links == rival.links
        central.add(tuple(r.snapshot().items()))
        recomputing.add(tuple(rival.snapshot().items()))
        result = test_recipient(r, answers, k == 0)
        assert result == test_recipient(rival, answers, k == 0)
        fits += result[0]
        fails += result[1]
        all_steps += result[2]
    classes, separators = distinguishing_checks(tables, n, copies)
    assert len(central) == len(tables) == (3 if copies == 1 else 35)
    assert len(recomputing) == len(permitted)
    return dict(places=n, permutations_with_convention=2*math.factorial(n),
                balanced_records=len(permitted), distinct_value_relations=len(tables),
                fitting_per_device=fits, conflicting_per_device=fails,
                pulse_checks_per_device=2*n*(fits+fails),
                order_transition_checks_per_device=all_steps,
                order_check_record="0"*(n//2)+"1"*(n//2),
                actual_closure_states_main=len(central),
                actual_closure_states_rival=len(recomputing),
                required_by_budget_from_zero=classes,
                pairs_separated_by_common_fitting_pins=separators)


def register_edits():
    # Same archived initial pattern in both. Closed copies isolate each edit.
    a = (0, 1, 0, 1)
    b = (0, 1, 1, 0)
    baseline = (1, 3, 2, 3)
    other = (1, 3, 3, 2)
    result = {}
    for rival in (False, True):
        base = prepare(a, 1, rival)
        alternate = prepare(b, 1, rival)
        rows = []
        changes = [("ordinary", "links", base.links),
                   ("replace links", "links", alternate.links),
                   ("restore links", "links", base.links)]
        if rival:
            changes.extend([("replace signals", "signals", b),
                            ("restore signals", "signals", a)])
        before = base.snapshot()
        for change, name, value in changes:
            setattr(base, name, value)
            assert base.snapshot() == {**before, name: value}
            working = copy(base)
            working.assert_value(0, 0)
            reply = observed(working)
            swap = change == ("replace signals" if rival else "replace links")
            assert reply == (other if swap else baseline)
            reads = tuple(j+1 for j in working.uses(2))
            assert reads == ((2, 3) if swap else (1, 3))
            rows.append(dict(change=change, count_inputs_at_place_3=reads,
                             passed_values_by_place=[("", "0", "1", "01")[v] for v in reply]))
        assert base.snapshot() == before
        result["recomputing" if rival else "stored"] = rows
    return result


def changed_grants():
    objects = list(it.product(BITS, repeat=2))
    signals = (0, 1, 0, 1)
    trials = []
    for mode, order, flips in (("ordinary", "1324", "0000"),
                               ("other stable convention", "3142", "1111"),
                               ("changing convention", "1234", "0110"),
                               ("repeated sources", "1313", "0000")):
        chosen = [objects[int(c)-1] for c in order]
        observed_signals = tuple(a ^ int(f) for (a, _), f in zip(chosen, flips))
        values = tuple(b for _, b in chosen)
        assert observed_signals == signals and values[0] == 0
        if mode == "changing convention":
            assert len(set(order)) == 4 and len(set(flips)) > 1
        elif mode == "repeated sources":
            assert len(set(order)) < 4 and len(set(flips)) == 1
        else:
            assert values == (0, 0, 1, 1) and len(set(order)) == 4
        r = prepare(observed_signals, 1, False)
        r.assert_value(0, values[0])
        passes = r.pulse(2, values[2])
        assert passes == (mode in ("ordinary", "other stable convention"))
        trials.append(dict(law=mode, order=order, flips=flips, actual=values,
                           passes_actual_value_at_3=passes))
    return trials


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(dict(edits=register_edits(), limits=changed_grants(),
                          surveys=[survey(c) for c in (1, 2)]), indent=2))

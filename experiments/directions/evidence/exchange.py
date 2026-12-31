"""Examiner interventions on directed states and the later read.
Run python3 -ISB exchange.py. No trajectory identifier enters a packet.
"""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import centre, marked_counts, moves, panel, side
from checks_faces import turns, boundaries
from packets import prepare, read


PROBE = 8  # same leaf on the two fixed pictures, checked before every experiment


def execute(machine, marks, edits=(), restore=None, drop=()):
    """Work on fresh copies. An edit names a clock, current wire and attained sum.
    The separate drop control interrupts packets after five transitions.
    """
    flags, active = machine.launch(marks)
    changes = {(t, d): q for t, d, q in edits}
    frames, stops = [], {}
    for t in range(4*machine.K):
        if not active:
            break
        for d, (b, q, seen) in active.items():
            if (t, d) in changes:
                replacement = changes.pop((t, d))
                assert replacement != q
                active[d] = b, replacement, seen
        if t == 20 and restore is not None:
            assert active.keys() == restore.keys()
            assert sum(active[d] != restore[d] for d in active) == len(edits)
            for d, (b, q, seen) in active.items():
                assert (b, seen) == (restore[d][0], restore[d][2])
                active[d] = b, restore[d][1], seen
        if t == 5:
            for d in drop:
                del active[d]
        frames.append(active.copy())
        active, stopped = machine.advance(marks, flags, active)
        if stopped:
            assert t+1 == 32
            stops.update(stopped)
    assert not active and not changes and len(stops) == 4-len(drop)
    held = machine.collect(flags)
    assert len(set(held)) == 1
    assert held[0] == any(result[3] for result in stops.values())
    return frames, stops, held


def measurements(run):
    frames, stops, held = run
    return dict(terminal_residues=sorted(row[1] for row in stops.values()),
                raised=sum(row[3] for row in stops.values()), held=held[0],
                pulse_absent=read(held, False)[PROBE], pulse_present=read(held, True)[PROBE])


def projection(sites, machine, name):
    """Examiner's index on the marked circuit type from the fixed comparison."""
    left = side()
    right = [(8-x, 8-y) for x, y in left]
    paths = [left, right] if name == 'A' else [centre()]
    index = {p: i % 16 for path in paths for i, p in enumerate(path)}
    return {d: (index[sites[machine.at[d ^ 1]]], index[sites[machine.at[d]]])
            for d in machine.next if sites[machine.at[d]] in index}


def match(target, donor, clocks, *, same_wire=False):
    """Use only current directed contacts, projection and clock to pair the copies."""
    edits = []
    for role, t in enumerate(clocks):
        here = target['run'][0][t]
        there = donor['run'][0][t]
        for d, (b, q, seen) in sorted(here.items()):
            if b != role:
                continue
            if same_wire:
                sources = [d]
            else:
                label = target['projection'][d]
                sources = [e for e in there if donor['projection'][e] == label]
                assert len(sources) == 2 and d not in sources
            values = {there[e] for e in sources}
            assert len(values) == 1
            other_role, replacement, other_seen = values.pop()
            assert b == other_role and seen == other_seen
            edits.append((t, d, q, replacement))
    assert len(edits) == 4
    return edits


def exchanges(target, donor, clocks, *, same_wire=False):
    """Every subset, including all singles, pairs and triples. Restore before stop."""
    edits = match(target, donor, clocks, same_wire=same_wire)
    assert all((q-v) % 8 == 4 for t, d, q, v in edits)
    machine, marks, base = (target[k] for k in ('machine', 'marks', 'run'))
    rows = []
    for n in range(5):
        effects = []
        for subset in combinations(edits, n):
            changes = [(t, d, v) for t, d, q, v in subset]
            altered = execute(machine, marks, changes)
            frames, stops, held = altered
            assert len(frames) == 32
            for before, after in zip(base[0], frames):
                assert before.keys() == after.keys()
                for d, (b, q, seen) in before.items():
                    assert (b, seen) == (after[d][0], after[d][2])
            assert sum(base[1][d] != stops[d] for d in stops) == n
            assert sum(row[3] for row in stops.values()) == (4-n if base[2][0] else n)
            rescued = execute(machine, marks, changes, restore=base[0][20])
            assert rescued[0][:20] == frames[:20]
            assert rescued[0][20:] == base[0][20:] and rescued[1:] == base[1:]
            effects.append(measurements(altered))
        assert all(e == effects[0] for e in effects)
        rows.append(dict(changed=n, subsets=len(effects), restored_at_20=base[2][0], **effects[0]))
    return dict(edits=edits, outcomes=rows)


def interrupted(target):
    base = target['run']
    counts = Counter()
    for n in range(5):
        for dropped in combinations(base[0][5], n):
            run = execute(target['machine'], target['marks'], drop=dropped)
            assert all(v == (base[2][0] and n < 4) for v in run[2])
            counts[n] += int(read(run[2], True)[PROBE])
    assert execute(target['machine'], target['marks']) == base
    return [counts[n] for n in range(5)]


def later(held, probe):
    """No board, earlier incidence, reports, packets or movements in this read."""
    changed = list(held)
    changed[probe] = not held[probe]
    results = []
    for pulse in (False, True):
        original = read(held, pulse)
        inverted = read(changed, pulse)
        disconnected = read((False,)*len(held), pulse)
        restored = read(held, pulse)
        assert original == restored
        assert [i for i in range(len(held)) if original[i] != inverted[i]] == (
            [probe] if pulse else [])
        assert not any(disconnected)
        results.append(dict(pulse=pulse, ordinary=original[probe], cut=disconnected[probe],
                            probe_inverted=inverted[probe], restored=restored[probe]))
    return results


def setup(name, handed):
    sites, links, marks = panel(name)
    assert sites[PROBE] == (-1, -1)
    machine, log = prepare(len(sites), links, turns(sites, links, handed), 34)
    boundaries(machine)
    run = execute(machine, marks)
    frames, stops, held = run
    choices = moves(len(sites), links)
    counts = marked_counts(choices, marks)
    union = 0
    for word in choices:
        union |= word
    assert log['permitted'] == union
    assert held == machine.form(marks) == (bool(counts[1]),)*len(sites)
    assert counts == ([2, 4, 2] if name == 'A' else [4, 0, 4])
    assert len(frames) == 32 and all(len(frame) == 4 for frame in frames)
    for t, frame in enumerate(frames):
        assert all(seen is (None if t < 16 else False) for _, _, seen in frame.values())
    assert all(v[1] == (0 if name == 'A' else 4) and v[2] is False for v in stops.values())
    p = projection(sites, machine, name)
    isolated = later(held, PROBE)
    # Examiner's rival retains the picture and computes again, ignoring the probe edit.
    for row in isolated:
        repeated = read(machine.form(marks), row['pulse'])[PROBE]
        assert repeated == row['ordinary']
        assert (repeated != row['probe_inverted']) == row['pulse']
        row['recalculation_ignoring_edit'] = repeated
    record = dict(marks=marks, uses=counts, permissions=log, stop_after=32,
                  stops=stops, measurements=measurements(run), read=isolated)
    return dict(sites=sites, machine=machine, marks=marks, run=run, projection=p, report=record)


def study():
    ordinary = {name: setup(name, 1) for name in 'AB'}
    mirror = {name: setup(name, -1) for name in 'AB'}
    a, b = (ordinary[name] for name in 'AB')
    assert a['sites'] == b['sites'] and a['machine'].links == b['machine'].links
    assert a['machine'].next == b['machine'].next
    for t in range(32):
        f, g = a['run'][0][t], b['run'][0][t]
        assert not f.keys() & g.keys()
        assert Counter(a['projection'][d] for d in f) == Counter(b['projection'][d] for d in g)
    # A fixed routing permutation and elapsed time fix the entire predecessor sequence.
    route = a['machine'].next
    predecessor = {e: (d, s) for d, (e, s) in route.items()}
    assert len(predecessor) == len(route)
    for name in 'AB':
        case, altered = ordinary[name], mirror[name]
        assert case['machine'].next == {d: (e, -s) for d, (e, s) in altered['machine'].next.items()}
        assert case['run'][1:] == altered['run'][1:]
        frames = case['run'][0]
        for t, frame in enumerate(frames):
            for d, (role, total, seen) in frame.items():
                assert altered['run'][0][t][d] == (role, -total % 8, seen)
                e, accumulated = d, 0
                for _ in range(t):
                    e, change = predecessor[e]
                    accumulated += change
                assert accumulated % 8 == total
        report = case['report']
        report['snapshots'] = {t: frames[t] for t in (0, 5, 6, 12, 15, 16, 20, 31)}
        report['true_reads_after_interrupting_n'] = interrupted(case)
        donor = ordinary['B' if name == 'A' else 'A']
        cross = exchanges(case, donor, (12, 12))
        separate = exchanges(case, donor, (15, 5))
        assert separate['outcomes'] == cross['outcomes']
        cross['edits_at_other_clocks_with_same_outcomes'] = separate['edits']
        report['relative_transfer'] = cross
        clocks = (6, 5) if name == 'A' else (16, 5)
        same = exchanges(case, altered, clocks, same_wire=True)
        reverse = exchanges(altered, case, clocks, same_wire=True)
        assert same['outcomes'] == reverse['outcomes']
        assert same['edits'] == [(t, d, new, old) for t, d, old, new in reverse['edits']]
        report['same_wire_opposite_convention'] = same

    # At 15 the reverse sums differ by two. The changed B terminal remains nonzero.
    unchanged = match(b, a, (15, 15))[2:]
    assert all((q, v) == (2, 4) for t, d, q, v in unchanged)
    edits = [(t, d, v) for t, d, q, v in unchanged]
    single = execute(b['machine'], b['marks'], edits[:1])
    assert sorted(x[1] for x in single[1].values()) == [4, 4, 4, 6]
    assert single[2] == b['run'][2]
    switched = execute(b['machine'], b['marks'], edits)
    assert sorted(x[1] for x in switched[1].values()) == [4, 4, 6, 6]
    assert b['run'][2] == switched[2]
    restored = execute(b['machine'], b['marks'], edits, restore=b['run'][0][20])
    assert restored[1:] == b['run'][1:]
    # Index the examined wires once, including both ends of each physical contact.
    selected = sorted({d for c in ordinary.values() for f in c['report']['snapshots'].values()
                       for d in f})
    sites, at = a['sites'], a['machine'].at
    return dict(
        units='K=34 per time, D=4. Wire 2i leaves early and 2i+1 leaves late. '
              'Snapshots after t transitions map current directed wires to starting '
              'role, turns modulo eight and first subsequent encounter (null until '
              'then, true if opposite role). Stops add the signal. Edits give t, '
              'wire, previous and donor sum. Subsets of size 0 to 4 number 1,4,6,4,1. '
              'The isolated probe is always the leaf (-1,-1).',
        comparison='Relative transfers use matching projected contacts at the same '
                   'elapsed time on different physical loops. No common active '
                   'directed wire at any equal clock in A and B. At fixed routing '
                   'and turn table a directed wire and elapsed time fix the sum. '
                   'Same-wire transfers use a changed global turn convention on the '
                   'same film. Both directions of this exchange gave the same outcomes.',
        wires={d: [sites[at[d ^ 1]], sites[at[d]]] for d in selected},
        films={name: ordinary[name]['report'] for name in 'AB'},
        nonzero_control_B=dict(edits=unchanged, first_only=measurements(single),
                               result=measurements(switched),
                               restored=measurements(restored)))


if __name__ == '__main__':
    print(json.dumps(study(), indent=2))

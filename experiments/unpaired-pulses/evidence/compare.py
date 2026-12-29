"""External interventions, tiny order sweep and direct inspection of operands."""
from collections import Counter
import copy
import itertools
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from relay import Relay, late, old, SHA, SIGNS

LEFT, RIGHT, MIDDLE = 0, 1, 2
LEVELS = (('level', 0, 1), ('level', 1, 3))
IN, OUT = ('gate', 0, 2), ('gate', 2, 1)
HOP, LAST = (0, 0, 2), (0, 2, 1)
KINDS = ('carry', 'permission', 'opening')


def settle(device):
    # This is discretion of the examiner, never an event on the device.
    while (move := next(device.ready(), None)) is not None:
        device.transfer(move)


def measurement(device, sample=2, imposed=None):
    """Capture each real contrast call independently of the reported answer."""
    calls = []

    def observe(frame, event, value):
        if frame.f_code is old.contrast.__code__ and event == 'return':
            f = frame.f_locals
            calls.append((f['x'], f['pair'], value))

    before = device.state()
    previous = sys.getprofile()
    sys.setprofile(observe)
    try:
        which, amount, sign = device.sample(sample, imposed)
    finally:
        sys.setprofile(previous)
    assert before == device.state()
    if which is None or imposed is not None:
        assert not calls
    else:
        assert calls == [(sample, (1, amount), sign)]
    return dict(line=which, amount=amount, report=sign, contrast_calls=calls)


def schedule(kind, events):
    d = Relay(kind)
    for ev in events:
        if ev[0] in ('level', 'gate'):
            d.receive(ev)
        else:
            assert ev in set(d.ready())
            d.transfer(ev)
    return d


def delay_and_restore():
    # A single local delivery can be delayed without changing the sensory word.
    words = dict(forward=[*LEVELS, IN, HOP, OUT], backward=[*LEVELS, OUT, IN, HOP])
    samples = {}
    for k, word in words.items():
        for kind in KINDS:
            d = schedule(kind, word)
            e = copy.deepcopy(d)
            settle(e)
            first_settled = measurement(e)
            first_waiting = measurement(d)
            reconstructed = late(d.gates, d.source, 2)
            assert first_waiting['report'] == 'waiting'
            assert reconstructed == (0, 1, 'above')
            settle(d)
            second = measurement(d)
            assert second == first_settled
            success = kind != 'opening' or k == 'forward'
            assert second['report'] == ('above' if success else 'waiting')
            samples[k + '_' + kind] = dict(events=word, first_before=first_waiting,
                                           twin_first_after=first_settled, later=second,
                                           late_scan_at_first=reconstructed)
    for kind in KINDS:
        word = [*LEVELS, IN, OUT, HOP]
        d = schedule(kind, word)
        settle(d)
        m = measurement(d)
        assert m['report'] == ('waiting' if kind == 'opening' else 'above')
        samples['first_hop_late_' + kind] = dict(events=word, after=m)
    return samples


def cuts():
    out = {}
    for kind in ('carry', 'permission'):
        d = schedule(kind, [*LEVELS, IN, OUT])
        cases = {}
        for when in ('before', 'after'):
            e = copy.deepcopy(d)
            if when == 'after':
                settle(e)
            e.gates.remove(IN[1:])  # Force same gate closed, report held fixed.
            settle(e)
            cut = measurement(e)
            new = late(e.gates, e.source, 2)
            assert new == (None, None, 'waiting')
            assert cut['report'] == ('above' if when == 'after' else 'waiting')
            e.gates.add(IN[1:])
            settle(e)
            restored = measurement(e)
            assert restored['report'] == 'above'
            end = e.cells.pop((0, 1))
            held_out = measurement(e)
            assert held_out['report'] == 'waiting'
            e.cells[0, 1] = end
            assert restored == measurement(e)
            cases[when] = dict(cut=cut, late=new, restored=restored,
                               end_removed_at_use=held_out, end_restored=measurement(e))
        out[kind] = cases
    return out


def what_travels():
    out = []
    for kind in ('carry', 'permission'):
        d = schedule(kind, [*LEVELS, IN, HOP])
        d.gates.remove(IN[1:])
        # Only the carry device has a number at M. Occupancy is kept in both.
        for value_at_middle, source in [(1, 1), (3, 1), (1, 3), (3, 3), (1, 1)]:
            e = copy.deepcopy(d)
            if kind == 'carry':
                e.cells[0, 2] = value_at_middle
            else:
                assert e.cells[0, 2] == 'on'
            e.cells[0, 0] = source
            assert not list(e.ready())
            e.receive(OUT)
            sent, stored = e.transfer(LAST)
            actual = measurement(e)
            expected = value_at_middle if kind == 'carry' else source
            assert stored == actual['amount'] == expected
            assert actual['report'] == ('above' if expected == 1 else 'below')
            out.append(dict(kind=kind, set_middle_if_numeric=value_at_middle,
                            source_level=source, sent=sent, end_write=stored, use=actual))
    return out


def reverse_effect():
    # Local assignments to one occupied comparator input and one report.
    result = []
    for terminal, x in itertools.product((0, 1), (1, 2, 3)):
        d = Relay()
        answers = []
        for v in (1, 3):
            d.cells[terminal, 1 - terminal] = v
            natural = measurement(d, x)
            assert natural['amount'] == v
            edits = {}
            for forced in SIGNS:
                m = measurement(d, x, forced)
                assert m['report'] == forced and m['amount'] == v
                edits[forced] = d.cells[terminal, 1 - terminal]
            assert set(edits.values()) == {v}
            answers.append(dict(natural=natural, retained_under_report_edits=edits))
        assert answers[0]['natural']['report'] != answers[1]['natural']['report']
        result.append(dict(line=terminal, strength=x, cases=answers))
    return result


def every_prefix(edges):
    # Branch on every next input or enabled transfer. All events take separate steps.
    counts = Counter()
    reached = Counter()
    first_difference = []

    def visit(d, p, todo, history):
        current = d.sample(2)
        assert current == p.sample(2)
        assert set(d.cells) == set(p.cells)
        assert d.gates == p.gates and d.source == p.source
        now = late(d.gates, d.source, 2)
        reached[current[2]] += 1
        counts['prefixes'] += 1
        moves = tuple(d.ready())
        assert moves == tuple(p.ready())
        if not moves:
            assert current == now
            counts['quiescent'] += 1
            if not todo:
                counts['completed_orders'] += 1
        if current != now:
            counts['differ_from_late'] += 1
            if not first_difference:
                first_difference.append(dict(events=history, relay=current, late=now))
        for i, event in enumerate(todo):
            left, right = copy.deepcopy(d), copy.deepcopy(p)
            for device in (left, right):
                device.receive(event)
            visit(left, right, todo[:i] + todo[i+1:], history + [event])
        for event in moves:
            left, right = copy.deepcopy(d), copy.deepcopy(p)
            carried, placed = left.transfer(event)
            sent, stored = right.transfer(event)
            assert sent == 'on' and carried == placed
            assert stored == (placed if event[2] == 1 - event[0] else 'on')
            visit(left, right, todo, history + [event])

    visit(Relay(), Relay('permission'), LEVELS + edges, [])
    return dict(gates=edges, totals=dict(counts), answers=dict(reached), witness=first_difference)


def main():
    sweeps = []
    for a, b in itertools.product((IN, ('gate', 2, 0)), (OUT, ('gate', 1, 2))):
        sweeps.append(every_prefix((a, b)))
    print(json.dumps(dict(contrast_sha256=SHA, labels={
        'level': 'level, origin, amount', 'gate': 'gate, tail, head',
        'internal_transfer': 'origin, tail, head', '0': 'Left', '1': 'Right', '2': 'Middle',
        'answer': 'origin track, amount, sign',
        'counts': 'Each branch prefix counted once, including empty per orientation. No merging.'
    }, inputs=LEVELS, first_uses=delay_and_restore(), cuts=cuts(), substitutions=what_travels(),
       local_interventions=reverse_effect(), prefixes=sweeps), sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

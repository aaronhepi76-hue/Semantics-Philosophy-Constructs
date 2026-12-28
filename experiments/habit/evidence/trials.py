"""Examiners' controls for the existing short body. Nothing here is given to the learner."""
from collections import Counter
from itertools import product
from pathlib import Path
import csv
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from body import SETUPS, VALUES, L, operate
from states import fields


def digits(bits):
    return ''.join('?' if b is None else str(b) for b in bits)


def output(rows):
    rows = list(rows)
    w = csv.DictWriter(sys.stdout, list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)


def swap_at(setup, changes):
    altered = list(setup)
    for i, value in changes:
        altered[i] = value
    return tuple(altered)


def check_body():
    """One independently executed schedule per external setting and pair of values."""
    rows = []
    for bits in VALUES:
        def save(t, worker, bank, snapshots):
            if t in (38, 42, 43, 48):
                snapshots[t] = fields(worker), fields(bank)
        cases = {k: operate(k, bits, inspect=save) for k in SETUPS}
        for k, a in cases.items():
            u, g, v, h, m = k
            marks = tuple(a.probe.slots)
            assert marks == (u, 1-g, v, 1-h, 1-m)
            assert [a.events[t]['request'] for t in (28, 37, 43)] == [L, L, L]
            assert a.sources[28] == (28 if u else 25) and a.sources[37] == (37 if v else 34)
            assert [a.events[t]['heard'] for t in (28, 37, 43)] == [*bits, 0]
            assert all(dict(a.events[t]['sampled']).get(L) == b
                       for t, b in zip((25, 34), bits, strict=True))
            assert [a.strengths[t] for t in (20, 24)] == [1, 1]
            times = (29, 38, 44)
            growth = tuple(a.strengths[t] - a.strengths[t - 1] for t in times)
            # Examiner's proposed law. No part of the observer imports this.
            assert growth == ((1-u)*(1-g), (1-v)*(1-h), 1-m)
            assert a.strengths[49] == 1 + sum(growth)
            assert a.terms[49] == [0, 0, 0, 0, a.strengths[49], 0, 0, 0, 0]
            assert a.motion == int(a.strengths[49] >= 3)
            assert a.events[49]['request'] is None
            assert a.events[52]['heard'] == (1 if a.motion else None)
            for f1, f2 in product((0,1), repeat=2):
                b = cases[f1, g, f2, h, m]
                assert a.ordinary() == b.ordinary()
            if (u, v) == (0, 1) and g == h:
                b = cases[1, g, 0, h, m]
                assert a.snapshots[42] != b.snapshots[42]
                assert a.snapshots[43] == b.snapshots[43]
                assert a.snapshots[48] == b.snapshots[48]
            alternatives = {}
            for label,changes,block in (
                    ('first', ((0, 1),), (29,)), ('second', ((2, 1),), (38,)),
                    ('both', ((0, 1), (2, 1)), (29, 38))):
                changed = cases[swap_at(k, changes)]
                cut = operate(k, bits, cut=block)
                assert cut.ordinary() == a.ordinary()
                assert cut.motion == changed.motion
                assert cut.strengths[49] == changed.strengths[49]
                alternatives[label] = changed.motion
            rows.append(dict(values=digits(bits), setting=digits(k), indications=digits(marks),
                             source1=a.sources[28], source2=a.sources[37],
                             increments=digits(growth), strength=a.strengths[49], moved=a.motion,
                             fresh_first=alternatives['first'], fresh_second=alternatives['second'],
                             fresh_both=alternatives['both'], last_change_absent=cases[u,g,v,h,1].motion,
                             last_change_present=cases[u,g,v,h,0].motion))
    return rows


def original(archive):
    # The older optional loader accepts only the previously inspected study.
    sibling = Path(__file__).resolve().parents[2] / 'sampling' / 'evidence'
    sys.path.insert(0, str(sibling))
    from original import load
    from body import display
    from reconstruct import PLACES
    receiver = load(archive)
    tested = 0
    equal = 0
    for bits in VALUES:
        memo = {}
        for k in SETUPS:
            c = operate(k, bits)
            actual = receiver((240, 172, 204, 204, 204, 0, 0, 0, 0, 255),
                              width=6, route='sample', life=6)
            states = {}
            for t, ((job, frame), expected) in enumerate(zip(display(k, bits), c.events, strict=True)):
                actual.act(None if job is None else (job, 1))
                reply = actual.contact(tuple(frame.get(i) for i in PLACES))
                assert json.loads(json.dumps(reply)) == expected
                assert actual.motor.cells[4].weights[L][3] == c.strengths[t]
                if t in (42, 43, 48):
                    states[t] = fields(actual, ordered=True)
                tested += 1
            u, g, v, h, m = k
            if (u,v) == (0,1) and g == h:
                memo[g,m] = states
            if (u,v) == (1,0) and g == h:
                assert memo[g,m][42] != states[42]
                assert memo[g,m][43] == states[43] and memo[g,m][48] == states[48]
                equal += 1
    assert tested == 7168 and equal == 16
    return dict(original_histories=tested//56, original_steps=tested, mixed_pairs=equal)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    if len(sys.argv) == 1:
        output(check_body())
    elif len(sys.argv) == 2:
        print(json.dumps(original(sys.argv[1]), indent=2))
    else:
        sys.exit('python3 -ISB trials.py [path/to/What-did-Ada-keep.zip]')

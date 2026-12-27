"""When is an earlier difference still available? New controls after the state check."""
import csv
import json
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import L, PLACES, run, schedule
from states import fields
from boundaries import ordinary, forecast

PASTS = {'A': (9, 9), 'B': (9, 10), 'C': (10, 9), 'D': (10, 10)}
OBSERVE = (42, 43, 48, 55)
# G at 42, sample lifetime, withhold the usual zero at 43
SETTINGS = ((1, 6, False), (0, 6, False), (1, 6, True), (1, 7, False), (1, 7, True))


def show(x):
    return 'none' if x is None else x


def replay(bits, dups, gate, life, omit, original):
    """Keep separate records of the state of each implementation, excluding the examiner."""
    ours, theirs = {}, {}

    def save(t, worker, bank):
        if t in OBSERVE:
            ours[t] = fields(worker), fields(bank)

    case = list(run(readings=bits, duplicates=dups, gate=gate, lifetime=life,
                    omit43=omit, inspect=save))
    if original is not None:
        receiver = original((240, 172, 204, 204, 204, 0, 0, 0, 0, 255),
                            width=6, route='sample', life=life)
        stream = schedule('short', bits, dups, 1, gate=gate, omit43=omit)
        for t, ((job, display), expected) in enumerate(zip(stream, case, strict=True)):
            receiver.act(None if job is None else (job, 1))
            reply = receiver.contact(tuple(display.get(pos) for pos in PLACES))
            assert json.loads(json.dumps(reply)) == expected['activity']
            assert receiver.q == expected['q']
            assert receiver.bits == [None if c == '.' else int(c) for c in expected['stored']]
            if t in OBSERVE:
                theirs[t] = fields(receiver.b, ordered=True), fields(receiver, ordered=True)
    return case, (ours, theirs) if original is not None else (ours,)


def run_checks(original=None):
    for bits in product((0, 1), repeat=2):
        baseline = list(run(readings=bits))
        for gate, life, omit in SETTINGS:
            cases, states = {}, {}
            for key, dups in PASTS.items():
                case, saved = replay(bits, dups, gate, life, omit, original)
                cases[key], states[key] = case, saved
                assert len(case) == 56
                assert [case[t]['source'] for t in (28, 37)] == [
                    25 if dups[0] == 9 else 28, 34 if dups[1] == 9 else 37]
                assert [case[t]['activity']['heard'] for t in (28, 37)] == list(bits)
                stop = 43 if gate == 1 else 42
                assert ordinary(case, stop) == ordinary(baseline, stop)
                assert case[43]['activity']['request'] == L
                assert case[42]['input'][0] == str(gate)
                assert case[43]['input'][L] == ('.' if omit else '0')
                assert [i for i, r in enumerate(case) if r['input'] != baseline[i]['input']] == (
                    ([27, 28] if dups[0] == 10 else []) + ([36, 37] if dups[1] == 10 else [])
                    + ([42] if gate == 0 else []) + ([43] if omit else []))
            shared = {k: ordinary(c, 43) for k, c in cases.items()}
            assert all(v == shared['A'] for v in shared.values())
            early_visible = (life == 7 and omit)
            for group in zip(*[states[key] for key in 'ABCD'], strict=True):
                a, b, c, d = group
                assert b[42] != c[42] and b[42][0] == c[42][0]
                for t in (43, 48, 55):
                    assert (b[t] != c[t]) == early_visible
                    assert (b[t][0] != c[t][0]) == early_visible
                assert b[48] != d[48] and b[48] != a[48]
            if not omit and life == 6:
                assert all(ordinary(c, 49) == ordinary(cases['A'], 49) for c in cases.values())
                assert all(c[43]['activity']['rails'] == [1, 1] for c in cases.values())
                assert all(c[44]['activity']['rails'] == [1, gate] for c in cases.values())
                assert all(c[44]['link'] - c[43]['link'] == 1 - gate for c in cases.values())
                assert [c[49]['activity']['force'][L] for c in cases.values()] == [
                    4 - gate, 3 - gate, 3 - gate, 2 - gate]
                assert all(c[49]['activity']['force'][L] == c[49]['link'] for c in cases.values())
                assert all((L in c[49]['activity']['strokes']) == (c[49]['link'] >= 3)
                           for c in cases.values())
                assert [forecast(c) for c in cases.values()] == (
                    [1, None, None, None] if gate else [1, 1, 1, None])
            for key, case in cases.items():
                expected_source = 43 if not omit else 37 if early_visible and key in 'BD' else None
                assert case[43]['source'] == expected_source
                assert case[43]['activity']['heard'] == {43: 0, 37: bits[1], None: None}[expected_source]
                yield dict(first=bits[0], second=bits[1], G42=gate, lifetime=life,
                           L43='absent' if omit else '0', history=key,
                           source28=case[28]['source'], source37=case[37]['source'],
                           reply43=show(case[43]['activity']['heard']), source43=show(case[43]['source']),
                           BC_equal_after_43=states['B'][0][43] == states['C'][0][43],
                           BC_equal_after_55=states['B'][0][55] == states['C'][0][55],
                           link_after_43=case[43]['link'], link_after_44=case[44]['link'],
                           force49=case[49]['activity']['force'][L],
                           moved49=L in case[49]['activity']['strokes'],
                           reply52=show(case[52]['activity']['heard']),
                           forecast='open' if forecast(case) is None else forecast(case))


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Assertions must be enabled.')
    rows = list(run_checks())
    assert len(rows) == 80
    writer = csv.DictWriter(sys.stdout, rows[0].keys(), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

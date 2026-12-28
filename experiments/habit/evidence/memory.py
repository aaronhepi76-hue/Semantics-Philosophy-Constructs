"""Constructed monitors for an added point of access.

Only the tests at the end of each routine have the full external sequence.
Dots are observed blank displays. A question mark denotes an inaccessible step.
"""
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from current import tested_external
from pause import OFFERS, written
from trials import output

BITS = (0, 1)
MISSING = '?'


def age_update(pair, mark, span):
    # None = never recorded. Zero = it occurred, date lost. One = just now.
    return tuple(1 if j == mark and span else 0 if j == mark else
                 a + 1 if a and a < span else 0 if a is not None else None
                 for j, a in enumerate(pair))


def age_read(pair, b):
    possible = [j for j in BITS if pair[j] is not None]
    unbroken = int(1-b not in possible)
    if not possible:
        return 1, unbroken
    if len(possible) == 1:
        return int(possible[0] == b), unbroken
    dated = [j for j in BITS if pair[j]]
    if dated:
        latest = min(dated, key=lambda j: pair[j])
        return int(latest == b), unbroken
    return None, unbroken


def age_record(gap, span):
    record = (None, None)
    for v in gap:
        record = age_update(record, v, span)
    return record


def ages():
    for n in range(7):
        for b in BITS:
            for span in range(n+1):
                by_record = defaultdict(list)
                for gap in product(OFFERS, repeat=n):
                    receipt = age_record(gap, span)
                    replies = age_read(receipt, b)
                    by_record[receipt].append((gap, replies, tested_external(b, gap)))
                uncertain = 0
                for rows in by_record.values():
                    possible = list(zip(*(truth for _,_,truth in rows)))
                    determinate = tuple(v[0] if len(set(v)) == 1 else None for v in possible)
                    assert all(answers == determinate for _,answers,_ in rows)
                    assert determinate[1] is not None
                    if determinate[0] is None:
                        uncertain += len(rows)
                assert uncertain == 3**(n-span) - 2 * 2**(n-span) + 1
                if n-span >= 2:
                    a, c = [(v, 1-v) + (None,)*(n-2) for v in BITS]
                    assert age_record(a, span) == age_record(c, span)
                    assert tested_external(b,a)[0] != tested_external(b,c)[0]
                yield dict(length=n, original=b, dated_positions=span, histories=3**n,
                           records=len(by_record), latest_open=uncertain, unbroken_open=0)


def later(state, mark):
    """Without b. Retain the last mark and whether both marks have passed."""
    if mark is None:
        return state
    last, both = state
    return mark, both or (last is not None and mark != last)


def decode_later(state, b):
    last, both = state
    return int(last in (None, b)), int(not both and last in (None, b))


def throughout(state, mark, b):
    """With b continuously available. 0 unchanged, 1 different, 2 returned."""
    if mark is None:
        return state
    if mark != b:
        return 1
    return 0 if state == 0 else 2


def decode_throughout(state):
    return int(state != 1), int(state == 0)


def compute(gap, b):
    # These are separate constructions. The first is never passed b in the gap.
    delayed = (None, False)
    direct = 0
    for offer in gap:
        delayed = later(delayed, offer)
        direct = throughout(direct, offer, b)
    return delayed, direct


def signatures():
    for n in range(7):
        table = {}
        for gap in product(OFFERS, repeat=n):
            records = [compute(gap, b) for b in BITS]
            predictions = [(decode_later(late,b), decode_throughout(early))
                           for b,(late,early) in enumerate(records)]
            actual = [tested_external(b,gap) for b in BITS]
            assert all(p == (a,a) for p,a in zip(predictions, actual, strict=True))
            assert records[0][0] == records[1][0]
            table[gap] = records, actual
        for when, possible in [('later', (0,1)), ('during_0', (0,)), ('during_1', (1,))]:
            for kind, indices in [('latest', (0,)), ('unbroken', (1,)), ('both', (0,1))]:
                # Each different answer vector needs a different record.
                # b is fixed for each of the two 'during' comparisons.
                vectors = {}
                states = set()
                for gap, (records, truth) in table.items():
                    vector = tuple(truth[b][k] for b in possible for k in indices)
                    if len(possible) == 2:
                        last, mixed = records[0][0]
                        state = (last,mixed) if kind == 'both' else last if kind == 'latest' else (
                            'mixed' if mixed else last)
                    else:
                        direct = records[possible[0]][1]
                        state = direct if kind == 'both' else decode_throughout(direct)[indices[0]]
                    states.add(state)
                    known, _ = vectors.setdefault(vector, (state,written(gap)))
                    assert state == known
                assert len(vectors) == len(states)
                witness = ' '.join(gap or 'empty' for _,gap in vectors.values())
                yield dict(length=n, available=when, question=kind,
                           histories=len(table), necessary=len(vectors),
                           constructed=len(states), witnesses=witness)


def missed(gap, b):
    """Use a set of records when the occurrence is accessible but its contents are not."""
    records = {0}
    for v in gap:
        seen = OFFERS if v == MISSING else (v,)
        records = {throughout(r, x, b) for r in records for x in seen}
    return {decode_throughout(r) for r in records}


def answer(options, index):
    choices = {result[index] for result in options}
    return choices.pop() if len(choices) == 1 else 'open'


def absences():
    for b in BITS:
        for at in range(4):
            for others in product(OFFERS, repeat=3):
                partial = (*others[:at], MISSING, *others[at:])
                possible = missed(partial, b)
                blank = missed(tuple(None if v == MISSING else v for v in partial), b)
                check = {tested_external(b, (*others[:at], value, *others[at:])) for value in OFFERS}
                assert check == possible and len(blank) == 1
                label = written(others)
                yield dict(original=b, visible=label[:at] + '?' + label[at:],
                           latest=answer(possible,0), unbroken=answer(possible,1),
                           if_blank_latest=answer(blank,0), if_blank_unbroken=answer(blank,1),
                           possibilities=' '.join(written(p) for p in sorted(possible)))
        assert missed(('?',)*4, b) == {(1,1), (1,0), (0,0)}


def evidence():
    """For the four-step reader, expose the constructed answer before the check."""
    for b,gap in product(BITS, product(OFFERS, repeat=4)):
        late, direct = compute(gap, b)
        results = decode_later(late,b)
        assert results == decode_throughout(direct)
        answers = [age_read(age_record(gap, r),b) for r in range(5)]
        assert results == tested_external(b,gap) == answers[3] == answers[4]
        assert all(alw == results[1] and now in (results[0],None) for now, alw in answers)
        yield dict(original=b, gap=written(gap), retained_latest=late[0], mixed=int(late[1]),
                   with_prior=direct, latest=results[0], unbroken=results[1],
                   **{'age_' + str(r):'open' if x[0] is None else x[0] for r,x in enumerate(answers)})


if __name__ == '__main__':
    options = {'ages':ages, 'bounds':signatures, 'missed':absences, 'answers':evidence}
    if len(sys.argv) != 2 or sys.argv[1] not in options or not __debug__:
        sys.exit('python3 -ISB memory.py ages|bounds|missed|answers')
    output(options[sys.argv[1]]())

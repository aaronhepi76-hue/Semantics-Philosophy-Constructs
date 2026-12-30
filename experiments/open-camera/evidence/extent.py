"""Single-contact memory, simultaneous dark sites and the finite line.

Predictions and conditions in agenda/camera-edges at 65dab2e, fd73623 and
543003d. None of the later sample values enters prepare(). The receiver
declares possible mark locations under each surviving motion case. Compare
all outputs for m=1,k=2 against independently enumerated scenes. For
d=1,2,3 compare all dark masks on the line to another direct enumeration.
Other sizes test the algebraic predictions, not a complete enumeration.
"""
import json
import sys
from itertools import combinations, product
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from camera import S, R, J, frame, prepare, rectangle


def powers(items, largest):
    return (frozenset(chosen) for size in range(largest+1)
            for chosen in combinations(sorted(items), size))


def settings(m, k):
    assert m >= 1 and k >= 2
    offsets = [0, 1] if k == 2 else list(range(k-2, -2, -1))
    field = rectangle(0, 1, min(offsets), m + max(offsets))
    steps = [(1, b) for b in offsets]
    cases = [(S, *steps[:-1]), (S, *steps[1:])]
    return field, cases


def rows(m, k, word, count, merged=False):
    field, cases = settings(m, k)
    readings = {}
    for i in range(count, 1, -1):
        readings.update(frame(-i, field, field))
    absent = {(0, i) for i in range(m) if not word >> i & 1}
    readings.update(frame(-1, field, field - absent))
    if merged:
        cases = [set().union(*cases)]
    return prepare(readings, field, 0, (-1, (0, m)), cases)


def single_members():
    expected = json.loads((HERE / "rows_reference.json").read_text())["maps"]
    checked = 0
    for depth, word in product((1, 2), (0, 1)):
        prepared = rows(1, 2, word, depth)
        assert len(prepared.cases) == 2
        def code(result, v):
            hits = result.send(True)
            return int((0, 1) in hits) + (2 if v == R else 4)*int((1, 1+v[1]) in hits)
        # Work from the unchanged case record, no past observation inputs.
        for case in prepared.cases:
            v = R if R in case.allowed else J
            name = "SR" if v == R else "SJ"
            machine = type(prepared)(prepared.field, (case,), False)
            contacts = []
            for index in range(3**6):
                trit = {p: (index // 3**(2*p[1]+p[0])) % 3 for p in prepared.field}
                light = {p for p in trit if trit[p] == 2}
                dark = {p for p in trit if trit[p] == 1}
                result = machine.contact(light, dark)
                digit = code(result, v)
                assert (digit > 0) == bool(result.surviving)
                contacts.append(str(digit))
                checked += 1
            assert "".join(contacts) == expected[f"{depth}-{word}-{name}"]
    return checked


def unrelated():
    results = []
    for word in range(4):
        rec = rows(2, 2, word, 1)
        left = rec.contact(dark={(0, 0), (0, 1)})
        diag = rec.contact(dark={(0, 0), (1, 1)})
        assert len(left.surviving) == 2
        assert ((1, 3) in diag.send(0)) == (not (word & 1))
        results.append(dict(word=word, left_twice=sorted(left.send(0)),
                            diagonal=sorted(diag.send(0))))
    # An extra singleton case is a different preparation.
    field, _ = settings(1, 2)
    for word in range(2):
        visible = field if word else field - {(0, 0)}
        isolated = prepare(frame(-1, field, visible), field, 0, (-1, (0, 1)), [(R,)])
        assert ((1, 0) in isolated.cases[0].possible) == bool(word)
    return results


def multiple(m, k, count):
    field, cases = settings(m, k)
    dest = (1, m+cases[0][1][1])
    smaller = tuple(powers(field, k-1))
    distinct = set()
    tests = 0
    words = 1 << m
    earlier = None
    sequence = []
    for word in range(words):
        rec = rows(m, k, word, count)
        assert len(rec.cases) == 2
        union = rows(m, k, word, count, merged=True)
        isolated = tuple(c.isolated() for c in rec.cases)
        if earlier is None:
            earlier = isolated
        assert isolated == earlier
        assert all(c.possible == field and not c.forced for c in rec.cases)
        distinct.add(rec)
        if not word:
            base = [rec.contact(dark=d) for d in smaller]
        for d, expected in zip(smaller, base):
            assert rec.contact(dark=d) == rec.contact(light=field-d, dark=d) == expected
            assert len(expected.surviving) == 2
        reconstructed = 0
        for i in range(m):
            dark = {(x, i+y) for x, y in cases[0]}
            assert len(dark) == k and dest not in dark
            result = rec.contact(dark=dark)
            assert result == rec.contact(light=field-dark, dark=dark)
            assert (0, m) in result.send(42) and frozenset(cases[1]) in result.surviving
            assert dest in union.contact(dark=dark).send(42)
            if dest not in result.send(42):
                reconstructed |= 1 << i
            if m == 1 and count == 1:
                sequence.append(dict(word=word, dark=sorted(dark), tracked=dest,
                                     reached=sorted(result.send(42))))
            tests += 1
        assert reconstructed == word
    assert len(distinct) == words
    return dict(m=m, k=k, past=count, preparations=words, isolated_preparations=1,
                smaller_tests_each_with_and_without_all_remaining_positives=words*len(smaller),
                challenges=tests, examples=sequence)


def joint():
    results = []
    for m, positions in ((1, (0, 1, 3)), (2, (0, 1, 2, 5)), (1, (0, 1, 2, 5))):
        checked = rows(m, 2, (1 << m)-1, 1)
        dark = {(i % 2, i//2) for i in positions}
        assert not checked.contact(dark=dark).surviving
        assert all(checked.contact(dark=d).surviving for d in powers(dark, len(dark)-1))
        results.append(dict(m=m, minimal_set=sorted(dark), checked_subsets=2**len(dark)))
    return results


def line():
    expected = json.loads((HERE / "line_reference.json").read_text())["maps"]
    checked = 0
    rows = []
    for d in (*range(1, 17), 24, 50):
        field = rectangle(-2*d, d+2, 0, 0)
        span = rectangle(-d, d+1, 0, 0)
        forced = rectangle(1-d, -1, 0, 0) | rectangle(2, d, 0, 0)
        records = []
        for hole in (0, 1):
            readings = {}
            for k in range(1, d+1):
                bright = rectangle(1-d-k, d, 0, 0)
                if hole and k == 1:
                    bright -= {(0, 0)}
                readings.update(frame(-k, field, bright))
            machine = prepare(readings, field, 0, (-1, (1, 0)), [(S, R)],
                              contained=(field, -d, 0))
            assert len(machine.cases) == 1
            case = machine.cases[0]
            assert case.possible == span
            assert case.forced == forced
            assert case.mark_paths == {(S, (1, 0)), (R, (2, 0))}
            records.append(case)
            zeros = {(0, 0), (1, 0)}
            result = machine.contact(dark=zeros)
            assert bool(result.surviving) == bool(hole)
            assert set(result.send(1)) == ({(2, 0)} if hole else set())
            if d <= 3:
                output = []
                for mask in range(1 << len(span)):
                    dark = {(p, 0) for p, _ in span if (mask >> (p+d)) & 1}
                    test = machine.contact(dark=dark)
                    val = sum(1 << (p-1) for p, y in test.send(1))
                    assert bool(val) == bool(test.surviving)
                    output.append(str(val))
                assert "".join(output) == expected[f"{d}-{hole}"]
                checked += len(output)
        assert records[0].isolated() == records[1].isolated()
        extra = (records[0].needs ^ records[1].needs)
        assert extra == {frozenset(zeros)}
        rows.append(dict(d=d, forced=len(forced), possible=len(span),
                         minimal_pairs_full=sum(len(s) == 2 for s in records[0].needs),
                         minimal_pairs_hole=sum(len(s) == 2 for s in records[1].needs)))
    return dict(maps_checked=checked, rows=rows)


if __name__ == "__main__":
    tests = [(1, k, 1) for k in range(2, 6)] + [
        (1, 2, 2), (1, 2, 101), (2, 3, 7), (4, 4, 3), (8, 2, 5), (5, 3, 10)]
    print(json.dumps(dict(maps_checked=single_members(), row_checks=[multiple(*t) for t in tests],
                          line=line(), across=joint(), unrelated=unrelated()), sort_keys=True, indent=2))

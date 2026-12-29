"""Check actual uses. Only the examiner sees raw receipts after filing."""
from collections import Counter
from itertools import product, permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from before import file_earlier
from after import Arithmetic, Recipient
import outside


MORE = (2, 3, 4)
FEWER = (0, 1, 2)
FIRST = 'Dax has one more than Bim'
SECOND = 'Bim has one more than Ker'
NAMES = ('Dax', 'Bim', 'Ker')
B = ((0, 1), (0, 1), (1, 2))
C = ((0, 1), (0, 1), (2, 3))
CHAIN = ((0, 1, MORE), (1, 2, MORE))


def present(ada, phrase, point=None):
    for token in phrase.split():
        ada.feed(token)
    return ada.end(point)


def compare_with_outside(ada, expected, names=NAMES):
    # The unused name is absent if not yet registered. Project it away.
    present_names = tuple(n for n in names if n in ada.names)
    assert set(present_names) == set(ada.names)
    original = {p + tuple(s[names.index(n)] for n in present_names)
                for p, s in expected}
    col = [ada.joint.columns.index('name/' + n) for n in present_names]
    actual = {r[:3] + tuple(r[i] for i in col) for r in ada.rows}
    assert original == actual, (original, actual)
    for name in present_names:
        sites = {pos[names.index(name)] for placement, pos in expected}
        state, directed = present(ada, 'Look ' + name)
        if not sites:
            assert state == 'conflict' and directed is None
        elif len(sites) == 1:
            assert state == 'directed' and directed.via is ada.routes[name]
            assert directed.site == next(iter(sites))
        else:
            assert state == 'open' and directed is None


def each_filing():
    counts = Counter()
    all_reports = tuple(product(range(3), (1, 2, 3)))
    for size in range(4):
        encodings = set()
        for receipts in product(all_reports, repeat=size):
            frozen = file_earlier(receipts)
            encodings.add(frozen)
            # Exactly the same immutable filing enters both constructions.
            stages = [Recipient(frozen, Arithmetic(combined=fused)) for fused in (False, True)]
            for ada in stages:
                assert not ada.names and not ada.routes
                present(ada, FIRST)
                present(ada, SECOND)
            assert stages[0].joint == stages[1].joint
            counts['filings'] += 1
            for off in range(1 << size):
                counts['withdrawal_cases'] += 1
                assert frozen.display(off) == outside.placements(receipts, off)
                expected = outside.assignments(receipts, off, CHAIN)
                for ada in stages:
                    ada.refresh(off)
                    compare_with_outside(ada, expected)
                    assert ada.filing is frozen
                counts[stages[0].status('Dax')] += 1
            assert frozen == file_earlier(receipts)
        assert len(encodings) == 9 ** size  # This particular table is lossless here.
    return dict(counts)


def returns():
    saved = file_earlier(B)
    counts = Counter()
    for phrase in (FIRST, FIRST.replace('more', 'fewer')):
        for delivered in product(range(5), repeat=3):
            def replace(trace):
                return trace[0], delivered[trace[0]-1]
            ada = Recipient(saved, Arithmetic(return_line=replace))
            state, details = present(ada, phrase)
            assert state == 'asserted'
            for signal, value in zip(details, delivered, strict=True):
                assert signal['operand'] == value
                assert signal['tests'] == [(left, value, left == value) for left in (1, 2, 3)]
            compare_with_outside(ada, outside.assignments(B, 0, ((0, 1, delivered),)))
            counts[ada.status('Dax')] += 1
            counts['tables'] += 1
            counts['comparisons'] += sum(len(d['tests']) for d in details)
    return dict(counts)


def pointing():
    counts = Counter()
    for frozen_in in (B, C):
        frozen = file_earlier(frozen_in)
        for point in (None, 0, 1, 2):
            for start in range(8):
                for combined in (False, True):
                    ada = Recipient(frozen, Arithmetic(combined), start)
                    present(ada, FIRST)
                    if point is not None:
                        present(ada, 'Dax is here', point=point)
                    compare_with_outside(ada, outside.assignments(frozen_in, start, CHAIN[:1], point))
                    for off in range(8):
                        ada.refresh(off)
                        compare_with_outside(ada, outside.assignments(frozen_in, off, CHAIN[:1], point))
                        counts['reconsiderations'] += 1
                        counts[ada.status('Bim')] += 1
    return dict(counts)


def changes():
    seen = 0
    for layout in permutations((1, 2, 3)):
        receipts = tuple(enumerate(layout))
        filing = file_earlier(receipts)
        for names in (NAMES, ('Tov', 'Kel', 'Mina')):
            for order, word, combined in product((0, 1), ('more', 'fewer'), (False, True)):
                phrases = tuple(f'{x} has one {word} than {y}' for x, y in zip(names, names[1:]))
                ada = Recipient(filing, Arithmetic(combined))
                for phrase in (phrases if not order else phrases[::-1]):
                    present(ada, phrase)
                relation = MORE if word == 'more' else FEWER
                expected = outside.assignments(receipts, 0, ((0, 1, relation), (1, 2, relation)))
                compare_with_outside(ada, expected, names)
                assert ada.routes[names[0]].site == layout.index(3 if word == 'more' else 1)
                seen += 1
    return seen


if __name__ == '__main__':
    outside.self_check()
    print(json.dumps(dict(earlier=each_filing(), terms=returns(), pointing=pointing(),
                          changes=changes()), sort_keys=True, indent=2))

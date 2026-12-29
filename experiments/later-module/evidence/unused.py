"""Follow the failed quotation prediction. Stored alternatives and usable routes."""
from copy import deepcopy
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from after import Arithmetic, Colour, Recipient
from before import SITES, file_earlier
from every import FIRST, SECOND, B, present
from remaining import LaterDirective, Report, add_total, export, new_reader, receive, summarize
from worked import PALETTE, MONO, describe, route


def label(outcome, colours=PALETTE):
    status, act = outcome
    if act is None:
        return status
    site, result = Colour(colours).receive(act)
    return [SITES[site], result]


def quotations():
    earlier = file_earlier(B)
    cases = []
    for start in [('Quote ' + FIRST, SECOND), (FIRST, 'Quote ' + SECOND)]:
        ada = Recipient(earlier, Arithmetic())
        for phrase in start:
            present(ada, phrase)
        initial = label(present(ada, 'Look Dax'))
        answers = []
        for phrase in (FIRST, SECOND):
            branch = deepcopy(ada)
            present(branch, phrase)
            answers.append(label(present(branch, 'Look Dax')))
        cases.append(dict(initial=initial, following=answers))
    assert cases == [
        {'initial': 'unknown', 'following': [['right', 'gold'], 'unknown']},
        {'initial': 'open', 'following': ['open', ['right', 'gold']]}]
    return cases


def prepared():
    original = Recipient(file_earlier(B), Arithmetic())
    present(original, SECOND)
    present(original, 'Bim is here', point=1)
    old = describe(original)
    earlier = label(present(original, 'Look Dax'))
    assert earlier == 'unknown'
    claims = []
    for other in ('Ker', 'Bim'):
        trial = deepcopy(original)
        assert present(trial, 'Dax has one more than ' + other)[0] == 'asserted'
        claims.append(label(present(trial, 'Look Dax')))
    assert claims == ['conflict', ['right', 'gold']]
    union = label(LaterDirective(original).hear(('Look', 'Dax')))
    assert describe(original) == old
    previous = {name: route(original, name) for name in ('Bim', 'Ker')}
    opened = label(LaterDirective(original, via_existing=True).hear(('Look', 'Dax')))
    assert previous == {name: route(original, name) for name in ('Bim', 'Ker')}
    assert union == opened == ['right', 'gold']
    return dict(earlier=old, look=earlier, claims_ker_then_bim_on_copies=claims,
                reader=union, access=opened, following=describe(original))


def totals():
    earlier = file_earlier(B)
    examples = {}
    signatures = set()
    for number, expected in [('three', 2), ('four', 1), ('five', 0)]:
        ada = Recipient(earlier, Arithmetic())
        add_total(ada, ('Bim', 'and', 'Ker', 'total', number))
        assert len(ada.rows) == 2 and not ada.routes
        signatures.add((ada.names, tuple(ada.routes), ada.filing))
        report = export(ada)
        old = describe(ada)
        assert label(present(ada, 'Look Dax')) == 'unknown'
        direct = label(new_reader('Dax', report))
        assert direct == [SITES[expected], PALETTE[expected]]
        assert direct == label(new_reader('Vel', report))
        assert label(new_reader('Dax', report, fresh=False)) == 'open'
        assert label(new_reader('Dax', None)) == 'missing'
        no_rule = Recipient(earlier, Arithmetic())
        assert label(new_reader('Dax', export(no_rule))) == 'open'
        conflict = deepcopy(ada)
        add_total(conflict, ('Bim', 'and', 'Ker', 'total', 'four' if expected != 1 else 'three'))
        assert label(new_reader('Dax', export(conflict))) == 'conflict'
        # Suspend a real old restriction after forming the same name relation.
        ada.refresh(4)
        without_last = label(new_reader('Dax', export(ada)))
        assert without_last == (direct if number == 'five' else 'open')
        ada.refresh(7)
        assert label(new_reader('Dax', export(ada))) == 'open'
        ada.refresh(0)
        assert export(ada) == report
        # Re-read the very same report after an isolated alteration to the delivery.
        changed = Report(report.count, report.valid, frozenset((1, 2)))
        edit = lambda report: changed
        action = label(LaterDirective(ada, delivery=edit).hear(('Look', 'Dax')))
        assert action == ['left', 'blue']
        grey = [label(new_reader('Dax', r), MONO) for r in (report, changed, report)]
        assert grey == [[SITES[expected], 'grey'], ['left', 'grey'], [SITES[expected], 'grey']]
        assert direct == label(new_reader('Dax', report)) and describe(ada) == old
        # The activated original operation has no input for a delivered union.
        old_operation = label(LaterDirective(ada, via_existing=True,
                                             delivery=edit).hear(('Look', 'Dax')))
        assert old_operation == direct
        examples[number] = dict(earlier=old, occupied=sorted(report.occupied),
                                reader=direct, edited_delivery=action, grey=grey,
                                third_receipt_suspended=without_last,
                                access=old_operation, following=describe(ada))
    assert len(signatures) == 1
    return examples


def families():
    results = {}
    for n in range(1, 5):
        rows = tuple(permutations(range(n), n-1))
        if n < 4:
            groups = [group for size in range(len(rows)+1)
                      for group in combinations(rows, size)]
        else:
            groups = [()] + [(r,) for r in rows] + list(combinations(rows, 2))
            groups.append(tuple(permutations(range(3))))
        counts = {'directed': 0, 'open': 0, 'conflict': 0}
        for group in groups:
            # Enumerate complete names-to-site permutations directly.
            possible = {r[-1] for r in permutations(range(n)) if r[:-1] in group}
            answer = ('directed', next(iter(possible))) if len(possible) == 1 else (
                'open' if possible else 'conflict', None)
            report = summarize(n-1, group)
            assert receive(report, n) == answer, (n, group, possible, report)
            if group:
                assert receive(report, n, fresh=False) == (
                    ('directed', 0) if n == 1 else ('open', None))
            counts[answer[0]] += 1
        results[n] = counts
    assert summarize(0, ((),)).occupied == summarize(0, ()).occupied
    return results


if __name__ == '__main__':
    print(json.dumps(dict(quotations=quotations(), prior_access=prepared(),
                          totals=totals(), families=families()), indent=2, sort_keys=True))

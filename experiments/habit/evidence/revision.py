"""Can a later conflict decide the fate of an earlier inference?

An added retrospective process. It receives the previous two accounts, the
complete occasions at the boundaries and a retained middle report. It is
supplied permission for at most one switch, with no indication of its date.
"""
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from experiment import FURTHER, history, reflect, altered
from body import operate, SETUPS
from enquiry import QUESTIONS, show, inspect
from observer import Practice, Enquiry
from trials import output, digits

ASK = ('first_new', 'fresh_first')


def reconsider(retained, first, last):
    """Which of the supplied accounts could hold in the middle?"""
    at_start = retained.given(*first)
    at_end = retained.given(*last)
    options = set()
    for left, middle, right in product(at_start.accounts, retained.accounts, at_end.accounts):
        if int(left != middle) + int(middle != right) <= 1:
            options.add(middle)
    return Practice(tuple(a for a in retained.accounts if a in options))


def evidence(version):
    receipt = operate(reflect(FURTHER,version), (0,0), reversed_wires=version).probe
    return tuple(receipt.slots),receipt.act


def compare(a,b):
    if not b:
        return 'conflict'
    if len(a) == 1 and len(b) == 2:
        return 'withdrawn'
    if len(a) == 1 and a == b:
        return 'stood'
    if len(a) == 1 and a != b:
        return 'reversed'
    if len(b) == 1:
        return 'resolved'
    return 'open'


def audit(earlier_wire):
    first = evidence(earlier_wire)
    new = evidence(not earlier_wire)
    assert first[0] == new[0] and first[1] != new[1]
    (pool, _, earlier), _ = history(earlier_wire)
    assert pool.given(*first) == earlier and not earlier.given(*new).accounts
    after = reconsider(pool, first, new)
    assert after == pool
    control = reconsider(pool, first, first)
    assert control == earlier
    # Remove all evidence about the middle occasion. Both questions must be open.
    absent = Enquiry((None,)*5, tuple(product(SETUPS,after.accounts)))
    assert all(absent.answers(QUESTIONS[q]) == {0,1} for q in ASK)

    # Freeze the earlier statements before applying the last encounter to them.
    reports = {}
    for wire, key in product((False,True), SETUPS):
        probe, _, middle = inspect(earlier,key,wires=wire,lost=(0,))
        visible = tuple(probe.slots), probe.act
        replies = {q:middle.answers(QUESTIONS[q]) for q in ASK}
        reports[wire,key] = visible, replies

    # A fresh copy of the retained material is used in each examination.
    prepared = []
    for (wire,key),(visible,replies) in reports.items():
        subject = after.consider(*visible)
        mark_only = subject.receive(0,key[0])
        # A calibration record is the observed return to a separate
        # distinguishing exposure with the reporting arrangement at the time.
        # The program receives that return, never a true wiring label.
        calibration = evidence(wire)
        arrangement_only = after.given(*calibration).consider(*visible)
        latest = pool.given(*new).consider(*visible)
        for q in ASK:
            question = QUESTIONS[q]
            assert replies[q] == control.consider(*visible).answers(question)
            standing = subject.answers(question)
            prepared.append(dict(start_crossed=int(earlier_wire), middle_crossed=int(wire),
                setting=digits(key), marks=digits(visible[0]), moved=visible[1], question=q,
                at_time=show(replies[q]), after_conflict=show(standing),
                effect=compare(replies[q], standing),
                later_rule_alone=show(latest.answers(question)),
                with_mark=show(mark_only.answers(question)),
                with_calibration=show(arrangement_only.answers(question)),
                no_record=show(absent.answers(question))))
    # Only now check with the outside histories, including fresh physical trials.
    truth = {(wire,k):dict(first_new=k[0], fresh_first=operate(
                  altered(k,'fresh_first'),reversed_wires=wire).motion)
             for wire,k in reports}
    for row in prepared:
        k = tuple(map(int,row['setting']))
        wire = bool(row['middle_crossed'])
        q = row['question']
        relation = reports[wire,k][0]
        possible = [(w,h) for (w,h),(obs,_) in reports.items() if obs == relation]
        def right(candidates):
            return show(truth[i][q] for i in candidates)
        assert row['after_conflict'] == right(possible)
        assert row['with_mark'] == right(i for i in possible if i[1][0]==k[0])
        assert row['with_calibration'] == right(i for i in possible if i[0]==wire)
        assert row['at_time'] == right(i for i in possible if i[0]==earlier_wire)
        assert row['later_rule_alone'] == right(i for i in possible if i[0]!=earlier_wire)
        yield dict(**row, actual=truth[wire,k][q])


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    output(row for start in (False,True) for row in audit(start))

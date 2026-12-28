"""Main experiment. The observer depends only on observer.py and the supplied reports."""
import json
import sys
from pathlib import Path
from itertools import product
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from body import SETUPS, VALUES, operate
from enquiry import EARLIER, LATER, FURTHER, CONTROL, QUESTIONS, inspect, observe, show, use
from observer import Practice
from trials import output, digits, swap_at


def reflect(k, crossed):
    """Outside arrangement. Present the same five indications despite reversed wires."""
    a, g, b, h, m = k
    return (a,h,b,g,m) if crossed else k


def history(crossed=False, unrestricted=False):
    def series(p, keys):
        return observe(p, tuple(reflect(k,crossed) for k in keys), wires=crossed)
    base, first = series(Practice.start(unrestricted), EARLIER)
    control, extra0 = series(base, (CONTROL,))
    last, extra1 = series(base, (FURTHER,))
    return (base, control, last), (first, extra0[0], extra1[0])


def acquire():
    normal, nd = history()
    mirror, md = history(True)
    assert len(EARLIER) == 24 and len(LATER) == 8
    assert nd[:2] == md[:2] and nd[2][:2] == md[2][:2]
    assert nd[2][2] != md[2][2]
    assert normal[0] == mirror[0] == normal[1] == mirror[1]
    assert [len(p.accounts) for p in normal] == [2,2,1]
    assert set(normal[0].accounts) == set(normal[2].accounts + mirror[2].accounts)
    for crossed, diary in ((False,nd),(True,md)):
        for kind, n, key, row in [
                *[('earlier', n, k, r) for n, (k, r) in enumerate(
                    zip(EARLIER, diary[0], strict=True),1)],
                ('control',25,CONTROL,diary[1]), ('separating',25,FURTHER,diary[2])]:
            marks, prediction, observed, left = row
            yield dict(wires='exchanged' if crossed else 'usual', branch=kind, visit=n,
                       setting=digits(reflect(key,crossed)), marks=digits(marks),
                       before_move=prediction, moved=observed, forms_remaining=left)


def altered(k, question):
    """Physical change, applied by the examiner on a reset copy only after a forecast."""
    q = QUESTIONS[question]
    assert q.read < 0
    return swap_at(k, ((i, 1-v if i==4 else v) for i,v in q.set_to))


def changed_returns(work):
    return {key:show(work.answers(q)) for key, q in QUESTIONS.items()}


def cases():
    # Evaluate all possible histories. The observer on each test is a copy taken
    # at completion of the same earlier work. It never sees other probes' results.
    old, neutral, learned = history()[0]
    _, _, free = history(unrestricted=True)[0]
    assert old == neutral
    for values in VALUES:
        pending = {}
        for k in SETUPS:
            probe, before, work = inspect(learned, k, values=values, lost=(0,))
            marks, motion = tuple(probe.slots), probe.act
            assert not probe.enclosed and marks[0] is None
            old_work = old.consider(marks, motion)
            free_work = free.consider(marks, motion)
            assert learned.before(marks) == before
            assert all(learned.before(tuple(v if j else choice for j,v in enumerate(marks)))
                       for choice in (0,1))
            # With no movement report both first marks remain possible.
            prior = {m for y in before for m in learned.consider(marks, y).answers(QUESTIONS['first_new'])}
            assert prior == {0,1}
            pending[k] = dict(values=digits(values), setting=digits(k),
                              exposed=digits(marks), movement_forecast=show(before), moved=motion,
                              prior_first=show(prior), earlier_only=changed_returns(old_work)['first_new'],
                              unrestricted=changed_returns(free_work)['first_new'], **changed_returns(work))
        # Compare with the BODY's actual answers. No truth rule or missing mark
        # was used to determine the receiver's possible answers.
        outcomes = {k:operate(k,values) for k in SETUPS}
        for k, row in pending.items():
            alternatives = [key for key in SETUPS if pending[key]['exposed'] == row['exposed']
                            and pending[key]['moved'] == row['moved']]
            for key, question in QUESTIONS.items():
                if question.read >= 0:
                    truth = [outcomes[i].probe.slots[question.read] for i in alternatives]
                else:
                    truth = [outcomes[altered(i,key)].motion for i in alternatives]
                assert row[key] == show(frozenset(truth)), (row, key, truth)
            yield row


def other_probe(k, body_values, crossed, practice, request, *, path='intact'):
    probe, before, initial = inspect(practice, k, values=body_values, wires=crossed, sealed=(0,2))
    q = QUESTIONS[request]
    marks, movement = tuple(probe.slots), probe.act
    eligible = initial.requests(q, probe.sealed)
    prediction = [show(initial.receive(i,v).answers(q)) for i in eligible for v in (0,1)]
    # The reply cannot affect either the above alternatives or the request.
    assert probe.opened == [] and probe.raised == []
    calls, read, value, after = use(initial,probe,q,route=path)
    assert calls == eligible and probe.opened == ([] if read is None else [read])
    record = dict(exposed=digits(marks), before_move=show(before), moved=movement, question=request,
                  before_read=show(initial.answers(q)), sought=digits(calls) or '-',
                  if_saved=prediction[0] if len(prediction)==2 else '-',
                  if_fresh=prediction[1] if len(prediction)==2 else '-',
                  opened='-' if read is None else read, result='-' if value is None else value,
                  after_read=show(after.answers(q)), first_after=show(after.answers(QUESTIONS['first_new'])),
                  second_after=show(after.answers(QUESTIONS['second_new'])))
    return record,initial,after


def exchange():
    """Same prior indications, sealed marks and target movement. Different earlier evidence."""
    query = 'last_change_present'
    (old, control, usual), (first, uninformative, informative) = history()
    crossed = history(True)[0][2]
    assert old == control
    for values, reading1, reading2, change, wire in product(VALUES,(0,1),(0,1),(0,1),(False,True)):
        normal_key = (reading1,1-change,reading2,change,1)
        k = reflect(normal_key,wire)
        applicable, other = (crossed,usual) if wire else (usual,crossed)
        def trial(p, route='intact'):
            return other_probe(k,values,wire,p,query,path=route)[0]
        base = trial(old)
        withheld = trial(applicable, 'unavailable')
        opposite = trial(applicable, 'substitute')
        donated = trial(other)
        live = trial(applicable)
        restored = trial(applicable)
        assert restored == live
        assert len({r['exposed'] for r in (base,withheld,opposite,donated,live)}) == 1
        assert all(r['before_read']=='open' and r['moved']==0 for r in (base,withheld,opposite,donated,live))
        assert base['sought']=='-' and withheld['sought']==live['sought']
        assert all(r['after_read']=='open' for r in (base,withheld,opposite))
        assert {donated['sought'], live['sought']} == {'0','2'}
        assert donated['after_read'] != live['after_read'] if reading1 != reading2 else donated['after_read']==live['after_read']
        altered_case = operate(altered(k,query),values,reversed_wires=wire)
        assert live['after_read'] == str(altered_case.motion)
        yield dict(values=digits(values), setting=digits(k), wires='exchanged' if wire else 'usual',
                   first_new=reading1, second_new=reading2, **live,
                   no_extra_sought=base['sought'], inaccessible=withheld['after_read'],
                   other_mark=opposite['after_read'], donor_sought=donated['sought'],
                   donor_answer=donated['after_read'], restored=restored['after_read'],
                   actual_replay=altered_case.motion)


def two_questions():
    practice = history()[0][2]
    for k in SETUPS:
        query_types = ['fresh_first','fresh_second','fresh_both','last_change_absent','last_change_present']
        for q in query_types:
            record, initial, after = other_probe(k,(0,1),False,practice,q)
            actual = operate(altered(k,q)).motion
            assert actual in initial.answers(QUESTIONS[q]) and actual in after.answers(QUESTIONS[q])
            if record['sought'] != '-':
                assert record['after_read'] == str(actual)
            yield dict(setting=digits(k),**record,actual_replay=actual)


def fault():
    # A new physical reversal is undisclosed. Compare with admitting a possible
    # reversal without telling the recipient whether it has actually occurred.
    (old, _, learned), _ = history()
    for k in SETUPS:
        probe, expected, attempt = inspect(learned,k,wires=True,lost=(0,))
        cautious = old.consider(tuple(probe.slots),probe.act)
        question = QUESTIONS['first_new']
        naive = show(attempt.answers(question))
        open_wires = show(cautious.answers(question))
        assert open_wires in ('open',str(k[0]))
        status = {'open':'open','conflict':'conflict'}.get(naive, 'correct' if naive==str(k[0]) else 'false')
        yield dict(setting=digits(k), marks=digits(probe.slots), before=show(expected), moved=probe.act,
                   assumed_stable=naive, first_really_new=k[0], status=status,
                   possible_exchange=open_wires)


def details():
    (earlier, _, later), _ = history()
    crossed = history(True)[0][-1]
    result = dict(earlier=[a.name() for a in earlier.accounts], examples=[])
    for k, wire, request in (((0,0,1,1,1),False,'last_change_present'),
                            ((0,1,1,0,1),True,'last_change_present'),
                            ((0,0,1,0,0),False,'fresh_first'),
                            ((0,0,0,0,0),False,'fresh_first'),
                            ((0,0,0,0,0),False,'last_change_absent')):
        p = crossed if wire else later
        q = QUESTIONS[request]
        info,initial,after = other_probe(k,(0,1),wire,p,request)
        result['examples'].append(dict(setting=digits(k), wires='exchanged' if wire else 'usual',
                    earlier_only=earlier.consider(initial.marks,info['moved']).record(q),
                    before=initial.record(q), after=after.record(q), encounter=info,
                    replay=operate(altered(k,request)).motion))
    return result


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    tables = dict(experience=acquire, cases=cases, exchange=exchange, questions=two_questions, fault=fault)
    if sys.argv[1:] == ['details']:
        print(json.dumps(details(), indent=2))
    elif len(sys.argv) == 2 and sys.argv[1] in tables:
        output(tables[sys.argv[1]]())
    else:
        sys.exit('Use experiment.py ' + '|'.join(list(tables) + ['details']))

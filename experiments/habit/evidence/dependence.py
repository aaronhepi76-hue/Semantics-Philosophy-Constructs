"""Added examination within one history. Preserve a receipt and vary a use.

The examination has no names for the contacts or for the disputed job. The
investigator can identify the focal entry externally after a record is made.
"""
import sys
import json
from dataclasses import dataclass
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from next_use import next_job
from pause import E, D, OFFERS, written, run
from reconstruct import Comparison
from relevance import BITS, script
from trials import output


class Taps:
    """The boundary of a job and the mapping to rows are supplied."""
    def __init__(self, initial):
        self.job = initial - 1
        self.captures = []
        self.receipts = {}
        self.taken = {}
        self.released = []

    def register(self, start, event):
        if start:
            self.job += 1
        marks = dict(event['sampled'])
        self.captures.append(marks)
        i = event['request']
        if i is not None and event['heard'] is not None:
            self.receipts[self.job,i] = event['heard']
            self.taken[self.job,i] = int(i in marks)

    def evidence(self, key):
        self.released.append(key)
        return self.taken.get(key)


def named(outcome):
    return 'open' if outcome is None else str(outcome)


@dataclass(frozen=True)
class ComparisonResult:
    questions: tuple
    answer: str


def counter(rows, goal, available, withdrawn=None):
    """Replay a use, holding fixed which replies have already been obtained."""
    instance = Comparison((0,1,2,3,4))
    instance.rows = list(rows)
    if withdrawn is not None:
        index, contact = withdrawn
        instance.rows[index] = rows[index].copy()
        del instance.rows[index][contact]
    calls = []
    while True:
        operation = instance.prepare(goal if not calls else None)
        ask = operation['ask']
        if ask is None:
            return ComparisonResult(tuple(calls),named(operation['forecast']))
        calls.append(ask)
        if ask not in available:
            return ComparisonResult(tuple(calls),'missing')
        instance.register(operation,available[ask])


class Preparation:
    """Supply the range of possible suspensions. Calculate which has an effect."""
    def __init__(self, rows, target, hearing, fixed):
        self.actual = counter(rows,target,hearing)
        self.trials = {}
        for n in range(fixed,len(rows)):
            for place in sorted(rows[n]):
                if place == 9:
                    continue
                self.trials[n,place] = counter(rows,target,hearing,(n,place))
        self.unknown = tuple(k for k,t in self.trials.items() if t.answer=='missing')
        self.changed = tuple(k for k,t in self.trials.items()
                             if t.answer not in (self.actual.answer,'missing'))

    def after(self, later, read):
        """Do not decide that a later report is true or a stored one false."""
        if later is None or self.actual.answer not in ('0','1') or str(later)==self.actual.answer:
            return {}
        return {key:read(key) for key in self.changed}


def acquisition(d,b,r,now):
    tee = Taps(8)
    history = []
    def save(t, worker, bank):
        if t == 56:
            history.append((worker,bank))
    tape = script(d,b,(0,0,0,0),now,(0,0,r,1-r)) + [(None,{})]*16
    trace = run(6,tape,check=save)
    for (start,face),step in zip(tape,trace,strict=True):
        tee.register(start is not None,step['event'])
    saved, = history
    worker,bank = saved
    assert len(worker.rows)==14 and tee.job==13 and not bank.retained
    assert tee.receipts == {(n,j):v for n in range(8,14)
                            for j,v in worker.rows[n].items() if j!=9}
    return tee, saved


def labels(keys):
    return ' '.join(str(i)+'/'+str(j) for i,j in keys) or '-'


def enquire(tee, saved, target, face):
    worker, bank = saved
    course = next_job(saved,target,face)
    heard = {s['request']:s['heard'] for s in course if s['request'] is not None}
    assert all(v is not None and v==face[i] for i,v in heard.items())
    # Only already obtained replies are available to the reviewer.
    prepared = Preparation(worker.rows,target,heard,8)
    assert prepared.actual == ComparisonResult(tuple(heard),named(course[-1]['move']['forecast']))
    assert not tee.released
    prior = dict(tee.receipts)
    answer = course[-1]['move']['forecast']
    assert prepared.after(None,tee.evidence)=={} and not tee.released
    assert prepared.after(answer,tee.evidence)=={} and not tee.released
    opposed = None if answer is None else 1-answer
    if answer is None:
        assert all(not prepared.after(t,tee.evidence) for t in BITS) and not tee.released
    reports = prepared.after(opposed,tee.evidence)
    assert tuple(tee.released)==tuple(reports)
    assert prepared.after(opposed,lambda key:None) == dict.fromkeys(reports)
    tee.released.clear()
    assert tee.receipts == prior
    # Only the outside checker gets to use the other positions of the panel.
    true_missing = []
    for key,result in prepared.trials.items():
        if result.answer=='missing':
            actual = counter(worker.rows,target,face,key)
            assert actual.questions[:len(result.questions)] == result.questions
            if actual.answer != prepared.actual.answer:
                true_missing.append(key)
        else:
            # Every altered call sequence that concluded had actually observed
            # the same replies as on the external stationary panel.
            assert all(heard[i]==face[i] for i in result.questions)
    return prepared, reports, true_missing, course


def cases():
    for d,b,r,now in product(BITS,BITS,BITS,OFFERS):
        tee, saved = acquisition(d,b,r,now)
        focal = (13,E)
        for goal in range(6):
            columns = [i for i in range(6) if i!=goal]
            for word in product(BITS,repeat=5):
                face = dict(zip(columns,word,strict=True))
                prepared, reports, extra, _ = enquire(tee,saved,goal,face)
                prior = prepared.actual
                yield dict(early=d,old=b,R=r,fresh=now,entry=tee.receipts[focal],
                    target=goal,display=written(face.get(i) for i in range(6)),
                    questions=written(prior.questions),answer=prior.answer,
                    withdrawals=len(prepared.trials),without_entry=prepared.trials[focal].answer,
                    unknown=len(prepared.unknown),unknown_mattered=len(extra),
                    conflict_checked=int(prior.answer in ('0','1')),
                    consulted=labels(reports),collected_then=labels(k for k,x in reports.items() if x==1),
                    carried=labels(k for k,x in reports.items() if x==0),
                    focal_consulted=int(focal in reports),focal_new=reports.get(focal))


def example():
    rows = []
    for now in (None,1,0):
        tee, saved = acquisition(0,1,0,now)
        face = {i:0 for i in range(6) if i!=D}
        prepared, reports, extra, events = enquire(tee,saved,D,face)
        assert tee.captures[34][E]==1 and tee.receipts[13,E] == (now if now is not None else 1)
        listed = [dict(row=i,contact=j,requests=v.questions,outcome=v.answer)
                  for (i,j),v in prepared.trials.items()]
        rows.append(dict(replacement=now, original_capture=tee.captures[34][E],
                         sixth_row=written(saved[0].rows[-1].get(i) for i in range(6)),
                         later_question=D,
                         actual=[dict(ask=v['request'],heard=v['heard'],menu=v['move']['menu'],
                                      grounds=v['move']['grounds'],forecast=v['move']['forecast'])
                                 for v in events],
                         considered_before_the_later_report=listed,
                         requested_on_disagreement=[dict(row=i,contact=j,received_then=a)
                                                    for (i,j),a in reports.items()],
                         full_panel_additional=extra))
    return rows


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    if sys.argv[1:] == ['--example']:
        print(json.dumps(example(),indent=2))
    elif len(sys.argv)==1:
        output(cases())
    else:
        sys.exit('python3 -ISB dependence.py [--example]')

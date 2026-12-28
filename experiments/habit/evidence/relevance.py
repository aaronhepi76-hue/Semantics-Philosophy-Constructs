"""Can the same observed variation matter differently to two ongoing jobs?

A parallel detector sees only E. The comparison is already under way when
it is copied. The ordinary worker proceeds untouched. An examiner supplies
the alternative physically on an independent continuation.
"""
import sys
from collections import Counter
from copy import deepcopy
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pause import E, R, D, OFFERS, written, run, busy_stream, first_rows
from reconstruct import Comparison, ContactBank
from trials import output

BITS = (0, 1)
DISPLAYS = tuple(product(BITS,repeat=4))
BLANKS = (None,)*4


def script(dup, b, gap, now, display):
    tape = busy_stream(dup, b, 0, gap, now)
    for _, face in tape[35:]:
        for i,value in zip((0,1,R,D),display,strict=True):
            face.pop(i, None)
            if value is not None:
                face[i] = value
    return tape


class Extra:
    def __init__(self):
        self.signs = set()
        self.last = None
        self.opened = False

    def receive(self, value):
        if value is not None:
            self.signs.add(value)
            self.last = value

    def report(self):
        return frozenset(self.signs)

    def open(self):
        assert not self.opened
        self.opened = True
        return self.last


def project(ordinary, order, mark):
    # The added process can put an alternative through the same unfinished job.
    instance = deepcopy(ordinary)
    instance.register(order,mark)
    next_move = instance.prepare(None)
    assert next_move['ask'] is None
    return dict(forecast=next_move['forecast'], entry=instance.current.get(order['ask']),
                grounds=next_move['grounds'], next_request=next_move['ask'])


def consider(worker, order, heard, contact):
    # No recorded answer, retrieved contact, display code or time enters here.
    predictions = {m:project(worker,order,m) for m in (*BITS,None)}
    old = predictions[heard]
    signs = contact.report()
    marks = signs or {heard}
    diary = {}
    for question in ('forecast','entry'):
        def changed(possibilities):
            options = {int(predictions[m][question]!=old[question]) for m in possibilities}
            return options.pop() if len(options)==1 else 'open'
        prior = changed(BITS)
        initial = changed(marks)
        diary[question] = dict(unseen=prior, before=initial, request=initial=='open')
    assert not contact.opened
    # Separate copies for separate questions, never share a return across trials.
    for question, step in diary.items():
        copy = deepcopy(contact)
        result = step['before']
        if step['request']:
            reading = copy.open()
            result = int(predictions[reading][question] != old[question])
        assert step['request']==copy.opened
        step['after'] = result
    return predictions, diary


def advance(worker, bank, t, job, frame):
    move = worker.prepare(job)
    event, _ = bank.prepare(t, move)
    signal = {j:frame[j] for j in event['strokes'] if j in frame}
    source, reply = bank.receive(t, event, signal)
    return move, event, source, reply


def prefix(d,b):
    worker, bank = Comparison((0,1,2,3,4)), ContactBank(12,3,6,'sample')
    worker.rows = first_rows(6)
    for t,(job,face) in enumerate(script(d,b,BLANKS,None,(0,0,0,0))[:35]):
        move,event,source,reply = advance(worker,bank,t,job,face)
        worker.register(move,reply)
    assert E not in worker.rows[-1] and bank.retained[E][:2] == (34,b)
    return worker,bank


def resume(pair, tape, *, monitor):
    worker, bank = deepcopy(pair)
    extra = Extra()
    visit = []
    for t,(job,face) in enumerate(tape[35:],35):
        order,event,source,reply = advance(worker,bank,t,job,face)
        if 35 <= t <= 38:
            assert E not in event['strokes']
            if monitor:
                extra.receive(face.get(E))
        if t == 39:
            assert event['request'] == E
            used = source
            if monitor:
                assert source == 34
                predictions, diary = consider(worker,order,reply,extra)
        worker.register(order, reply)
        visit.append(event)
    last = visit[-1]['move']
    assert last['ask'] is None and E not in worker.rows[-2]
    current = dict(forecast=last['forecast'],entry=worker.rows[-1][E],
                   grounds=last['grounds'],next_request=last['ask'])
    if monitor:
        return visit, current, predictions, diary
    return visit, current, used


def trials():
    for d, b in product(BITS, repeat=2):
        pair = prefix(d,b)
        for display in DISPLAYS:
            totals = Counter()
            past = None
            for gap in product(OFFERS, repeat=4):
                actual = script(d, b, gap, None, display)
                events, original, predictions, diary = resume(pair, actual, monitor=True)
                if past is None:
                    past = events
                assert past == events and predictions[b] == original
                # Compute the standard of comparison outside the consumer.
                latest = [b, *(v for v in gap if v is not None)][-1]
                trial = script(d, b, gap, latest, display)
                replay, changed, used = resume(pair, trial, monitor=False)
                assert used==39 and changed==predictions[latest]
                assert replay[:4]==events[:4]
                for question, step in diary.items():
                    truth = int(changed[question] != original[question])
                    assert truth == step['after'] and step['before'] in ('open', truth)
                    assert step['unseen'] in ('open', truth)
                    totals[question+'_requests'] += int(step['request'])
                    totals[question+'_changes'] += truth
                totals['different_terms'] += int(original['grounds']!=changed['grounds'])
                totals['histories'] += 1
            # Losing the sample is a third possibility. Check it on the actual
            # schedule without any capture and with no replacement at E.
            missing = run(6, script(d,None,BLANKS,None,display))
            assert missing[39]['event']['heard'] is None
            assert predictions[None]['forecast']==missing[40]['event']['move']['forecast']
            assert predictions[None]['grounds']==missing[40]['event']['move']['grounds']
            yield dict(early=d,old=b,display=written(display),R=display[2],D=display[3],
                       with_zero=predictions[0]['forecast'],with_one=predictions[1]['forecast'],
                       without=predictions[None]['forecast'],unseen_forecast=diary['forecast']['unseen'],
                       unseen_entry=diary['entry']['unseen'], **totals)


def blanks():
    for d, b, display in product(BITS,BITS,product(OFFERS, repeat=4)):
        alternatives = []
        for mark in BITS:
            record = run(6,script(d,b,BLANKS,mark,display))
            assert record[39]['event']['request']==E
            alternatives.append(record[40]['event']['move']['forecast'])
        yield dict(early=d,old=b,display=written(display),
                   received=written(r['event']['heard'] for r in record[35:39]),
                   with_zero=alternatives[0],with_one=alternatives[1])


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    if len(sys.argv)==1:
        output(trials())
    elif sys.argv[1:]==['--blanks']:
        output(blanks())
    else:
        sys.exit('python3 -ISB relevance.py [--blanks]')

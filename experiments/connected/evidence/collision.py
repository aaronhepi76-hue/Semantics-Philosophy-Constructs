"""Steps of a clash. Nothing from the outside reference model is
delivered to the recipient except the actual reply to a submitted word."""
import sys
from pathlib import Path
from copy import deepcopy
from collections import Counter
from itertools import permutations, product
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cases import deposit
from concealed import make, translate, proof_representation
from refine import Refinement, Unavailable, output, fold
from join import strings, apply


def prepare():
    states, saved = [], []
    for p in permutations('pqa'):
        name = ''.join(p)
        for d, backward in product((0,1), repeat=2):
            contact = make('I',name,d)
            machine = Refinement(name, backward)
            base = machine.settle(contact)
            assert len(base['out'])==2
            assert name not in machine.log
            predicted = output(base,name)
            saved.append(dict(name=name, inverted=d, reverse=backward,
                              events=machine.events, attempts=list(machine.log.items()),
                              carried=predicted))
            states.append((machine, name, d, backward, predicted))
    deposit('10-before.jsonl.gz',saved)
    return states


def restore(start, name, d, backward, predicted):
    contact = make('I',name,d)
    replay = make('II',name,d)
    bit = contact(name)
    assert predicted != bit == replay(name)
    stored = deepcopy(start)
    stored.later(name, bit, active=False)
    assert output(stored.ready,name)==predicted and stored.log[name]==bit
    missing = deepcopy(start)
    missing.later(name,bit)
    try:
        missing.settle(lambda w:None)
        raise AssertionError("did not need another contact")
    except Unavailable as e:
        absent = e.args[0]
        assert missing.ready is None
    normal = deepcopy(start)
    normal.later(name,bit)
    fixed = normal.settle(contact)
    assert output(fixed,name)==bit
    missing.settle(contact)
    assert missing.ready == fixed and missing.log==normal.log
    assert all(replay(w) == value for w,value in normal.log.items())
    lookup = deepcopy(start)
    lookup.later(name,bit)
    try:
        lookup.settle(lambda w:contact(w) if len(w)<=8 else None)
        restricted = (lookup.ready == fixed, None)
    except Unavailable as e:
        restricted = (False, e.args[0])
    return normal,dict(name=name, inverted=d, reverse=backward, stored=stored.events[-1],
            next_unavailable=absent, restored=missing.ready==fixed, from_earlier=restricted,
            contacts=len(normal.log), longest=max(map(len,normal.log)), pieces=normal.pieces,
            fields=normal.contexts, events=normal.events, table=fixed)


def main():
    states = prepare()
    completed = [restore(*args) for args in states]
    deposit('10-formed.jsonl.gz', [item for m,item in completed])
    base = completed[0][0]
    deposit('10-arrivals.jsonl.gz', list(base.log.items()))
    for ev in base.events:
        print(ev['event'],ev.get('count'),ev.get('equal'),ev.get('new_field'),
              ev.get('collected'),ev.get('receipts'),ev.get('replies'))
    print('Closure',Counter((item['contacts'],item['longest'],len(item['table']['out']),
                             item['from_earlier'][0]) for m,item in completed))
    return completed


if __name__=='__main__':
    main()

"""Optional comparison of the complete old states and the 29 omissions.

The reviewer is a separate construction. No late recovery power is ascribed
to the five unaltered files. All table interventions here are the examiner's.
"""
import sys
import json
from collections import Counter
from copy import deepcopy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from original_use import load, DIGEST, WIDE, forward, step
from dependence import acquisition, counter, named
from relevance import script, BITS
from states import fields


def replace_entry(worker, i, j, mark):
    for direction, row, col in ((0,i,j),(1,j,i)):
        worker.known[direction][row] &= ~(1 << col)
        worker.light[direction][row] &= ~(1 << col)
        if mark is not None:
            worker.known[direction][row] |= 1 << col
            worker.light[direction][row] |= mark << col
    worker.build()
    assert worker.read(0,i,j)==mark==worker.read(1,j,i)


def run_job(body,face):
    calls = []
    for i in range(7):
        event = step(body,4 if i==0 else None,face)
        ask = event['request']
        if ask is None:
            return tuple(calls), named(event['move']['forecast'])
        calls.append(ask)
    raise AssertionError('Job did not close')


def audit(receiver):
    result = []
    comparison = []
    for now in (None,1):
        original = receiver(WIDE)
        tape = script(0,1,(0,)*4,now,(0,0,0,1)) + [(None,{})]*16
        log = forward(original,tape)
        assert log[34]['sampled']==[[5,1]]
        assert log[39]['heard']==1 and bool(log[39]['sampled'])==(now is not None)
        assert original.b.read(0,12,5) is None and original.b.read(0,13,5)==1
        taps, (other,bank) = acquisition(0,1,0,now)
        for unseen in BITS:
            face = {0:0,1:0,2:unseen,3:0,5:0}
            checked = deepcopy(original)
            baseline = run_job(checked,face)
            assert baseline==((0,1,3,5),'0')
            comparison.append(fields(checked,ordered=True))
            counts = Counter()
            effects = []
            for key in sorted(taps.receipts):
                body = deepcopy(original)
                old = body.b.read(0,*key)
                replace_entry(body.b,*key,None)
                result_copy = deepcopy(body)
                replace_entry(result_copy.b,*key,old)
                assert fields(result_copy,ordered=True)==fields(original,ordered=True)
                assert run_job(result_copy,face)==baseline
                taken,response = run_job(body,face)
                predicted = counter(other.rows,4,face,key)
                assert (taken,response)==(predicted.questions,predicted.answer)
                counts[response]+=1
                if response!=baseline[1]:
                    effects.append(list(key))
            assert len(effects)==1+5*unseen
            result.append(dict(fresh=now,unused=unseen,withdrawal_results=counts,
                               restored=29,with_effect=effects))
    assert all(s==comparison[0] for s in comparison)
    return dict(source_sha256=DIGEST,equal_complete_states_after_61=len(comparison),
                histories=result)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=2:
        sys.exit('python3 -ISB original_return.py PATH/TO/Before-the-next-question.zip')
    print(json.dumps(audit(load(sys.argv[1])),indent=2,sort_keys=True))

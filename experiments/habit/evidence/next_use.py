"""An unchanged answer may be followed by a later use of a particular entry."""
import sys
from copy import deepcopy
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pause import E, written, run
from relevance import BITS, script, advance
from states import fields
from trials import output


def condition(d, b, display, fresh):
    snapshots = []
    def keep(t, worker, bank):
        if t in (40,56):
            snapshots.append(deepcopy((worker,bank)))
    record = run(6,script(d,b,(0,0,0,0),fresh,display) + [(None,{}) for _ in range(16)],check=keep)
    assert record[40]['event']['move']['forecast'] is None
    assert snapshots[0][0].rows[-1][E] == (b if fresh is None else fresh)
    assert not snapshots[1][1].retained
    return snapshots[1],record


def next_job(pair, target, face, *, edit='keep'):
    worker, bank = deepcopy(pair)
    if edit=='clear':
        del worker.rows[-1][E]
    elif edit=='flip':
        worker.rows[-1][E] = 1-worker.rows[-1][E]
    # For at most six requests and the closing comparison.
    history = []
    for i in range(7):
        order,event,_,value = advance(worker,bank,57+i,target if i==0 else None,face)
        worker.register(order,value)
        history.append(event)
        if order['ask'] is None:
            return history
    raise AssertionError('Job did not end.')


def requests(row):
    return written(m['request'] for m in row if m['request'] is not None)


def cases():
    for d,b,r in product(BITS,repeat=3):
        display = (0,0,r,1-r)
        (left,a),(right,c) = [condition(d,b,display,e) for e in BITS]
        # Silence lets the stored mark through. A fresh equal one may
        # have a different age for a while. Compare again after the break.
        saved, old = condition(d,b,display,None)
        assert old[39]['source'] == 34 and a[39]['source'] == c[39]['source'] == 39
        assert fields(saved,ordered=True) == fields((left,right)[b],ordered=True)
        assert [v['event']['strokes'] for v in a] == [v['event']['strokes'] for v in c]
        assert fields(left[1],ordered=True)==fields(right[1],ordered=True)
        copy = deepcopy(left[0].rows)
        copy[-1][E] = 1
        assert copy==right[0].rows
        motions = ' '.join(str(x['t']) for x in a[41:] if x['event']['strokes'])
        for target in range(6):
            remain = [j for j in range(6) if j!=target]
            for marks in product(BITS, repeat=5):
                face = dict(zip(remain,marks,strict=True))
                first,second = [next_job(q,target,face) for q in (left,right)]
                if first != second:
                    assert next_job(left,target,face,edit='flip') == second
                    assert next_job(right,target,face,edit='flip') == first
                    assert next_job(left,target,face,edit='clear') == next_job(right,target,face,edit='clear')
                answer = lambda log: log[-1]['move']['forecast']
                courses = [written(x['move']['forecast'] for x in rec) for rec in (first,second)]
                yield dict(early=d,old=b,previous=written(display),silence_motions=motions,
                           target=target,panel=written(face.get(k) for k in range(6)),
                           asks0=requests(first),asks1=requests(second),
                           forecasts0=courses[0],forecasts1=courses[1],
                           different_terms=int([x['move']['grounds'] for x in first] !=
                                               [x['move']['grounds'] for x in second]),
                           different_record=int(first!=second),
                           different_asks=int(requests(first)!=requests(second)),
                           different_result=int(answer(first)!=answer(second)))


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    output(cases())

"""A changed movement, a later row, a disagreement and an extra request."""
import sys
from copy import deepcopy
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pause import L, E, D, R, first_rows
from reconstruct import Comparison, ContactBank
from relevance import BITS, script
from return_to_panel import Follow, initiate, look
from trials import output

LINKS = ((R,L,7),(D,L,6),(E,L,5))


def earlier(d, b, action='intact'):
    worker, bank = Comparison((0,1,2,3,4)), ContactBank(12,3,6,'sample')
    worker.rows = first_rows(6)
    facts = {}
    tape = script(d,b,(0,)*4,None,(0,0,0,1)) + [(None,{})]*16
    for t,(job,frame) in enumerate(tape):
        order = worker.prepare(job)
        forced = None
        if t==23:
            assert order is None
            if action=='block':
                forced = []
            if action=='move':
                forced = [L]
            if action=='no_mark':
                del frame[L]
            if action.startswith('cut'):
                bank.weights[LINKS[int(action[-1])]] = 0
            if action=='restore':
                for k in LINKS:
                    bank.weights[k] = 0
                for k in LINKS:
                    bank.weights[k] = d
            if action=='exchange_three':
                for k in LINKS:
                    bank.weights[k] = 1-d
        event,_ = bank.prepare(t,order,forced=forced)
        seen = {j:frame[j] for j in event['strokes'] if j in frame}
        source,reply = bank.receive(t,event,seen)
        worker.register(order,reply)
        if t==15:
            facts['source15'] = source
            assert reply==1 and source==13+2*d
        if t==16:
            assert event['edge'] and all(bank.weights[k]==d for k in LINKS)
        if t==23:
            facts.update(force23=event['force'][L],movement23=int(L in event['strokes']),
                         captured23=seen.get(L))
        if t==25:
            facts.update(source25=source,reply25=reply)
            assert reply==int(facts['captured23'] is None)
        if t==39:
            assert source==34 and reply==b
    assert worker.rows[11][L]==facts['reply25'] and worker.rows[13][E]==b
    return (worker,bank),facts


def review(saved, c, e):
    face = {1:0,2:0,3:c,4:1,5:e}
    worker,bank,prior,hearing,value,t = initiate(saved,0,face)
    assert list(hearing.items())==[(1,0),(2,0),(4,1)] and value==0
    task = Follow(prior,0,hearing)
    assert task.request(None) is None and task.request(0) is None
    extra = task.request(1)
    assert extra is None or extra==E
    before = task.alternatives()
    heard = None if extra is None else look(bank,t+1,extra,face[extra])
    after = task.alternatives(extra,heard)
    assert len(after)==1
    return dict(before=len(before),call=extra,reply=heard,
                entries=' '.join(str(i)+'/'+str(j) for i,j in next(iter(after))) or '-')


def paths():
    actions = ('intact','block','move','no_mark','cut0','cut1','cut2','restore','exchange_three')
    for d,b,intervention in product(BITS,BITS,actions):
        saved, facts = earlier(d,b,intervention)
        for c,e in product(BITS,repeat=2):
            response = review(saved,c,e)
            assert response['call']==(E if (facts['reply25']==0 or b==1) else None)
            for x,y in product(BITS,repeat=2):
                copy = deepcopy(saved)
                copy[0].rows[11][L] = x
                copy[0].rows[13][E] = y
                result = review(copy,c,e)
                assert result['call']==(E if x==0 or y==1 else None)
                if x==facts['reply25'] and y==b:
                    assert response==result
            yield dict(duplicate=14+d,E34=b,control=intervention,**facts,C=c,E=e,**response)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    output(paths())

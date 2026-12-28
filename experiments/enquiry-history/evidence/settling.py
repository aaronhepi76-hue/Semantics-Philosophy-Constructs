"""Keep the completed activity records fixed. Change only how they reach the old Reader."""
from pathlib import Path
from itertools import product,permutations,combinations
from hashlib import sha256
import sys,json
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home))
from symbols import run,old,orders,answer,Reader
from sense import PulseFile
if not __debug__:raise RuntimeError('Keep assertions enabled')
design=sha256((home/'Before-settling.txt').read_bytes()).hexdigest()
assert design=='99b2197503ab47c361f67989023fe96710baa0b0d80177b0a670ccd8d53f1f19'
def pulses(order,late):
    seq=run(order,old)
    material={}
    for i in 'PMY':
        periods=[0]*3
        x=PulseFile(1)
        for j,(pair,truth) in enumerate(seq):
            if i in pair:periods[j+int(i=='P' and late)]=1
        for v in periods:x.step(9*v)
        material[i]=dict(periods=''.join(str(z) for z in periods),received=x.copyout())
    return material
history={(k,late):pulses(k,late) for k in orders for late in (False,True)}
def batches(q):
    # All ordered partitions of the requested fields. No repeated delivery.
    if not q:yield ();return
    for n in range(1,len(q)+1):
        for ordering in product(range(n),repeat=len(q)):
            if set(ordering)==set(range(n)):
                yield tuple(tuple(j for j,g in zip(q,ordering) if g==h) for h in range(n))
def label(k,late,question):
    if question=='late':return 'late' if late else 'on time'
    return answer(k,question)
def show(r,fields):
    return dict(state=r.state,answer=r.action,remain=list(r.live),
            pending=''.join(fields[j] for j in sorted(r.pending)))
def episode(fields,admit,question):
    worlds=[key for key in history if admit or not key[1]]
    rows=[(label(*key,question),tuple(history[key][f]['received'] for f in fields)) for key in worlds]
    scenarios=[]
    for world in history:
        info=history[world]
        r=Reader(rows)
        q=r.consider()
        issued=''.join(fields[i] for i in q)
        outcomes=[]
        for partition in batches(q):
            a=Reader(rows)
            assert a.consider()==q
            proposed=[''.join(fields[j] for j in part) for part in partition]
            delivered=[]
            for chunk,which in zip(partition,proposed):
                if a.state!='waiting':break
                a.answer({j:info[fields[j]]['received'] for j in chunk})
                delivered.append((which,show(a,fields)))
            assert a.state!='waiting'
            if admit or not world[1]:
                assert a.state!='contradiction'
                assert a.action is None or a.action==label(*world,question)
            outcomes.append(dict(offered=proposed,used=delivered,end=show(a,fields)))
        scenarios.append(dict(actual=world,correct=label(*world,question),request=issued,ways=outcomes))
    return dict(fields=fields,delay_admitted=admit,question=question,possibilities=worlds,cases=scenarios)
def missing():
    rows=[(answer(k,'settled'),tuple(history[k,False][f]['received'] for f in 'PM')) for k in orders]
    r=Reader(rows)
    assert r.consider()==(0,1)
    r.answer({0:history['PYM',True]['P']['received']})
    waiting=show(r,'PM')
    bad=False
    try:r.answer({})
    except ValueError:bad=True
    assert bad and waiting==show(r,'PM')
    r.answer({1:history['PYM',True]['M']['received']})
    return dict(no_delivery=waiting,empty_batch_rejected=bad,delivered_silence=show(r,'PM'))
def main():
    copies=[]
    for n in range(1,4):
        for items in combinations('PMY',n):
            fields=''.join(items)
            for admit in (False,True):
                for subject in (('settled','first','late') if admit else ('settled','first')):
                    copies.append(episode(fields,admit,subject))
    print(json.dumps(dict(plan=design,completed=[dict(world=w,fields=v) for w,v in history.items()],
                          experiments=copies,missing=missing()),sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()

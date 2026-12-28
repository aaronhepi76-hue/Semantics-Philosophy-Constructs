"""Which answers, or a contradiction, can be reached with a fixed set of reports?"""
from pathlib import Path
from itertools import product
from collections import Counter
from hashlib import sha256
import sys,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from settling import orders,history,label,batches,Reader,show,PulseFile
if not __debug__:raise RuntimeError('Keep assertions enabled')
plan=sha256((root/'Before-the-question.txt').read_bytes()).hexdigest()
assert plan=='10e2a1a6d6521d8ef04673244892ccee88d37a2932c1adabf9fa862855a0ae43'
def alternatives(fields,purpose):
    return [(label(k,False,purpose),tuple(history[k,False][f]['received'] for f in fields))
            for k in orders]
def projection(rows,signals):
    all_fields=set(range(len(signals)))
    agree=[(act,{i for i,v in enumerate(values) if signals[i]==v}) for act,values in rows]
    out={a for a,s in agree if all(b==a or not s<=t for b,t in agree)}
    possible=any(s==all_fields for a,s in agree)
    if not possible:out.add('contradiction')
    return out,possible
def replay(rows,signals):
    out=set()
    r=Reader(rows)
    assert r.consider()==tuple(range(len(signals)))
    deliveries=0
    for batch in batches(tuple(range(len(signals)))):
        a=Reader(rows)
        a.consider()
        for chunk in batch:
            if a.state!='waiting':break
            a.answer({j:signals[j] for j in chunk})
        assert a.state in ('settled','contradiction')
        out.add(a.action or a.state)
        deliveries+=1
    return out,deliveries
def wave(bits):
    r=PulseFile(1)
    for bit in bits:r.step(9*int(bit))
    return r.copyout()
def all_signals():
    names=[''.join(row) for row in product('01',repeat=3)]
    reported={k:wave(k) for k in names}
    assert len(set(reported.values()))==8
    studies=[]
    for subject in ['first','settled']:
        table=alternatives('PMY',subject)
        items=[]
        for word in product(names,repeat=3):
            values=tuple(reported[c] for c in word)
            want,fits=projection(table,values)
            got,n=replay(table,values)
            assert got==want and n==13
            if fits:assert len(got)==1 and 'contradiction' not in got
            items.append([word,fits,sorted(got)])
        studies.append(dict(subject=subject,orders_of_delivery=n,records=items))
    return studies
def which_question():
    fields='PM'
    source=history['PYM',True]
    pair=dict(first=alternatives(fields,'first'),settled=alternatives(fields,'settled'))
    assert [v for a,v in pair['first']]==[v for a,v in pair['settled']]
    experiments=[]
    for start,while_reading in product(('first','settled'),repeat=2):
        r=Reader(pair[start])
        assert r.consider()==(0,1)
        saved=r.rows
        r.rows=tuple(pair[while_reading])
        r.answer({0:source['P']['received']})
        after_P=show(r,fields)
        r.rows=saved
        other=r.state=='waiting'
        if other:r.answer({1:source['M']['received']})
        experiments.append(dict(at_request=start,on_P=while_reading,after_P=after_P,
                                consulted_M=other,last=show(r,fields)))
    return experiments
def main():
    print(json.dumps(dict(plan=plan,complete=all_signals(),effect=which_question()),sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()

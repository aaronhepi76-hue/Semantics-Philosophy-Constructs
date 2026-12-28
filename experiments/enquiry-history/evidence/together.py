"""A second use of the same contacts. The question always concerns the old 011."""
from pathlib import Path
from hashlib import sha256
from itertools import product,combinations
from collections import Counter
from copy import copy
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from again import (words,Reader,names,orders,fields,old,activity,answer,pulse,wave,
                   histories,get,projection,demands,differences)
if not __debug__:raise RuntimeError('Keep assertions enabled')
design=sha256((here/'Before-one-or-two.txt').read_bytes()).hexdigest()
assert design=='bd75146d969cb56d316a08a7cf6cee9a268d02e793cebe497e381e8287b6d1e2'
old_report=('100',)*3
contacts=[''.join(c) for n in range(1,4) for c in combinations(names,n)]
def confirm(data,row_names):
    """Obtain the requests first. Exercise all distinct responses on copies."""
    r=Reader(data);q=r.consider()
    outgoing=[row_names[i] for i in q]
    actual={}
    if q:
        for i,(choice,raw) in enumerate(data):
            received=tuple(raw[j] for j in q)
            if received not in actual:
                a=copy(r);a.pending=r.pending.copy()
                a.answer(dict(zip(q,received)))
                assert a.state=='settled' and i in a.live
                actual[received]=a.action
            assert actual[received]==choice
        assert r.state=='waiting' and r.pending==set(q)
    else:
        assert r.state=='open' or (r.state=='settled' and all(a==r.action for a,s in data))
    return dict(asked=outgoing,opening=r.state,immediate=r.action,
         replies=[(list(k),v) for k,v in actual.items()])
def look(ws,items,s):
    keys=[w+'-'+f for w in items for f in s]
    data=[(r['pair'],tuple(get(r,k) for k in keys)) for r in ws]
    test=confirm(data,keys)
    saved,req,details=projection(ws,keys)
    assert test['asked']==details['requests'] and test['opening']==details['before']
    assert all(v==tuple(pulse[t] for t in codes) for (_,v),(_,codes) in zip(saved,data))
    collisions={}
    for j,(choice,v) in enumerate(data):
        if v in collisions and data[collisions[v]][0]!=choice:
            test['equal_cases']=[collisions[v],j];break
        collisions[v]=j
    assert (test['opening']=='open')==('equal_cases' in test)
    return test
def census():
    cases=[]
    for source in product(words,repeat=3):
        if len({answer(k,'settled') for k,i in differences(source)})<=1:continue
        ws=histories(source)
        all_forms={s:look(ws,words,s) for s in contacts}
        individual={w:look(ws,[w],names) for w in demands}
        one=[f for f in fields(demands) if
             len({(get(row,f),row['pair']) for row in ws})==len({get(row,f) for row in ws})]
        cases.append(dict(old=source,all_forms=all_forms,changes=individual,single=one))
    return cases
def set_up(ws):
    out={}
    for k in ['P','M','Y']:
        subset=[row for row in ws if row['order'][0]==k]
        out[k]={s:look(subset,words,s) for s in names}
    return out
def vary(w,world,k):
    f=world['contact']
    return {name:(world['mapping'][shape] if name==f else shape)
            for name,shape in zip(names,activity[k,w])}
def trials(ws,w,s,variable,together,part):
    # The third contact is always last. Its ordinary local activity is
    # preserved by exchanging just the first two names.
    rows=[]
    groups={}
    for case in ws:
        k=case['order']
        variants=[k,k[1]+k[0]+k[2]] if variable else [k]
        items=[(v,)*len(s) for v in variants] if together else product(variants,repeat=len(s))
        for seq in items:
            full=tuple(vary(w,case,v)[name] for v,name in zip(seq,s))
            if part=='whole':values=full
            elif part=='second':values=tuple(v[1] for v in full)
            elif part=='joined':values=(str(int(any(v[1]=='1' for v in full))),)
            else:raise AssertionError
            rows.append((case['pair'],values))
            groups.setdefault(values,set()).add(case['pair'])
    keys=list(s) if part!='joined' else ['any high at second step']
    v=confirm(rows,keys)
    v.update(contacts=s,trial=w,place_can_change=variable,same_trial=together,signal=part,
            cases=len(rows),by_response=[(a,sorted(b)) for a,b in sorted(groups.items())])
    return v
def original():
    ordinary=[(answer(k,'settled'),tuple(pulse[x] for x in activity[k,old])) for k in orders]
    a=Reader(ordinary);demand=a.consider()
    assert demand==(0,1,2)
    a.answer({j:pulse[old_report[j]] for j in demand})
    assert a.state=='contradiction'
    return a.state
def witness():
    # Particular law at the last place. First high, second quiet, third
    # transparent. It never needs the future or the marks of other places.
    def returned(order,word):
        return tuple(('10'+p[2] if f==order[2] else p)
                     for f,p in zip(names,activity[order,word]))
    checks=[]
    for s in ['P','M','Y','MY']:
        seq=('MPY','YPM') if s=='P' else ('PMY','PYM')
        assert all(returned(k,old)==old_report for k in seq)
        reports={w:[returned(k,w) for k in seq] for w in words}
        assert all(all(a[names.index(f)]==b[names.index(f)] for f in s) for a,b in reports.values())
        assert {answer(k,'settled') for k in seq}=={'PM','PY'}
        checks.append(dict(contacts=s,orders=seq,all_three=reports))
    return checks
def main():
    init=original()
    ws=histories(old_report)
    census_rows=census()
    events=[]
    for w,s in [('001','PM'),('010','PY')]:
        for can,tog,signal in product([False,True],[True,False],['whole','second','joined']):
            events.append(trials(ws,w,s,can,tog,signal))
    print(json.dumps(dict(plan=design,old=old_report,ordinary=init,
             candidate_orders=[(k,names[i],answer(k,'settled')) for k,i in differences(old_report)],
             given_first=set_up(ws),unresolved=census_rows,tests=events,shared=witness()),
             sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()

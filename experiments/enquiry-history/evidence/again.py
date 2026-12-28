"""What can a change of the marks tell a reader about the original comparison?
The re-examination and continuation assumptions are supplied by the investigator.
"""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from symbols import Reader,run,answer,names,orders,words,old,PulseFile
from completion import wave
if not __debug__:raise RuntimeError('Keep assertions enabled')
design=sha256((here/'Before-trying-again.txt').read_bytes()).hexdigest()
assert design=='b0cb611cc12f703a28ce93c8f545b3d747eb6926f904273d33a342a8fcd0c214'
demands=['111','001','010']
observed=('010','100','000')
def local(k,w):
    steps=run(k,w)
    return tuple(''.join(str(int(name in pair)) for pair,val in steps).ljust(3,'0') for name in names)
activity={(k,w):local(k,w) for k in orders for w in words}
pulse={v:wave(v) for v in words}
assert len(set(pulse.values()))==8
def differences(t):
    return [(k,idx[0]) for k in orders
            if len(idx:=[i for i in range(3) if t[i]!=activity[k,old][i]])==1]
def histories(t):
    # Only tabulate the local inputs that can occur under the comparison rule.
    # Complete the other inputs arbitrarily. Their reports cannot enter.
    result=[]
    for k,i in differences(t):
        given=activity[k,old][i]
        keys=sorted({activity[k,w][i] for w in words}-{given})
        for changed in product(words,repeat=len(keys)):
            translation={given:t[i],**dict(zip(keys,changed))}
            reports={}
            for w in words:
                a=list(activity[k,w]);a[i]=translation[a[i]];reports[w]=a
            assert tuple(reports[old])==t
            result.append(dict(order=k,contact=names[i],pair=answer(k,'settled'),
                               mapping=translation,reports=reports))
    return result
def fields(items):
    return [w+'-'+f for w in items for f in names]
def get(row,key):
    w,f=key.split('-')
    return row['reports'][w][names.index(f)]
def projection(ws,keys,question='pair'):
    codes=[tuple(get(c,f) for f in keys) for c in ws]
    choices=[r[question] for r in ws]
    data=[(v,tuple(pulse[code] for code in reading)) for v,reading in zip(choices,codes)]
    r=Reader(data)
    q=r.consider()
    groups={}
    for i,code in enumerate(codes):groups.setdefault(code,set()).add(choices[i])
    overlap=[k for k,v in groups.items() if len(v)>1]
    if len(set(choices))==1:
        assert r.state=='settled' and r.action==choices[0] and not q
    elif overlap:
        assert r.state=='open' and not q
    else:
        assert q and r.state=='waiting'
        assert len({tuple(c[j] for j in q) for c in codes})==len(
              {(v,tuple(c[j] for j in q)) for c,v in zip(codes,choices)})
    return data,q,dict(available=keys,requests=[keys[j] for j in q],
                     before=r.state,issued=r.action,example_of_overlap=overlap[0] if overlap else None)
def study(ws,what,keys):
    data,q,details=projection(ws,keys)
    details.update(trial=what)
    # A fresh reader confronts each possible world. It sees predictions before
    # asking and receives only requested reports. All requested items go at once.
    sessions=[]
    for i,row in enumerate(ws):
        a=Reader(data)
        assert a.consider()==q
        values=tuple(get(row,keys[k]) for k in q)
        if q:
            a.answer({j:pulse[v] for j,v in zip(q,values)})
            assert a.state=='settled' and a.action==row['pair'] and i in a.live
        sessions.append(dict(sent=values,remained=a.live,state=a.state,answer=a.action))
    details['sessions']=sessions
    return details
def comparison_only(ws,contact,a,b):
    def match(r):
        return get(r,a+'-'+contact)==get(r,b+'-'+contact)
    rows=[(r['pair'],(match(r),)) for r in ws]
    r=Reader(rows);q=r.consider();answers=[]
    for i,(pair,observations) in enumerate(rows):
        t=Reader(rows);assert t.consider()==q
        if q:
            t.answer({0:observations[0]})
            assert t.action==pair
        answers.append([observations[0],t.action])
    return dict(contact=contact,compare=[a,b],supplied_sameness_test=True,
                asked=q,state=r.state,outcomes=answers)
def survey():
    counts=Counter()
    trials=[]
    ordinary={activity[k,old] for k in orders}
    for t in product(words,repeat=3):
        if t in ordinary:counts['ordinary']+=1;continue
        ws=histories(t)
        if not ws:counts['outside']+=1;continue
        counts['examined']+=1
        item=dict(old=t,orders=[(k,names[i],answer(k,'settled')) for k,i in differences(t)],
                  alternatives=len(ws),questions={})
        for subject in ['pair','contact']:
            by_trial={}
            for label,keys in [('changes',fields(demands)),('all',fields(words))]:
                _,q,d=projection(ws,keys,subject)
                counts[label+'/'+subject+'/'+d['before']]+=1
                by_trial[label]=dict(state=d['before'],request=d['requests'],issued=d['issued'])
            item['questions'][subject]=by_trial
        trials.append(item)
    return dict(coverage=counts,records=trials)
def limits():
    # Later order common to two different earlier orders. The local maps
    # stay fixed. For every possible later expression give all three records.
    masks=[('PMY',0,{'100':'010'}),('YMP',2,{'110':'000'})]
    def fixed(k,w,i,m):
        a=list(activity[k,w]);a[i]=m.get(a[i],a[i]);return tuple(a)
    for k,i,m in masks:assert fixed(k,old,i,m)==observed
    later=[]
    for shared in orders:
        table={w:[fixed(shared,w,i,m) for k,i,m in masks] for w in words}
        if all(x==y for x,y in table.values()):later.append(dict(order=shared,table=table))
    # Independent arbitrary output on one fixed line at each trial. The
    # choices below are one witness indexed by expression. No temporal
    # constancy is assumed. All unaltered values persist at their own places.
    vary={}
    for w in words:
        a,b=(activity[k,w] for k,i,m in masks)
        assert a[1]==b[1]
        both=(b[0],a[1],a[2])
        vary[w]=dict(ordinary=[a,b],shared=both)
        if w==old:assert both==observed
    return dict(earlier=masks,shared_new_orders=later,changing_reports=vary)
def main():
    t=observed
    ordinary=[(answer(k,'settled'),tuple(pulse[u] for u in activity[k,old])) for k in orders]
    initial=Reader(ordinary);requested=initial.consider()
    assert requested==(0,1,2)
    initial.answer({i:pulse[t[i]] for i in requested})
    assert initial.state=='contradiction'
    # Investigator's reopening, not part of Reader.
    ws=histories(t)
    resp=[]
    def apply(label,keys):resp.append(study(ws,label,keys))
    for w in words:
        for f in names:apply(w+'-'+f,[w+'-'+f])
        apply('whole '+w,fields([w]))
    apply('three changes',fields(demands))
    apply('no direct tests',[k for k in fields(demands) if k not in ('111-Y','010-P')])
    apply('every expression',fields(words))
    apply('two readings on P',['111-P','001-P'])
    apply('two readings on Y',['001-Y','010-Y'])
    compare=[comparison_only(ws,'Y','001','010'),comparison_only(ws,'P','111','001')]
    pairs=[]
    reduced=fields(demands)
    for bits in range(1<<len(reduced)):
        keys=[k for j,k in enumerate(reduced) if bits>>j&1]
        _,_,a=projection(ws,keys)
        if a['before']=='waiting':pairs.append(frozenset(keys))
    sets=[sorted(u) for u in pairs if not any(v<u for v in pairs)]
    print(json.dumps(dict(plan=design,old=t,initial=initial.state,alternatives=ws,
                    openings=resp,comparisons=compare,irreducible=sets,
                    limits=limits(),survey=survey()),sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()

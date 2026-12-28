"""Reading reports about a past enquiry. No new recipient receives our forecasts."""
import sys,hashlib,itertools,json
from pathlib import Path
from copy import deepcopy
home=Path(__file__).resolve().parent
sys.path[:0]=[str(home),str(home/'earlier')]
import attempts as ab
import alternative as independent
from selected import checked
checked('sense.py')
from sense import Receptor,PulseFile
if not __debug__:raise RuntimeError('Keep assertions enabled')
sha=lambda name:hashlib.sha256((home/name).read_bytes()).hexdigest()
plan=sha('Before-the-order.txt')
assert plan=='609c84c3d9b3bf3fc6bf45a455cb4d6ebeaf6d9652e808748764588bbf373923'
assert sha('earlier/past.json')=='c70dbaddc8fbd2bac507792a7d49b68d770c013391182b43efc3e78a89fb908c'
old=json.loads((home/'earlier/past.json').read_text())
table=[170,170,170]+[0]*6+[85]
def from_set(available,place):
    # No original question, record of attempts, order, answer to place,
    # or previous expectation is an input.
    terms=independent.lend(available,independent.close(available,'derive'),place)[0]
    return independent.decide(terms),sorted(terms)
def inspect(page,a):
    # Return the state of what each new contact had while it was in progress.
    reports=[]
    for step in page:
        s=a.act()
        assert ab.clean(s)==step[0]
        if s['ask'] is None:continue
        r,i=from_set(ab.table(a),s['ask'])
        assert r==s['predict'] and i==ab.clean(sorted(s['premises']))
        a.hear(step[1])
        reports.append([s['ask'],r,step[1]])
    return reports
def archive():
    entries=[]
    for n,c in enumerate(ab.originals):
        public,pages=c['record']
        a=ab.Ada(public,'derive')
        for day,(opening,steps) in enumerate(pages,1):
            a.start(*opening)
            reports=inspect(steps,a)
            entries.append(dict(row=n,instance=c['index'],piece=day,recovered=reports))
    return entries
def small(change,off,values):
    a=ab.Ada(table,'derive')
    a.start(ab.R,1)
    list_of_answers=[]
    for turn in range(3):
        if turn==0 and change:
            a.mute=frozenset({(1,ab.A,ab.R,-1,-1)})
        if off:
            method=a.borrow
            a.borrow=lambda k: method(k) if k==a.target else ([],[])
        s=a.act()
        if off:del a.borrow
        a.mute=frozenset()
        if turn==2:
            assert s['ask'] is None
            list_of_answers.append(dict(work=s))
        else:
            k=s['ask']
            assert k in (ab.A,ab.B)
            got=values[k]
            ordinary,terms=from_set(ab.table(a),k)
            if off:assert s['predict'] is None and not s['premises']
            else:assert s['predict']==ordinary and ab.clean(sorted(s['premises']))==terms
            list_of_answers.append(dict(available=ab.table(a)[-1],work=s,received=got,
                          usual_prediction=ordinary,usual_bases=terms))
            a.hear(got)
    return a,dict(suppress_A_for_opening=change,omit_expectation=off,history=list_of_answers,final=ab.snap(a))
def pairs():
    data=[]
    for values in itertools.product([0,1,None],repeat=2):
        result=[small(i,j,values) for i in (False,True) for j in (False,True)]
        for a,r in result:
            assert not ab.diff(result[0][0],a)
        for (_,x),(_,y) in (result[:2],result[2:]):
            for i,j in zip(x['history'],y['history']):
                assert {k for k in set(i['work']) if i['work'][k]!=j['work'][k]}<={'predict','premises'}
        for a,r in result[::2]:
            m,n,z=[x['work'] for x in r['history']]
            assert m['predict']==0 and n['predict']==int(values[m['ask']]==1)
            if not r['suppress_A_for_opening']:
                assert ab.pipe([table,[2,1],*values])==ab.clean([None,m,n,z])
        data.append(dict(values_at_A_B=values,runs=[r for a,r in result],all_end_states_equal=True))
    return data
def sensors(volts):
    # One step per completed exchange forced by this caller. Giving these
    # devices an aligned cadence and a common start is an extra assumption.
    f=PulseFile(1)
    holding=Receptor('hold',period=len(volts))
    last=Receptor('instant',period=len(volts))
    for v in volts:
        f.step(v)
        h=holding.step(v)
        l=last.step(v)
    return dict(voltage=volts,pulses=f.copyout(),held=h,last=l)
def contact(reports):
    assert all(m in (0,1) for k,p,m in reports)
    marks=sensors([9*m for k,p,m in reports])
    requests=[sensors([9*int(k==j) for k,p,m in reports]) for j in range(9)]
    # For comparison, take an external source listing the exact same
    # voltages, with the recipient and her requests disconnected.
    for rec in (marks,*requests):
        external=tuple(rec['voltage'])
        assert sensors(list(external))==rec
    return dict(reports=reports,returns=marks,outward=requests)
def paired(label,first,second):
    assert sorted((k,m) for k,p,m in first)==sorted((k,m) for k,p,m in second)
    a,b=map(contact,(first,second))
    compare={}
    for k in ['pulses','held','last']:
        compare[k]=dict(returns_differ=a['returns'][k]!=b['returns'][k],
                  distinct_contacts=[j for j in range(9) if a['outward'][j][k]!=b['outward'][j][k]])
    return dict(source=label,streams=[a,b],differences=compare,external_duplicate_same=True)
def evidence(data):
    item=next(x for x in data if x['values_at_A_B']==(1,1))
    output=[]
    for r in item['runs']:
        output.append([[x['work']['ask'],x['work']['predict'],x['received']] for x in r['history'][:-1]])
    trials=[paired('A or B',output[0],output[2]),paired('prediction switch',output[0],output[1])]
    for case in old['same']:
        entries=[]
        for q in case['forecasts']:
            a=ab.Ada(case['public'],'derive')
            a.start(q['withhold'],case['final_rows'][-1][-1])
            r=inspect(case['trials'][str(q['withhold'])],a)
            assert r==q['reports'] and ab.table(a)==case['final_rows']
            entries.append((a,r))
        assert not ab.diff(entries[0][0],entries[1][0])
        trials.append(paired(case['source'],entries[0][1],entries[1][1]))
    return trials
if __name__=='__main__':
    records=pairs()
    print(json.dumps(dict(plan=plan,public=table,pairs=records,contacts=evidence(records),
                          archive=archive()),sort_keys=True,indent=1))

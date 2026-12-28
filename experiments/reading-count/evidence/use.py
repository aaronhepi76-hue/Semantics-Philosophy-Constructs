"""Do the reported forecasts and the earlier entries have the same subsequent effect?"""
from pathlib import Path
from copy import deepcopy as copy
from hashlib import sha256
from itertools import product
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from comparisons import Ada,raw,public,main,open_table
design=sha256((here/'Before-changing-the-use.txt').read_bytes()).hexdigest()
assert design=='520623b8ab733076881c133fe36b1ad755f693c951fc1725f2737ddb48c1a269'
pre=json.loads((here/'comparisons.json').read_text())
def invert(v):
    return None if v is None else 1-v
def after_B(v=1):
    a=open_table(main)
    for k,x in ((0,v),(1,0)):
        assert a.act()['ask']==k
        a.hear(x)
    return a

def extend(a):
    out=[]
    while a.target is not None:
        e=a.act()
        out.append(e)
        if e['ask'] is not None:a.hear(0)
    return out

def summary(seq):
    return [[s['ask'],s['forecast'],s['predict'],sorted({t[-1] for t in s['grounds']})] for s in seq]
def edit(a):
    # Reverse just these two conditions for predicting C before its return.
    for pair,g in [((1,1,3),25),((1,3,9),17)]:
        assert (g,1) in a.links[pair]
        a.links[pair]=tuple((h,b if h!=g else 1-b) for h,b in a.links[pair])
def intervene():
    a=after_B()
    working=copy(a)
    normal=extend(working)
    early=open_table(main)
    early.act();early.hear(1)
    early.mute=frozenset((0,i,early.r,-1,-1) for i in (0,4,5,6,7))
    printed=early.act()
    early.mute=frozenset()
    early.hear(0)
    assert printed['forecast'] is None and vars(a)==vars(early)
    assert extend(early)==normal
    edited=copy(a)
    edit(edited)
    assert raw(a)==raw(edited)
    changed=extend(edited)
    assert normal[0]['predict']==0 and changed[0]['predict']==1
    assert normal[1:]==changed[1:] and vars(working)==vars(edited)
    # Erase only the earlier value, keep the fact of trying A.
    deficient=copy(a)
    for ax,i,j in [(0,a.r,0),(1,0,a.r)]:
        for t in (deficient.known,deficient.light): t[ax][i]&=~(1<<j)
    deficient.build()
    none=after_B(None)
    assert vars(deficient)==vars(none)
    missing=extend(deficient)
    assert missing==extend(none) and missing[-1]['forecast']==0
    # Late cut only. Leave both original values and the conditional row proposals for other uses intact where possible.
    e=copy(a)
    for q in (3,4):
        assert e.act()['ask']==q
        e.hear(0)
    old=e.consider()
    assert old==normal[2]
    e.mute=frozenset((0,i,e.r,51,1) for i in (0,4,5,6,7))
    cut=e.consider()
    assert old['forecast'] is None and cut['forecast']==0
    return dict(original=summary(normal),no_early_use=printed,reversed_relations=summary(changed),
                altered_fields=[k for k in changed[0] if changed[0][k]!=normal[0][k]],
                new_terms=changed[0]['premises'],initially_missing_or_erased=summary(missing),
                late=old,suppress_late_pieces=cut)

def change_history():
    cases=[]
    for i,j in product(range(4),range(5)):
        rows=list(main)
        chars=list(rows[i])
        chars[j]=str(1-int(chars[j]))
        rows[i]=''.join(chars)
        a=open_table(rows)
        seq=[]
        for k,value in [(0,1),(1,0),(3,None)]:
            s=a.act();seq.append(s)
            if s['ask']!=k or value is None:break
            a.hear(value)
        valid=([t['ask'] for t in seq]==[0,1,3] and seq[1]['forecast']==1 and
               seq[2]['forecast'] is None)
        cases.append(dict(change=[i+1,'ABRCI'[j]],prefix=summary(seq),same=valid,
                          grounds=seq[-1]['grounds'] if valid else None,
                          premises=seq[-1]['premises'] if valid else None))
    return cases
def complement():
    records=[]
    for sample in pre['trials']:
        a=Ada([255-i for i in pre['initial']],'derive')
        a.start(2,0)
        out=[]
        for original,*v in sample['course']:
            s=a.act()
            assert s['menu']==original['menu'] and s['ask']==original['ask']
            for k in ['predict','forecast']:
                assert s[k]==invert(original[k])
            for k in ['grounds','premises']:
                def recode(t):
                    ax,i,g,b,x=t
                    return (ax,i,g,1-b if 0<=g<16 else b,1-x)
                assert sorted(s[k])==sorted(map(recode,original[k]))
            out.append(s)
            if v:a.hear(invert(v[0]))
        records.append(dict(first=invert(sample['first']),third=invert(sample['third']),course=summary(out)))
    return records
def study():
    return dict(plan=design,uses=intervene(),history=change_history(),complement=complement())
if __name__=='__main__':print(json.dumps(study(),indent=1,sort_keys=True))

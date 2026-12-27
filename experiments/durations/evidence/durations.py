"""The investigator's interventions on isolated copies after reading step 3.
PulseFile does not ask any questions, receive labels or undergo training."""
from copy import deepcopy
from pathlib import Path
from itertools import product
import sys,json
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from recorder_check import PulseFile, digest
plan = digest('Before-changing-a-duration.txt')
prior = digest('recorder.json')
assert plan == '2227984e710096144e008c7b6f0040c13c9c75c35b8814252deb7d1191850279'
assert prior == 'b2e87e483b503f66b7bf7adc33f36a6eca67472e56f5c55b6ce74e3b0a9da23f'
history = json.loads((here/'recorder.json').read_text())
voltages = {(row['start'], row['route'], row['end']):
            [step['input'] for step in row['steps']] for row in history['histories']}

def until_change(inputs):
    f = PulseFile(6)
    for values in inputs[:3]:
        f.step(*values)
    return f

def finish(f, inputs):
    written = f.copyout()[0]
    for values in inputs[3:]:
        f.step(*values)
    rows, since = f.copyout()
    assert rows[:len(written)] == written and since == 0
    return rows[len(written):]

def changed_entries(original, altered):
    assert len(original) == len(altered) == 2
    changes = []
    for step, ((x, rows), (y, other)) in enumerate(zip(original,altered),4):
        assert x == y == 1 and len(rows) == len(other) == 2
        assert rows[0] == other[0] and rows[0][0] in (1,2)
        for (i,v,a),(j,w,b) in zip(rows,other):
            assert (i,v) == (j,w)
            if a != b:
                assert abs(a-b) == 1
                changes.append((step,i,a,b))
    return changes

def check(start,route,end):
    contrary = 'lowest earlier' if start=='highest earlier' else 'highest earlier'
    feed = voltages[start,route,end]
    control = voltages[contrary,route,end]
    assert feed[1:] == control[1:]
    p = until_change(feed)
    q = until_change(control)
    assert p.rows != q.rows and p.ages[4:] == list(reversed(q.ages[4:]))
    baseline = finish(deepcopy(p), feed)
    results = []
    variants = [('untouched',(),False),('swap present',(4,5),False),
                ('rows only',(),True),('both',(4,5),True),
                ('just first',(4,),False),('just second',(5,),False),
                ('restore',(),False)]
    for name,edited,copyrows in variants:
        f = deepcopy(p)
        if name=='restore':
            f.ages[4:]=q.ages[4:]
            f.rows=deepcopy(q.rows)
            assert vars(f)==vars(q)
            f.ages[4:]=p.ages[4:]
            f.rows=deepcopy(p.rows)
            assert vars(f)==vars(p)
        for i in edited:
            f.ages[i]=q.ages[i]
        if copyrows:
            f.rows=deepcopy(q.rows)
        if name=='both':
            assert vars(f)==vars(q)
        before = dict(lengths=tuple(f.ages),rows=f.copyout()[0])
        pair = finish(f,feed)
        altered = changed_entries(baseline,pair)
        assert sorted(i for step,i,a,b in altered)==list(edited)
        for step,i,a,b in altered:
            assert (a,b)==(p.ages[i]+step-4,q.ages[i]+step-4)
        if name=='both':
            assert pair == finish(deepcopy(q),control)
        results.append(dict(arm=name,before=before,added=pair,changes=altered))
    return dict(start=start,route=route,end=end,unchanged_input=feed[3:],variants=results)

if __name__=='__main__':
    results = [check(start,route,end) for start,route,end in voltages
               if start!='together' and route!='direct']
    assert len(results)==8
    print(json.dumps(dict(plan_sha256=plan,recorder_results_sha256=prior,cases=results),
                     sort_keys=True,indent=1))

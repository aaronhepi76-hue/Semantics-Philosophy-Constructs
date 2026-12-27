"""Independent examination of changes to earlier receptions.
The location of each contribution is retained only by the examiner."""
from pathlib import Path
from itertools import product
from collections import Counter
from hashlib import sha256
import json, sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from first import digest, collect
from receiving import blank, step, EMPTY
plan=digest('Before-equal-histories.txt')
assert plan=='0f5507f747e3fcab2643e71cf4355dae91d6fb92ceeafcb7eda5e03ba4da7fa1'
assert digest('receiving.py')=='827632639810541f46e4e8f92556c236b42b4d41d0d426cb09160fa300e63043'
# Four courses with 1 for present. Examination only.
COMMON={'low first':('1001','0101','0110'),
        'high first':('1001','1100','0110'),
        'divide one':('1001','1000','0110'),
        'combine both':('0000','1001','0110')}

def unmarked(pattern):
    return tuple(tuple(int(v)*2 for v in line) for line in pattern)

def edit(inputs, occasion, value):
    t, i = occasion
    assert inputs[t][i] != 0 and value in (1,3)
    changed = list(inputs)
    changed[t] = inputs[t][:i]+(value,)+inputs[t][i+1:]
    return tuple(changed)

def destinations(pattern, occasion):
    # Follow a single old effect forward. Its multiplicity can exceed one.
    t,i = occasion
    loc = Counter([i])
    for prev, later in zip(pattern[t:],pattern[t+1:]):
        starts = [j for j in range(len(later)) if prev[j]=='0' and later[j]=='1']
        after = Counter()
        for place, copies in loc.items():
            if later[place]=='1':
                after[place]+=copies
            else:
                for j in starts:
                    after[j]+=copies
        loc=after
    return loc

def examine(pattern, keep=False):
    inputs=unmarked(pattern)
    baseline=collect(inputs)
    width=len(inputs[0])
    final=baseline[-1]
    prediction=[[] for i in range(width)]
    rows=[]
    checks=0
    for t,line in enumerate(inputs):
        for i,v in enumerate(line):
            if not v:continue
            loc=destinations(pattern,(t,i))
            for j,count in loc.items():
                prediction[j].extend([(t,i)]*count)
            if t==len(inputs)-1:continue
            for new in (1,3):
                outcome=collect(edit(inputs,(t,i),new))[-1]
                for j,(n,total) in enumerate(outcome['after']):
                    n0,total0=final['after'][j]
                    assert n==n0 and total-total0==(new-2)*loc[j]
                    if loc[j]:
                        assert final['registered'][j]=='equal'
                        assert outcome['registered'][j]==('above' if new==1 else 'below')
                    else:
                        assert outcome['registered'][j]==final['registered'][j]
                checks+=1
                if keep:
                    rows.append(dict(step=t+1,contact=i,substitute=new,arrivals=sorted(loc.elements()),
                                     registered=outcome['registered'],after=outcome['after']))
    for j,events in enumerate(prediction):
        assert (len(events),sum(inputs[t][i] for t,i in events))==final['after'][j]
    if keep:
        return dict(original=baseline,edits=rows,
                    prior_steps_used=[[(t+1,i) for t,i in entries] for entries in prediction])
    return checks

def all_moves():
    matrix=[]
    for w in range(1,7):
        counts=Counter()
        patterns=tuple(''.join(x) for x in product('01',repeat=w))
        for before,now in product(patterns,repeat=2):
            disappeared = sum(v=='1' and x=='0' for v,x in zip(before,now))
            appeared = sum(v=='0' and x=='1' for v,x in zip(before,now))
            base=unmarked((before,now))
            earlier=step(blank(w),base[0])[1]
            main=step(earlier,base[1])[1]
            # Change one prior strength at a time and measure its effect.
            influences=[]
            for i,x in enumerate(base[0]):
                if not x:continue
                prior=step(blank(w),edit(base,(0,i),3)[0])[1]
                seen=step(prior,base[1])[1]
                row=set(j for j in range(w) if seen[j]!=main[j])
                influences.append(row)
                assert row == (set([i]) if now[i]=='1' else
                               {j for j in range(w) if before[j]=='0' and now[j]=='1'})
            incoming=Counter(j for row in influences for j in row)
            separate=all(len(row)<=1 for row in influences) and all(a<=1 for a in incoming.values())
            complete=(separate and all(row for row in influences) and len(incoming)==now.count('1'))
            assert separate == (disappeared*appeared<=1)
            assert complete == (disappeared==appeared and disappeared<=1)
            counts['complete' if complete else 'partial' if separate else 'combined or divided']+=1
        assert sum(counts.values())==4**w
        matrix.append(dict(width=w,results=counts))
    return matrix

def main():
    named={k:examine(pattern,True) for k,pattern in COMMON.items()}
    for k,summary in named.items():
        last=summary['original'][-1]
        assert last['registered']==('quiet','equal','equal','quiet')
        assert last['after']==(EMPTY,(3,6),(3,6),EMPTY)
        first=2 if k=='combine both' else 1
        change=[r['arrivals'] for r in summary['edits'] if r['step']==first and r['substitute']==3]
        assert change=={'low first':[[1],[2]],'high first':[[2],[1]],
                        'divide one':[[1,2],[]],'combine both':[[1,2],[1,2]]}[k]
    states=tuple(''.join(p) for p in product('01',repeat=3))
    paths=edits=0
    for pattern in product(states,repeat=4):
        edits+=examine(pattern)
        paths+=1
    other={k:examine(pattern,True) for k,pattern in {
      'gap':('10','00','10'),
      'unaffected':('11001','00111'),
      'divide and reunite':('100','011','100')}.items()}
    print(json.dumps(dict(plan=plan,named=named,other=other,moves=all_moves(),
                          four_steps=dict(histories=paths,edits=edits)),indent=1,sort_keys=True))

if __name__=='__main__':
    main()

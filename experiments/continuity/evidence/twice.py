"""Two successive transitions. All planned changes are made by the examiner.
The original paired receiver is unchanged. A stage number never enters it."""
from pathlib import Path
from itertools import product,permutations
from collections import Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest
import paired

plan=digest('Before-changing-every-quality.txt')
assert plan=='543ce59a9ea2b641af4e7de7f7ef869e5f3b018d0235840ce4613e815306fba7'
BASE=(3,3, 1,1, 1,1, 3,3)
IDENTITY=(0,1,2,3)
CHANGED=(3,0)
RETURN=(0,3)
OUTER=(0,3)
MIDDLE=(1,2)


def events(levels,ends,twice=False):
    first=((0,levels[:2]),(3,levels[2:4]))
    mid=((0,(0,0)),(1,levels[4:6]),(3,(0,0)),(2,levels[6:8]))
    last=((ends[0],(0,0)),(3,(2,2)),(ends[1],(0,0)),(0,(2,2)))
    return (first*2 if twice else first),mid,last


def run(levels=BASE,ends=(1,2),twice=False,perm=IDENTITY,back=False,record=False):
    state=paired.blank(4)
    log=[]
    for stage in events(levels,ends,twice):
        for j,pair in stage:
            for q in ((1,0) if back else (0,1)):
                signal=(q,perm[j],pair[q])
                state=paired.change(state,signal)
                if record:
                    log.append(dict(delivered=signal,reception=state))
    field,held=state
    assert all(p==(None,None) for p in held)
    seen=[dict(pitch=where,qualities=tuple(v[perm[where]] for v in field[1]),
               both=field[2][perm[where]],
               quantities=tuple(s[0][perm[where]] for s in field[0])) for where in OUTER]
    return (seen,state,log) if record else seen


def direction(seq):
    return 'above' if sum(seq)<2*len(seq) else 'below' if sum(seq)>2*len(seq) else 'equal'


def expected(levels,ends,twice):
    output=[]
    for pitch,via in zip(OUTER,ends[::-1]):
        j=via-1
        entries=[(levels[2*j+q],)*(2 if twice else 1)+(levels[4+2*j+q],) for q in range(2)]
        present=tuple(direction(seq) for seq in entries)
        output.append(dict(pitch=pitch,qualities=present,both=present==('below','below'),
                           quantities=tuple((len(seq)+1,sum(seq)+2) for seq in entries)))
    return output


def influence(ends):
    baseline=run(ends=ends)
    rows=[]
    for start in range(0,8,2):
        for what in [(0,),(1,),(0,1)]:
            newer=list(BASE)
            for q in what:
                newer[start+q]=2
            seen=run(tuple(newer),ends)
            changed=[r['pitch'] for old,r in zip(baseline,seen) if old!=r]
            place=(0,3,1,2)[start//2]
            correct=3 if ends[0]==1+start//2%2 else 0
            assert changed==[correct]
            target=next(r for r in seen if r['pitch']==correct)
            assert all((x!='equal')==(q in what) for q,x in enumerate(target['qualities']))
            rows.append(dict(changed_at=place,aspects=what,now=seen,affected=changed))
    return rows


def rival_uses(ends):
    # Alternative references assessed on paper, outside the receiver.
    output=[]
    for pitch,via in zip(OUTER,ends[::-1]):
        start=BASE[2*(via-1)]
        mid=BASE[4+2*(via-1)]
        fixed=BASE[2*OUTER.index(pitch)]
        output.append(dict(pitch=pitch,first=direction((start,)),last=direction((mid,)),
                     same_pitch=direction((fixed,)),both=direction((start,mid))))
    return output


def main():
    selected={}
    states=[]
    permutations_tried=0
    for name,ends in [('across',(1,2)),('back',(2,1))]:
        row={}
        for repetitions in (False,True):
            seen,state,log=run(ends=ends,twice=repetitions,record=True)
            for p in permutations(IDENTITY):
                for back in (False,True):
                    assert run(ends=ends,twice=repetitions,perm=p,back=back)==seen
                    permutations_tried+=1
            row['double beginning' if repetitions else 'ordinary']=dict(now=seen,state=state,trace=log)
            if not repetitions:states.append(state)
        row['edits']=influence(ends)
        row['rivals']=rival_uses(ends)
        selected[name]=row
    assert states[0]==states[1]
    assert [r['both'] for r in selected['across']['double beginning']['now']]==[False,True]
    assert [r['both'] for r in selected['back']['double beginning']['now']]==[True,False]
    count=0
    for values in product((1,2,3),repeat=8):
        for ends,twice in product([(1,2),(2,1)],(False,True)):
            assert run(values,ends,twice)==expected(values,ends,twice)
            count+=1
    print(json.dumps(dict(plan=plan,selected=selected,
         same_complete_ordinary_state=(states[0]==states[1]),all_cases=count,
         renamed_and_delivery_order=permutations_tried),indent=1,sort_keys=True))
if __name__=='__main__':
    main()

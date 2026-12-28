"""Plan 18. Separate value, earlier source, influence and a description
of the influence. Investigators impose all choices and interruptions."""
from pathlib import Path
from itertools import product
from collections import Counter
from typing import NamedTuple
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from erase import Use
from partial import Record, GAP
from refine import output

FIRST={'a':0,'ab':1,'ba':0}
LINKS=tuple(product(('receipt','removal'),(0,1)))


def computations(allow_reading,allow_grant):
    log={**FIRST}
    if allow_reading:
        log['aab']=0
    direct=Record('ab',log).packet()
    other=Use(FIRST,allow_grant)
    # The erasure operation has no route from the extra receipt.
    return {w:(output(direct,w),other.apply((w,))) for w in ('aab','ab','aabb')}


class Signal(NamedTuple):
    value:int
    ancestry:tuple


def fork(packet,tag):
    return Signal(packet.value,packet.ancestry+(tag,))


def formation(gate,disturbed=None):
    answers=computations(True,True)['aab']
    inputs={name:Signal(bit,(('made',name),))
            for name,bit in zip(('receipt','removal'),answers)}
    stream=[]
    for name,branch in LINKS:
        sig=fork(inputs[name],('delivery',name,branch))
        if disturbed==(name,branch):
            sig=Signal(1-sig.value,sig.ancestry)
        stream.append(sig)
    # Only the signal that was actually connected passes this step.
    written=fork(stream[gate],('filed','aab'))
    unaffected=Signal(1,(('separate','ab'),))
    return written,unaffected


def path_of(sig):
    return tuple(q[1:] for q in sig.ancestry if q[0]=='delivery')


def forego(amount,report,path,route=True):
    # A separate supply of power for the switch is a designer grant.
    if path is None:
        return GAP
    if route and report in path:
        return 'withheld'
    return ('ab','ba')[amount]


def begin():
    comparisons=[]
    for actual,grant in product((False,True),repeat=2):
        pair=computations(actual,grant)
        assert pair['aab']==(0 if actual else GAP,0 if grant else GAP)
        assert pair['ab']==(1,1) and pair['aabb']==(GAP,1 if grant else GAP)
        comparisons.append((actual,grant,pair))
    formed=[formation(i) for i in range(4)]
    assert len(set(sig.value for sig,u in formed))==1
    assert len(set(path_of(sig) for sig,u in formed))==4
    deposit('18-prior.json',dict(computations=comparisons,ordered_links=LINKS,
                                 signals=formed))
    return formed


def experiments(start):
    cases=[]
    # For the lost-route control there is one identical accessible state.
    # The gate and histories belong outside the downstream recipient.
    erased={(sig.value,unrelated,tuple(computations(True,True)['aab']),'aab')
            for sig,unrelated in start}
    assert len(erased)==1
    for i,(sig,unrelated) in enumerate(start):
        actual=path_of(sig)
        same_calculation=path_of(start[i^1][0])
        other_calculation=path_of(start[i^2][0])
        for j,report in enumerate(LINKS):
            # Directly contrast a change before delivery with the report
            # received only after the record was formed.
            first,unused=formation(i,report)
            value_changed=first.value!=sig.value
            controls=dict(normal=forego(sig.value,report,actual),
                   same_source_other_delivery=forego(sig.value,report,same_calculation),
                   other_source=forego(sig.value,report,other_calculation),
                   descriptive_copy_only=forego(sig.value,report,actual,False),
                   lost=forego(sig.value,report,None),
                   no_report=forego(sig.value,None,actual),
                   restored=forego(sig.value,report,actual),
                   separate=forego(unrelated.value,report,path_of(unrelated)),
                   recomputation=computations(True,True)['aab'])
            coarse=report[0]==actual[0][0]
            assert (controls['normal']=='withheld')==value_changed==(i==j)
            assert (controls['same_source_other_delivery']=='withheld')==(i^1==j)
            assert (controls['other_source']=='withheld')==(i^2==j)
            assert controls['descriptive_copy_only']==controls['no_report']=='ab'
            assert controls['lost']==GAP and controls['separate']=='ba'
            assert controls['normal']==controls['restored']
            cases.append(dict(original=i,report=j,depends=value_changed,
                   after_early_change=first,coarse_alarm=coarse,acts=controls))
    assert sum(c['coarse_alarm']!=c['depends'] for c in cases)==4
    assert sum(c['depends'] for c in cases)==4
    deposit('18-uses.json',dict(common_lost_state=next(iter(erased)),panel=cases))
    print('crossed reports',Counter(c['acts']['normal'] for c in cases))


def form(old,attachment,other=None):
    # Any new contribution that supplies the answer is tracked separately.
    if attachment is None:
        attachment=other
    return old[attachment] if attachment is not None else GAP


def separate():
    words=['ab','ba']
    log=dict(ab=1,ba=0)
    before=[]
    for j in (0,1):
        acts=[form(words,j),form(words,1-j),form(words,None),form(words,j),
              form(words,None,j)]
        before.append(dict(attachment=j,formed=acts,compatible=words))
    deposit('18-formed.json',before)
    used=[]
    for row in before:
        j=row['attachment']
        external=words[j]
        offered=[log.get(w,GAP) for w in row['formed']]
        assert offered==[1-j,j,GAP,1-j,1-j]
        used.append(dict(index=j,access=offered,supplied_later=log[external],
                         two_possible=sorted(set(log.values()))))
    deposit('18-retrieved.json',used)


if __name__=='__main__':
    experiments(begin())
    separate()

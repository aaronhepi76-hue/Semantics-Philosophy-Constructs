"""Recover an old use from a continuing effect. The receiver functions get
candidate spellings, stock, frames and returned bits. Never the old gate."""
from pathlib import Path
from itertools import product
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from partial import GAP
from erase import residue
from more import basic,extra,outside,Provisional
from same import read,make

FIRST=('a','B')
NEXT=('aa','BB')
LATER=('baa','BBB')


def expanded(u):
    return [u[:i]+p+u[i:] for i in range(len(u)+1) for p in basic]


def outlets(name,raw,stock,history,gate,now):
    # The hidden operation. Each period selects a signal BEFORE setting
    # up the corresponding contact. Limit: no hidden output spelling
    # goes to the separate receiver that will recover the past.
    a=residue(raw[gate],stock)
    b=residue(raw[now],stock)
    acts=make(a,FIRST),make(b,NEXT)
    return acts,[history[w] for w in acts]


def derive(raw,stock):
    return [residue(w,stock) for w in raw]


def apply(w,cap,supply):
    if cap is not None and len(w)>cap:
        return GAP
    return supply(w)


def compare(earlier,received,calibration,fixed):
    # Candidate i concerns the previous signal. Candidate j concerns
    # the current one. Correlate by the designer-supplied continuity.
    prior,now=calibration
    value=received
    links=[]
    for i,j in product(range(len(prior)),repeat=2):
        if fixed and i!=j:
            continue
        if earlier!=GAP and prior[i]!=GAP and earlier!=prior[i]:
            continue
        if value!=GAP and now[j]!=GAP and value!=now[j]:
            continue
        links.append((i,j))
    return links


def keep(derived,links):
    return tuple(dict.fromkeys(derived[i] for i,j in links))


def issue(kept):
    return [make(w,LATER) for w in kept]


def permitted(answers):
    if not answers:
        return '!'
    return answers[0] if len(set(answers))==1 else GAP


def public_conditions(raw,stock,probes,direct,cap,two,fixed):
    forms=derive(raw,stock) if not direct else raw
    calibrated=[[apply(make(w,context),cap,probes) for w in forms] for context in (FIRST,NEXT)]
    links=compare(*two,calibrated,fixed)
    return dict(forms=forms,calibrated=calibrated,links=links,kept=keep(forms,links))


def preparations():
    old,worlds=read()
    model=Provisional()
    for w,bit in old:
        model.hear(w,bit)
    stock=model.stock[:]
    all_records=[]
    for name,history in worlds.items():
        laws=basic if name=='plain' else basic+(extra,)
        def take(w):
            return history[w] if w in history else outside(w,laws)
        assert all(take(w)==outside(w,laws) for w in history)
        for pair in product(expanded('aB'),expanded('bA')):
            for reverse in (False,True):
                raw=pair[::-1] if reverse else pair
                assert all(w in dict(old) and dict(old)[w]==0 for w in raw)
                for gate,changed in product((0,1),repeat=2):
                    present=gate^changed
                    acts,two=outlets(name,raw,stock,history,gate,present)
                    assert two[0]==0
                    def offer(direct=False,cap=6,bits=two,fixed=True):
                        return public_conditions(raw,stock,take,direct,cap,bits,fixed)
                    modes=dict(fixed=offer(),may_change=offer(fixed=False),
                          no_live=offer(bits=(two[0],GAP)),
                          no_reduction_limited=offer(direct=True),
                          no_reduction=offer(direct=True,cap=None),
                          other_now=offer(bits=(two[0],1-two[1])))
                    normal=modes['fixed']['kept']
                    switched=tuple(reversed(modes['fixed']['forms'])) if len(normal)>1 else (
                        modes['fixed']['forms'][1-modes['fixed']['forms'].index(normal[0])],)
                    assert len(modes['may_change']['kept'])==len(modes['no_live']['kept'])==2
                    assert len(modes['no_reduction_limited']['kept'])==2
                    packet={k:issue(s['kept']) for k,s in modes.items()}
                    packet['switch']=issue(switched)
                    copied=two[:]
                    copied[1]^=1
                    packet['after_copy_change']=issue(normal)
                    packet['restore']=issue(normal)
                    # Include the counterfactual influence of changing the
                    # earlier gate before the first call. It alters the
                    # spelling even where the reply agrees.
                    exchange,opposite=outlets(name,raw,stock,history,gate^1,present^1)
                    assert acts[0]!=exchange[0] and two[0]==opposite[0]
                    assert (two[1]!=opposite[1])==(name=='extended')
                    assert all(w not in history for seq in packet.values() for w in seq)
                    all_records.append(dict(world=name,raw=raw,old=gate,current=present,
                            sent=acts,received=two,intervention=[exchange,opposite],
                            components=modes,copy=copied,later=packet))
    deposit('22-before.jsonl.gz',all_records)
    return all_records


def finish(ready):
    receipts=[]
    totals=Counter()
    for h,row in enumerate(ready):
        name=row['world']
        laws=basic if name=='plain' else basic+(extra,)
        source=lambda w:outside(w,laws)
        true=source(make(row['raw'][row['old']],LATER))
        panel={k:[source(w) for w in seq] for k,seq in row['later'].items()}
        controls={k:permitted(a) for k,a in panel.items()}
        v=controls['fixed']
        assert controls['restore']==controls['after_copy_change']==controls['no_reduction']==v
        assert all(apply(w,6,source)==GAP for w in row['later']['fixed'])
        if name=='extended':
            assert controls['switch']!=v==1-controls['other_now']
            assert controls['may_change']==controls['no_live']==controls['no_reduction_limited']==GAP
            assert (true==v)==(row['old']==row['current'])
        else:
            assert v==true==controls['switch']==controls['may_change']==controls['no_live']==0
            assert controls['other_now']=='!'
        totals[(name,row['old']==row['current'],true==v,len(panel['fixed']))]+=1
        receipts.append(dict(index=h,correct_old_result=true,panel=panel,common=controls))
    deposit('22-after.jsonl.gz',receipts)
    print('world, actually stable, matches earlier use, candidates',totals)


if __name__=='__main__':
    finish(preparations())

"""Finite checks on two existing components. No questions or answers
enter either receiver. Use Python 3.10+ with assertions enabled.
"""
from pathlib import Path
from hashlib import sha256
from itertools import product
from copy import deepcopy
from collections import defaultdict
import sys, json, csv, io

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run without -O.')
assert sha256((HERE/'original/sense.py').read_bytes()).hexdigest() == (
    'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287')
assert sha256((HERE/'Before-the-checks.txt').read_bytes()).hexdigest() == (
    '8e6fb0fe672d84db23927e8d63fa97a8b2238825108b6017f742951fef91ee68')
sys.path.insert(0,str(HERE/'original'))
from sense import Receptor, PulseFile

# Apparatus settings at the middle opportunity. Only connected and erase
# enter the first component. Only actual delivered levels enter the second.
# name -> (request, physical connection, erase without read, delivery)
CASES = {
    'Continue':   (False,False,False,'none'),
    'Block':      (True, False,False,'none'),
    'Lost':       (True, True, False,'none'),
    'Copy':       (False,False,False,'old'),
    'Fresh':      (True, True, False,'current'),
    'Erase':      (False,False,True,'none'),
    'Substitute': (True, True, False,'old'),
}

def compact(xs):
    return ''.join(str(x) for x in xs)

def form(flags):
    # One high only, at the first place in each selected group of four.
    return tuple(v for f in flags for v in (f,0,0,0))

def file_state(p):
    return (tuple(p.states),tuple(p.ages),p.since,tuple(p.rows),p.threshold)

def run(case,inputs,trace=False):
    physical=Receptor(kind='hold',period=4)
    recorder=PulseFile(1)
    request,connected,erase,route=CASES[case]
    log=[]
    sent=[]
    first=None
    middle=None
    for t,high in enumerate(inputs,1):
        # The apparatus, not the detector, determines which contact is tried.
        raw=physical.step(9*high, connect=(connected if t==8 else True),
                          erase=(erase and t==8))
        delivery=None
        if t==4:
            first=delivery=raw
        elif t==8:
            delivery=first if route=='old' else raw if route=='current' else None
        elif t==12:
            delivery=raw
        if delivery is not None:
            assert recorder.step(9*delivery) is None
            sent.append(delivery)
        if t==8:
            middle=(tuple(vars(physical).items()),file_state(recorder))
        if trace:
            # Independent snapshots, no feedback into the two procedures.
            log.append(dict(update=t,voltage=9*high,
                    request=request if t==8 else t in (4,12),
                    connect=connected if t==8 else True,
                    erase=erase and t==8,read=raw,delivered=delivery,
                    detector=deepcopy(vars(physical)),recorder=deepcopy(vars(recorder))))
    return tuple(sent),middle,file_state(recorder),log

def expect(case,f,a,b):
    # Investigator's alternative derivation after the physical run.
    if case in ('Continue','Block'):
        return (f,int(a or b))
    if case in ('Lost','Erase'):
        return (f,b)
    if case=='Copy':
        return (f,f,int(a or b))
    if case=='Fresh':
        return (f,a,b)
    if case=='Substitute':
        return (f,f,b)
    raise ValueError(case)

def check_messages():
    compressed={}
    counts=defaultdict(int)
    equality={}
    allcases=list(CASES)
    for bits in product((0,1),repeat=12):
        flags=tuple(int(any(bits[i:i+4])) for i in (0,4,8))
        counts[flags]+=1
        for case in allcases:
            sent,mid,end,_=run(case,bits)
            assert sent==expect(case,*flags)
            assert end[1][0]==next((j for j,x in enumerate(sent[::-1]) if x!=sent[-1]),len(sent))
            for state,signature in [(mid[1],sent[:-1]),(end,sent)]:
                assert equality.setdefault(state,signature)==signature
            sample=(sent,mid,end)
            assert compressed.setdefault((flags,case),sample)==sample
    assert len(compressed)==8*len(CASES)
    def partition(what,flags):
        out=defaultdict(list)
        for case in allcases:
            key=[]
            for f in flags:
                sent,mid,end=compressed[f,case]
                key.append({'first_component_at_8':mid[0],
                            'recorder_at_8':mid[1],
                            'recorder_at_12':end,
                            'recorded_messages':sent}[what])
            out[tuple(key)].append(case)
        return list(out.values())
    grouped={name:{item:partition(item,flags) for item in (
                 'first_component_at_8','recorder_at_8','recorder_at_12','recorded_messages')}
             for name,flags in [('all_dark',[(0,0,0)]),('over_all_variations',list(counts))]}
    return dict(light_sequences=sum(counts.values()),runs=len(CASES)*sum(counts.values()),
        groups=grouped,block_patterns=[dict(light=compact(f),concrete_sequences=counts[f],
           delivered={c:compact(compressed[f,c][0]) for c in allcases}) for f in counts])

def representative_traces():
    return [dict(case=c,light=compact(f),updates=run(c,form(f),True)[-1])
            for f in product((0,1),repeat=3) for c in CASES]

def tabulate():
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(['case','F','A','B','requested_at_8','read_at_8','delivered_at_8',
                'mark_after_8','age_after_8','since_after_8','all_deliveries',
                'rows_after_12','age_after_12','since_after_12'])
    for flags in product((0,1),repeat=3):
        for c in CASES:
            sent,_,_,log=run(c,form(flags),True)
            mid,late=log[7], log[-1]
            w.writerow([c,*flags,mid['request'],mid['read'],mid['delivered'],
                      mid['detector']['charge'],mid['recorder']['ages'][0],
                      mid['recorder']['since'],' '.join(map(str,sent)),
                      json.dumps(late['recorder']['rows']),late['recorder']['ages'][0],
                      late['recorder']['since']])
    return s.getvalue()

# A different presentation. One call per supplied elementary point.
def changes(bits,initial=None):
    recorder=PulseFile(1)
    if initial is not None:
        recorder.step(9*initial)
    skip=len(recorder.rows)
    for value in bits:
        recorder.step(9*value)
    rows=recorder.rows[skip:]
    levels=tuple(edges[0][1] for gap,edges in rows)
    return levels,file_state(recorder)

def independent_changes(bits):
    return tuple(x for prev,x in zip((0,)+bits,bits) if prev!=x)

def observe_levels():
    checked=refinements=0
    for size in range(1,9):
        for bits in product((0,1),repeat=size):
            outcomes=changes(bits)
            assert outcomes[0]==independent_changes(bits)
            assert sum(outcomes[0])==sum(x and (not i or not bits[i-1])
                                        for i,x in enumerate(bits))
            for m in (2,3,5):
                split=tuple(v for x in bits for v in (x,)*m)
                new=changes(split)
                assert new[0]==outcomes[0] and new[1]!=outcomes[1]
                refinements+=1
            # Retaining only successive changed levels must leave the same changes.
            assert changes(independent_changes(bits))[0]==outcomes[0]
            checked+=1
    examples={}
    for key in ('011110','0110110','00111100','01010','01110','0110','011','111'):
        bits=tuple(map(int,key))
        levels,state=changes(bits)
        examples[key]=dict(rows=state[3],remaining=state[2],changes=compact(levels),
                           rises=sum(levels))
    # Same line if the source went dark or the path was blocked.
    beam=(0,1,1,1,0)
    interrupted=(0,1,0,1,0)
    open_path=(1,1,1,1,1)
    cover=(1,1,0,1,1)
    def contact(source,path):
        return tuple(a*b for a,b in zip(source,path,strict=True))
    observed=contact(beam,cover)
    unmasked=contact(interrupted,open_path)
    assert observed==unmasked==(0,1,0,1,0)
    assert changes(observed)==changes(unmasked)
    assert changes(beam)!=changes(observed)
    # Discard the intervening point from both histories, giving equal traces.
    assert changes(beam[:2]+beam[3:])==changes(observed[:2]+observed[3:])
    initial={str(v):compact(changes((1,1,1),v)[0]) for v in (None,0,1)}
    return dict(input_sequences=checked,stretched_copies=refinements,
                interruption=[dict(source=compact(src),path=compact(path),
                                   contact=compact(contact(src,path)),
                                   changes=compact(changes(contact(src,path))[0]))
                              for src,path in [(beam,open_path),(beam,cover),(interrupted,open_path)]],
                examples=examples,initial_high_record_when_preceded_by=initial)

def packet_comparison():
    return [dict(history=compact(u),changes=compact(changes(u)[0]),
                 rises=sum(changes(u)[0])) for u in [(0,),(0,0),(0,1),(0,0,1)]]

def main():
    if sys.argv[1:]==['--traces']:
        value=representative_traces()
    elif sys.argv[1:]==['--table']:
        print(tabulate(),end='')
        return
    elif not sys.argv[1:]:
        value=dict(explanation='Examiner records only. No lamp interpretation was supplied.',
                   messages=check_messages(),levels=observe_levels(),
                   arrivals=packet_comparison())
    else:
        raise SystemExit('Options are --traces and --table')
    print(json.dumps(value,indent=2,sort_keys=True))

if __name__=='__main__':
    main()

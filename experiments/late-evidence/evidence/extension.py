"""Investigator checks on the late evidence. Standard Python 3.10+.
The unchanged PulseFile receives just one five-wire input at each step.
This file, including every physical interpretation, is outside it.
"""
from collections import defaultdict
from hashlib import sha256
from itertools import product, permutations
from pathlib import Path
import sys, json, csv, io

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Assertions must be enabled.')
assert sha256((HERE/'PulseFile.py').read_bytes()).hexdigest() == (
    '421d88dbaf76337a66ea7885d98fe5c86d470b3bd4c6e01449739ad9495c6f99')
sys.path.insert(0, str(HERE))
from PulseFile import PulseFile


def word(xs):
    return ''.join(map(str, xs))


def compact(record):
    return tuple(''.join((word(block[:2]),word(block[2]))) for block in record)


def textkey(seq):
    return ' / '.join(f'{x[:2]} {x[2:]}' for x in seq)


def events(key):
    for block in key:
        yield int(block[0])
        yield int(block[1])
        yield [int(b) for b in block[2:]]


def wire(x, last, hold):
    old1,oldl,oldr = (last[i] if hold else 0 for i in (1,3,4))
    if type(x) is int:
        return (1,x,0,oldl,oldr)
    return (0,old1,1,*x)


def deliver(key, hold=False, saved=None):
    p=PulseFile(5)
    last=(0,)*5
    if saved is not None:
        assert vars(p)==saved['initial']
    history=[]
    for i,x in enumerate(events(key)):
        bits=wire(x,last,hold)
        # Recover the single or pair without reading any earlier signals.
        assert bits[0]+bits[2]==1
        assert (bits[1] if bits[0] else list(bits[3:]))==x
        w=[9*z for z in bits]
        answer=p.step(*w)
        assert answer is None
        if saved is not None:
            call=saved['calls'][i]
            assert call['arguments']==w and call['returned'] is None
            assert call['state']==json.loads(json.dumps(vars(p)))
        last=bits
        history.append((tuple(p.states),tuple(p.ages),p.since,tuple(p.rows)))
    return history


def physical():
    # Independent enumeration of elementary lamp/shutter states at each
    # instant. There are four instants and two possible fixed wirings.
    seen=defaultdict(set)
    count=0
    for left in ('first','second'):
        for row in product(((0,0),(0,1),(1,0),(1,1)),repeat=4):
            lamp,shutter=zip(*row)
            samples=word([int(l and a) for l,a in row])
            key=[]
            for t in (0,2):
                pair=word(shutter[t:t+2])
                key.append(samples[t:t+2]+(pair if left=='first' else pair[::-1]))
            seen[tuple(key)].add((left,word(lamp[2:])))
            count+=1
    assert count==512
    return dict(seen)


def permitted(key):
    # A different calculation using flash implies open in all encounters.
    out=set()
    for order in ((0,1),(1,0)):
        if all(x[i]=='0' or x[2+order[i]]=='1' for x in key for i in (0,1)):
            x=key[-1]
            lamps=[(x[i],) if x[2+order[i]]=='1' else ('0','1') for i in (0,1)]
            for states in product(*lamps):
                out.add(('first' if order[0]==0 else 'second',word(states)))
    return out


def lefts(options):
    return '/'.join(sorted({u for u,l in options}))


def lamps(options):
    return '/'.join(sorted({l for u,l in options}))


def used_by_step(snapshot):
    # Fixed width/threshold across examples. Old rows are appended to,
    # never consulted in forming the next row.
    return snapshot[:3]


def inspect(history):
    before,after=history[-2:]
    draw=after[-1][len(before[-1]):]
    assert after[-1][:len(before[-1])]==before[-1] and len(draw)==1
    return draw[0]


def invert(snapshot):
    # Recover one previous state of the thresholded recorder as an examiner.
    levels,ages,gap,rows=snapshot
    last_l=list(levels)
    last_a=[a-1 for a in ages]
    if gap:
        return levels,tuple(last_a),gap-1,rows
    elapsed,updates=rows[-1]
    for pos,value,previous in updates:
        assert levels[pos]==value and ages[pos]==1
        last_l[pos]=1-value
        last_a[pos]=previous
    return tuple(last_l),tuple(last_a),elapsed-1,rows[:-1]


def verify_examples(traces,held,world):
    start=((0,)*5,(0,)*5,0,())
    for mode in (traces,held):
        for key,history in mode.items():
            for old,new in zip([start]+history[:-1],history,strict=True):
                assert invert(new)==old
    line1=('1010','0010')
    line17=('0110','0010')
    line3=('0010','0010')
    group=(line1,line3,line17)
    assert len({inspect(traces[key]) for key in group})==1
    assert [traces[k][-2][1][1] for k in group]==[4,5,3]
    assert [lamps(world[k]) for k in group]==['00/01','00/01/10','00/10']
    a,b=('1010','0001'),('1011','0001')
    assert used_by_step(traces[a][-1])==used_by_step(traces[b][-1])
    assert inspect(traces[a])!=inspect(traces[b])
    assert [lamps(world[k]) for k in (a,b)]==['00/10','00/01/10']
    assert used_by_step(held[a][-1])!=used_by_step(held[b][-1])
    assert len({used_by_step(traces[k][-1]) for k in [('1010','0011'),('1001','0011')]})==1
    results={}
    for k in (*group,a,b):
        results[textkey(k)]={
            'lamps_only_as_deduced_by_inspector':lamps(world[k]),
            'step_fields_before':used_by_step(traces[k][-2]),
            'step_fields_after':used_by_step(traces[k][-1]),
            'last_row':inspect(traces[k]),'last_row_holding_idle':inspect(held[k])}
    return results


def rows_summary(key,history):
    before,after=history[-2:]
    return {'levels_before_and_pair': (before[0], key[1][2:]),
            'live_before_and_pair':(used_by_step(before),key[1][2:]),
            'live_before_without_pair':used_by_step(before),
            'last_row':inspect(history),
            'live_after':used_by_step(after),
            'live_after_with_last_row':(used_by_step(after),inspect(history)),
            'complete_record_after':(after[-1],after[2])}


def agreement(keys, traces, world):
    observations=defaultdict(lambda:defaultdict(list))
    for k in keys:
        for name,value in rows_summary(k,traces[k]).items():
            observations[name][value].append(k)
    summary={}
    for name, groups in observations.items():
        result={'distinct_values':len(groups)}
        for fact,project in [('lamp_sets',lamps),('wiring_sets',lefts)]:
            disagreements=[g for g in groups.values() if len({project(world[k]) for k in g})>1]
            result['groups_disagreeing_on_'+fact]=len(disagreements)
            if disagreements:
                pair=next((x,y) for g in disagreements for x,y in product(g,repeat=2)
                          if project(world[x])!=project(world[y]))
                result['example_for_'+fact]=[[textkey(k),project(world[k])] for k in pair]
        summary[name]=result
    return summary


def multitime_check():
    # Independent check at three sample times with two encounters.
    orders=list(permutations(range(3)))
    visible=defaultdict(set)
    for order in orders:
        for events in product(((0,0),(0,1),(1,0),(1,1)),repeat=6):
            pairs=[]
            for offset in (0,3):
                pair=[None]*3
                light=[]
                for t,(l,o) in enumerate(events[offset:offset+3]):
                    pair[order[t]]=o
                    light.append(l*o)
                pairs.append((tuple(light),tuple(pair)))
            visible[tuple(pairs)].add((order,tuple(l for l,o in events[3:])))
    for both,out in visible.items():
        compatible=[a for a in orders if all(not lights[t] or report[a[t]]
                        for lights,report in both for t in range(3))]
        lights,report=both[1]
        by_rule=set()
        for a in compatible:
            poss=[(lights[t],) if report[a[t]] else (0,1) for t in range(3)]
            by_rule.update((a,l) for l in product(*poss))
        assert by_rule==out
        count_off={3-sum(l) for a,l in out}
        assert count_off==set(range(sum(report)-sum(lights),4-sum(lights)))
    return {'physical_histories':6*4**6,'visible_sequences':len(visible)}


def main():
    selected=[compact(json.loads(line)) for line in (HERE/'deliveries.jsonl').read_text().splitlines()]
    originals=[rec for name in ('pulses','further-pulses')
               for rec in json.loads((HERE/(name+'.json')).read_text())]
    assert len(originals)==len(set(selected))==len(selected)==26
    replay={key:deliver(key,saved=record) for key,record in zip(selected,originals)}
    world=physical()
    assert set(selected)<=world.keys()
    all_blocks=[word(t) for t in product((0,1),repeat=4)]
    for key in product(all_blocks,repeat=2):
        assert permitted(key)==world.get(key,set())
    traces={key:deliver(key) for key in sorted(world)}
    assert all(traces[k]==h for k,h in replay.items())
    held={key:deliver(key,hold=True) for key in traces}
    bothdark=[k for k in traces if k[1][:2]=='00']
    earlier=defaultdict(set)
    for key,out in world.items():
        earlier[key[0]].update(a for a,b in out)
    for key in bothdark:
        age=traces[key][-2][1]
        first_light=age[1]
        high={2:'left',5:'right'}[age[3]]
        # Only on the 24 supplied dark cases the past had one open path.
        if key in selected[:24]:
            if first_light==5: where={'first','second'}
            else:
                assert first_light in (3,4)
                where={'first'} if (first_light==4)==(high=='left') else {'second'}
            assert where==earlier[key[0]]
    r={}
    for label,keys in (('original24',selected[:24]),('original26',selected),
                       ('all_two_darks',bothdark),('extended',list(traces))):
        r[label]=dict(sequences=len(keys),ordinary=agreement(keys,traces,world),
                      idle_held=agreement(keys,held,world),
                      different_last_row=sum(inspect(traces[k])!=inspect(held[k]) for k in keys))
    grouped=defaultdict(set)
    for k,h in traces.items():
        grouped[(k[0][2:],k[1])].add(inspect(h))
    r['last_row_when_only_first_two_lights_vary']={
        'groups':len(grouped),'groups_with_differences':sum(len(g)>1 for g in grouped.values())}
    r['three_sample_times']=multitime_check()
    r['specific_cases']=verify_examples(traces,held,world)
    r['step_inversions_checked']=2*len(traces)*6
    assert r['extended']['ordinary']['live_before_and_pair']['groups_disagreeing_on_lamp_sets']==0
    assert r['extended']['ordinary']['live_after']['groups_disagreeing_on_lamp_sets']>0
    assert r['extended']['ordinary']['live_after_with_last_row']['groups_disagreeing_on_lamp_sets']==0
    assert r['extended']['idle_held']['live_after']['groups_disagreeing_on_lamp_sets']==0
    assert r['last_row_when_only_first_two_lights_vary']['groups_with_differences']==0
    r['physical_histories']=512
    r['comment']='These are investigator deductions, never provided to PulseFile.'
    if sys.argv[1:]==['--table']:
        out=io.StringIO()
        w=csv.writer(out,lineterminator='\n')
        w.writerow(['line','earlier_light','earlier_pair','new_light','late_pair','age_light_at_5',
                    'age_left_at_5','age_right_at_5','assigned_last_row','holding_idle_last_row',
                    'inspector_earlier_left','inspector_final_possible_lamps'])
        for i,k in enumerate(selected,1):
            a=traces[k][-2][1]
            w.writerow([i,k[0][:2],k[0][2:],k[1][:2],k[1][2:],a[1],a[3],a[4],
                        json.dumps(inspect(traces[k])),json.dumps(inspect(held[k])),
                        '/'.join(sorted(earlier[k[0]])),lamps(world[k])])
        print(out.getvalue(),end='')
    else:
        print(json.dumps(r,sort_keys=True,indent=2))


if __name__=='__main__':
    main()

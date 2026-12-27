"""Probe a previous two-reader procedure. The examiner supplies local reports."""
from pathlib import Path
from dataclasses import asdict
from itertools import product
from collections import Counter
from hashlib import sha256
import json,sys
here=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Keep assertions on.')
assert sha256((here/'Before-the-shared-subject.txt').read_bytes()).hexdigest()==(
    '2d439ba6b31c4cfb584bcc67b199e8cbfd89f45f101e589711a39d6cfdff2c0c')
assert sha256((here/'earlier/pairs.py').read_bytes()).hexdigest()==(
    '21794def2ae600e5d5c42a869991de8f08980645b90d4a3d80f9c06628217f99')
sys.path.insert(0,str(here/'earlier'))
from pairs import UnifiedE2Presheaf,E1PairRecord

pairs=('ac','ad','bc','bd')
def raw(history):
    if isinstance(history,str):
        return tuple('?' if x=='?' else int(x) for x in history)
    return history

def records(levels,t):
    readings=raw(levels)
    result=[]
    for j,values in enumerate([readings[:2],readings[2:]]):
        relation='?' if '?' in values else 'same' if values[0]==values[1] else 'diff'
        status='partial_loss' if '?' in values else 'ok'
        if values==('?','?'):status='no_contact'
        result.append(E1PairRecord(str(j),t,values,relation,'init',status))
    return result

def possible(history):
    # Any one pair of contacts from different readers can be the overlap
    # provided they do not disagree on a common occasion.
    return sorted(x+y for i,x in enumerate('ab') for j,y in enumerate('cd',2)
           if all(row[i]==row[j] or '?' in (row[i],row[j]) for row in history))
def learn(history):
    m=UnifiedE2Presheaf()
    frames=[records(line,i) for i,line in enumerate(history)]
    try:
        layout=m.warmup_discover_topology(frames)
    except ValueError as err:
        return m,None,str(err)
    a,b=layout
    matches=[x+y for i,x in enumerate('ab') for j,y in enumerate('cd') if a[i]==b[j]]
    assert len(matches)==1
    return m,matches[0],None

def present(m,line):
    t=m.glue_step(records(line,0),0)
    return dict(regime=t.regime,possible=t.sections)

def example(early):
    states=tuple(raw(s) for s in early)
    m,pair,error=learn(states)
    result=dict(earlier=early,possible_pairs=possible(states),paired=pair,
                 retained_map=m.footprints,rejection=error)
    if pair:
        now='1001'
        altered={'ordinary':now}
        for i,label in enumerate('abcd'):
            altered['change_'+label]=now[:i]+str(1-int(now[i]))+now[i+1:]
            altered['omit_'+label]=now[:i]+'?'+now[i+1:]
        result['present']={k:dict(inputs=chars,**present(m,chars)) for k,chars in altered.items()}
        # The map, not any earlier samples, is now the retained arrangement.
        for label in 'abcd':
            cases=result['present']
            assert (cases['change_'+label]['regime']=='GLUING_OBSTRUCTION')==(label in pair)
            assert len(cases['omit_'+label]['possible'])==(1 if label in pair else 2)
        assert result['retained_map']==m.footprints
    return result

def examples():
    e={'ordinary_bc':example(['0000','1000','0110','0001']),
       'ordinary_ad':example(['0000','0100','1001','0010']),
       'coincidence':example(['0110','1111']),
       'separate_times':example(['1?00','11?0']),
       'only_zeros':example(['1?00','10?1']),
       'only_ones':example(['0?11','01?0']),
       'steady_shared_high':example(['0111','1110'])}
    assert e['ordinary_bc']['paired']=='bc' and e['ordinary_ad']['paired']=='ad'
    assert e['ordinary_bc']['present']['ordinary']['possible']==((1,0,1),)
    assert e['ordinary_ad']['present']['ordinary']['possible']==((0,1,0),)
    assert e['coincidence']['paired']=='ad' and e['coincidence']['possible_pairs']==['ad','bc']
    assert e['coincidence']['present']['change_a']['regime']=='GLUING_OBSTRUCTION'
    for key,expect in [('only_zeros','bc'),('only_ones',None),
                       ('steady_shared_high',None),('separate_times',None)]:
        assert e[key]['possible_pairs']==['bc'] and e[key]['paired']==expect
    return e

def exhaustive():
    total=Counter()
    allow=Counter()
    prior=list(product((0,1,'?'),repeat=4))
    for h in product(prior,repeat=2):
        admissible=possible(h)
        m,pair,_=learn(h)
        assert pair is None or pair in admissible
        label=('impossible' if not admissible else 'forced' if len(admissible)==1 else 'open')
        total[label+('_selected' if pair else '_no_pair')]+=1
        if len(admissible)==1:
            i,j=['abcd'.index(z) for z in admissible[0]]
            if all(x[i]=='?' or x[j]=='?' for x in h):
                allow['no_joint_reading_'+('selected' if pair else 'no_pair')]+=1
            if '?' not in h[0] and '?' not in h[1]:
                allow['complete_'+('selected' if pair else 'no_pair')]+=1
    return dict(all_patterns=sum(total.values()),classes=dict(total),
                subgroups_of_forced=dict(allow))
if __name__=='__main__':
    print(json.dumps(dict(named=examples(),two_step=exhaustive()),indent=2,sort_keys=True))

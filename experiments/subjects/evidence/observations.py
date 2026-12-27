"""Read-only tests of earlier receivers. All interpretations are external."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from copy import deepcopy
from collections import defaultdict
import json, sys, csv, io

HERE=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Keep assertions enabled.")
for file,expected in {
    'Before-the-checks.txt':'fc0ae2783a230bbe093f04a77789e904bbe66a18afe37b1403df33cc2a3439c5',
    'earlier/sense.py':'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287',
    'earlier/field.py':'90bd671365486fd7d13d0e164f2e0d4670da2fa4be5d3290d2780e5aad905688',
    'earlier/joints_exp1.py':'4058d665428a975f21fc8c87cc5bda2d7fe5c69f9bae84c8b9eff495e3586520',
    'earlier/published-exp1.json':'964c194cb7b0291ebbba5abbfde667e6d8454f23cb00aa8a9b999c31ec87dccd'
}.items():
    assert sha256((HERE/file).read_bytes()).hexdigest()==expected
sys.path.insert(0,str(HERE/'earlier'))
from sense import Receptor,PulseFile
from field import field
import joints_exp1 as old

def chain():
    cases=[]
    grouped={}
    for lamp,other,shutter,reverse in product((0,1),repeat=4):
        voltage=field(lamp,opening=shutter,dazzle=other)
        eye=Receptor(kind='instant',period=1)
        detector=eye.step(voltage)
        signal=detector^reverse
        p=PulseFile(1)
        p.step(9*signal)
        first=deepcopy(vars(p))
        nxt={}
        for extra in (0,1):
            q=deepcopy(p)
            k=len(q.rows)
            q.step(9*extra)
            nxt[extra]=dict(written=q.rows[k:],after=vars(q))
        room=lamp|other
        contact=room & shutter
        truth=dict(L=lamp,R=room,C=contact,S=signal)
        assert contact==detector and signal==p.last_values()[0]
        assert first==grouped.setdefault(signal,first)
        assert not nxt[signal]['written'] and nxt[1-signal]['written']
        cases.append(dict(other=other,open=shutter,reversed=reverse,truth=truth,
                    voltage=voltage,detector=vars(eye),recorder=first,further=nxt))
    summaries={}
    restrictions={
        'ordinary':lambda c:not c['other'] and c['open'] and not c['reversed'],
        'shared_room':lambda c:c['open'] and not c['reversed'],
        'possibly_covered':lambda c:not c['reversed'],
        'possibly_reversed':lambda c:True}
    for name,pick in restrictions.items():
        summaries[name]={s:{k:sorted({c['truth'][k] for c in cases if pick(c)
                   and c['truth']['S']==s}) for k in 'LRCS'} for s in (0,1)}
    return dict(rows=cases,what_follows_from_the_delivery=summaries)

class Reads(dict):
    def __init__(self,values):
        super().__init__(values)
        self.looked=[]
    def __getitem__(self,key):
        self.looked.append(key)
        return super().__getitem__(key)

def previous():
    # Source lines 26-335 reproduce the earlier complete first experiment.
    original=old.run_exp1()
    raw=(HERE/'earlier/published-exp1.json').read_text()
    assert json.loads(json.dumps(original))==json.loads(raw)
    assert json.dumps(original,sort_keys=True,indent=2)+'\n'==raw
    cases=[]
    for lamp,bg,other,sign,shift,bias in product((0,1),range(3),(0,1),
                                            (-1,1),(0,10),(0,1)):
        st={'lamp':lamp,'ambient':bg,'band2':other}
        wiring=(sign,shift,bias)
        cal=old.calibrate_exp1(*wiring)
        earlier=old.calibrate_exp1(sign,shift,0)
        raw=old.sense_exp1(st,*wiring)
        src=Reads(raw)
        setting=Reads(cal)
        assigned=old.observe_exp1(src,setting,'?')
        to_reader=Reads(assigned)
        downstream=old.reg_from_obs(to_reader)
        # Replace labels or fields separately, after the original use.
        variants={
            'history_key':old.reg_from_obs(dict(assigned,key=f'H_{lamp}_{bg}_{other}')),
            'counterfeit_key':old.reg_from_obs(dict(assigned,key=f'H_{1-lamp}_{bg}_{other}')),
            'other_name':old.reg_from_obs(dict(assigned,predicate='other')),
            'no_labels':old.reg_from_obs({'value':assigned['value']}),
            'other_value':old.reg_from_obs(dict(assigned,value=1-assigned['value']))}
        assert src.looked==['r1','r2'] and setting.looked==['inferred_polarity']
        assert to_reader.looked==['value']
        assert all(x==downstream^int(k=='other_value') for k,x in variants.items())
        assert assigned==old.observe_exp1({'r1':raw['r1'],'r2':raw['r2']},
                                          {'inferred_polarity':sign},'?')
        fixed=old.observe_exp1(raw,earlier,'?')
        assert cal['inferred_gain_fault_term']==bias
        assert fixed==assigned
        assert assigned['value']==(lamp|bias)
        cases.append(dict(lamp=lamp,background=bg,other=other,sign=sign,offset=shift,
                     added=bias,raw=raw,prior_calibration=earlier,calibrated_now=cal,
                     report_now=assigned,report_with_prior=fixed,
                     input_fields_read=src.looked,calibration_fields_read=setting.looked,
                     report_fields_read=to_reader.looked,recipient=downstream,
                     recipient_on_copies=variants))
    return dict(published_reproduced=True,rows=cases)

def screen():
    # Investigator's new shutter in the path from the named lamp only.
    # Room has 2*lamp + background, first contact 2*lamp*open + background.
    samples=[]
    for lamp,bg,shutter,sign,offset,bias in product((0,1),range(3),
                       (0,1),(-1,1),(0,10),(0,1)):
        st=dict(lamp=lamp*shutter,ambient=bg,band2=0)
        raw=old.sense_exp1(st,sign,offset,bias)
        # The calibration itself always has a direct, uncovered test path.
        setting=old.calibrate_exp1(sign,offset,bias)
        report=old.observe_exp1(raw,setting,'?')
        used=old.reg_from_obs(report)
        assert used==((lamp & shutter)|bias)
        samples.append(dict(lamp=lamp,open=shutter,background=bg,
                     room=2*lamp+bg,at_first=2*lamp*shutter+bg,at_second=bg,
                     sign=sign,offset=offset,added=bias,signal=raw['raw_pair'],value=used))
    return samples

def cross():
    cases=[]
    for initial,then,swapped in product(product((0,1),repeat=2),
                            product((0,1),repeat=2),(False,True)):
        p=PulseFile(2)
        p.step(*(9*v for v in initial))
        before=deepcopy(vars(p))
        final=then[::-1] if swapped else then
        p.step(*(9*v for v in final))
        new=p.rows[len(before['rows']):]
        recorded=[item[0] for row in new for item in row[1]]
        assert recorded==[i for i in range(2) if initial[i]!=final[i]]
        cases.append(dict(first_sources=initial,later_sources=then,exchange=swapped,
                 delivered=final,before=before,written=new,after=deepcopy(vars(p))))
    for c in cases:
        equiv=next(z for z in cases if z['first_sources']==c['first_sources']
                   and z['later_sources']==c['later_sources'][::-1]
                   and z['exchange']!=c['exchange'])
        assert equiv['after']==c['after'] and equiv['before']==c['before']
    return cases

def compact_csv(d):
    s=io.StringIO()
    w=csv.writer(s,lineterminator='\n')
    w.writerow(['lamp','other_light','shutter_open','reverse_signal','room_lit',
                'contact_lit','signal_high','level_in_recorder','entry_now',
                'new_entry_on_low','new_entry_on_high'])
    for t in d['rows']:
        z=t['truth']
        w.writerow([z['L'],t['other'],t['open'],t['reversed'],z['R'],z['C'],z['S'],
                    t['recorder']['states'][0],json.dumps(t['recorder']['rows']),
                    *(json.dumps(t['further'][i]['written']) for i in (0,1))])
    return s.getvalue()

if __name__=='__main__':
    if sys.argv[1:]==['--table']:
        print(compact_csv(chain()),end='')
    elif not sys.argv[1:]:
        print(json.dumps(dict(chain=chain(),old_pair=previous(),screen=screen(),
                              exchange=cross()),sort_keys=True,indent=2))
    else:
        raise SystemExit('Use no options or --table.')

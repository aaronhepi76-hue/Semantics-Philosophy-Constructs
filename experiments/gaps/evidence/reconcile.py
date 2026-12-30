"""Compare overlapping records and replay saved short witnesses on the old field."""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import F, blank, run, gap, send, build
from shifts import grid, signature


def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text())


def bits(values):
    return ''.join(str(int(v)) for v in values)


def recurrence():
    a,b=read('uses'),read('receipt_reference')
    shared=sorted(a['sequences'].keys()&b['repetitions'].keys())
    mask={c:bits(F(v)>0 for v in values) for c,values in a['mask_inputs']}
    assert len(shared)==4
    for c in shared:
        assert mask[c]==b['repetitions'][c]['retained_3']
        for who in 'AB':
            m=a['sequences'][c][who]
            result=b['repetitions'][c][who]
            for _,first,second in m['ordinary']+m['control']:
                assert bits((first[4],second[4]))==result['native']
            _,y,p,cy,cp=m['supplied_second_arrival'][0]
            assert [y,cy]==result['second_y'] and [p,cp]==result['second_supplied']
        for k,x,y,z,pre,after,tail in a['omissions_in_A'][c][:2]:
            ref=b['repetitions'][c]['A']['omissions'][str(k)]
            assert '1'+str(after)==ref[0]
            assert all(bits(row[-1])==ref[1] for row in tail)
    return {'factors':shared,'omissions_checked':2*len(shared)}


def positions():
    a,b,c=read('windows'),read('receipt_reference'),read('placement_reference')
    moved={w:bits((one[4],two[4])) for w,_,one,two in a['inside']}
    for w,answer in b['position_site_3_one_then_two'].items():
        assert moved[w]==answer
    shared={w:bits(answer) for previous,w,answer in c['moving_prior_weight_receipts']
            if previous=='1' and w in moved}
    assert shared==b['position_site_3_one_then_two']
    orders={','.join(row[:2]):row[2:] for row in a['orders']}
    orders.update({row[0]:row[1:3] for row in a['further_gap'] if row[0]=='3/4'})
    for k,values in orders.items():
        result=b['further_gaps_one_then_two'][k]
        assert bits(r[4] for r in values)==result['site_3']
        assert all(F(r[3])==F(result['y'])*r[2]/2 for r in values)
    return {'matched_positions':shared,'other_orders':list(orders)}


def groups():
    earlier=read('placement')
    second=read('placement_reference')
    for n,(record,ref) in enumerate(zip(earlier['history'],second['runs'],strict=True),3):
        assert ref['n']==n
        assert len(record['one_weight'])==len(ref['windows'])==n-2
        # Different physical starting tables. Compare only the final pulse consequence.
        vals=record['outlet']['uniform_fired1_forced3_conditional3']
        assert [r[2] for r in vals]==ref['test3']['forced']
        assert [r[3] for r in vals]==ref['test3']['conditional']
    return {'matched_outlet_consequences':n-2}


def preparations():
    states=[]
    for p in ('12','13','23'):
        for c,num in [(F(1,8),2),(F(1,5),4),(F(1,4),4),(F(1,3),2),(F(1,2),2),(F(3,4),2)]:
            for j in range(1,num+1):
                states.append(run(blank(3),['']*(4-j)+[p]*j+['',c]))
    for tail in ([''],['123',''],['12','13',''],['12','1'],['12','3']):
        states.append(run(blank(3),['']*(5-len(tail))+tail+[F(1,4)]))
    return states


def replay(x,word):
    s=build(3,[F(x),0,0])
    rows=[]
    for token in word.split():
        if '/' in token:
            s=gap(s,F(token))
        else:
            assert len(token)==3 and set(token)<={'L','M','H'}
            h,m=(tuple(i for i,k in enumerate(token,1) if k==v) for v in ('H','M'))
            s=send(s,h,m)
            rows.append(s.pulses)
    return rows


def trees():
    states=preparations()
    ref=read('pulse_reference')
    assert len(states)==ref['histories'] and len(set(states))==ref['distinct_states']
    tags={}
    total=0
    for key,p in ref['schedules'].items():
        cs=tuple(map(F,key.split())) if key!='ordinary' else ()
        assert grid(cs)[0]==p['h']
        tags[cs]=[signature(s,cs) for s in states]
        assert len(set(tags[cs]))==p['classes'][-1]
        for name,word in p['shortest'].items():
            left,right=[replay(q,word) for q in name.split(' vs ')]
            assert left[:-1]==right[:-1] and left[-1]!=right[-1]
            total+=1
    joint=set(zip(tags[(F(3,4),)],tags[(F(2,3),)],strict=True))
    assert len(joint)==ref['either_single_classes']
    return {'replayed_words':total,'matched_schedules':len(tags),'either':len(joint)}


if __name__=='__main__':
    print(json.dumps(dict(repetition=recurrence(),positions=positions(),groups=groups(),pulse_tree=trees()),
                     indent=2,sort_keys=True))

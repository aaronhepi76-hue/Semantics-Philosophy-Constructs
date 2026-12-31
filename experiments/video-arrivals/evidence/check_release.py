"""Join the independent checks to the archived full-field results with Python alone.

Reads the comparisons made by paired_rows.py. The normal replay regenerates
those independently and also checks the small scalar calculation and restart.
No large film is run here. See the README for the independent full replays.
"""
import hashlib
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from build import NAME,notebook
from paired_rows import CONTROLLED,CAMERA


def get(name):
    return json.loads((HERE/(name+'.json')).read_text())


def verify():
    src,nb=notebook()
    assert (HERE/(NAME+'.py')).read_text()==src
    nbfile=HERE/(NAME+'.ipynb')
    assert json.loads(nbfile.read_text())==nb
    assert len(nb['cells'])==1 and nb['cells'][0]['outputs']==[]
    report=get('paired_rows')
    assert report['old_counts_compared']==6985440
    for kind,filename,keys in (('controlled','pixels',CONTROLLED),('camera','camera',CAMERA)):
        for r in get(filename):
            item=r.get('result',r)
            clip=kind=='camera'
            row=report[kind][str(r['case'] if clip else r['tag'])]
            wires=['connected','isolated'] if clip else ['connected','separated','isolated']
            assert len(item['readings'])==len(wires)
            n=row['height']*row['width']
            for g,wire in enumerate(wires):
                reading=item['readings'][g]
                for k,name in enumerate(keys):
                    data=row[wire][name]
                    own=reading['totals'][k]
                    assert data['all']==[reading['arrival'][k],reading['exposed'][k],
                                         *own[1:],reading['same_last_changed_test'][k]]
                    equal=data['equal_categories']
                    assert equal['eligible']==n-own[0]
                    assert equal['counts']==reading['fixed_light'][k]
                    if not clip and k in (0,4):
                        ext=data['exterior']
                        prefix='minus_' if k else ''
                        assert ext['counts']==[*reading['received_outside'][k//4],
                            *reading[prefix+'exterior'][1:],reading['same_last_outside'][k//4]]
            # No wires precludes even one unequal arrival.
            for key in keys:
                assert not any(row['isolated'][key]['equal_categories']['counts'])
    band=get('band')
    wide=report['controlled']['uhd-06']['connected']
    for key,baseline in (('far_strip','exterior'),('far_from_minus','minus_exterior')):
        rec=wide[key]['exterior']
        narrow=band['checks'][baseline]
        assert rec['delivery_by_y']==[[narrow[k]['rows_with_arrivals'][0],narrow[k]['arrivals']]
                                      for k in ('above','below')]
        assert rec['counts'][:3]==[narrow['totals'][k] for k in
                                     ('arrivals','intermediate','changed_firing')]
        assert rec['counts'][1:]==[0]*8
    hd=report['controlled']['hd-09']['connected']['far_strip']['exterior']
    assert hd['counts']==[1859,660,540,0,360,360,300,60,60]
    assert hd['partition']==[1199,120,540]
    check=get('matched_camera')
    totals=[]
    both=[]
    for case,key in (('4','one'),('5','four')):
        entry=check[key]
        t=report['camera'][case]
        q=t['connected']['reverse']['equal_categories']
        assert entry['spacing']==t['s'] and entry['matched']==q['eligible']
        counts=[0]*9
        coordinates=set()
        for a in entry['addresses']:
            coordinates.add((a['x'],a['y']))
            arrived=a['changed_deliveries']>0
            exposed=a['exposed']>0
            fire=a['different_firing_times']>0
            diff=any(a['final_change_sixths'])
            usable=a['available']>=3 and len(set(a['final_change_sixths']))>1
            assert usable==a['usable'] and fire<=exposed<=arrived
            immediate=a['changed_immediate_bits']
            north=bool(immediate&2)
            row=[arrived,exposed,fire,a['changed_last'],diff,usable,immediate!=0,
                 north,north and not a['changed_last']]
            counts=[x+y for x,y in zip(counts,row)]
        assert counts==q['counts'] and counts[0]==len(coordinates)
        totals.append(counts)
        both.append(coordinates)
    assert sorted(map(tuple,check['in_both']))==sorted(both[0]&both[1])
    return dict(cell=hashlib.sha256(nbfile.read_bytes()).hexdigest(),rows=report['wiring_rows'],
                unchanged_counts=report['old_counts_compared'],columns=132,
                remote_4K=[wide[k]['exterior']['counts'] for k in ('far_strip','far_from_minus')],
                HD_09=hd['counts'],recorded_fixed_categories=totals,
                shared_arrival_addresses=len(check['in_both']))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    print(json.dumps(verify(),indent=2))

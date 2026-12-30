"""Verify the public counts with the Python standard library."""
from collections import Counter
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE/(name+'.json')).read_text())


def totals(records):
    rows=[(len(events),int(k),r) for k,events in records.items() for r in events]
    directional=Counter((r[i],r[i+1]) for _,_,r in rows for i in (1,5))
    table={}
    for key,pred in [
        ('live_both',lambda r:r[1]==r[5]==1),
        ('live_only_some_direction',lambda r:r[1]>r[2] or r[5]>r[6]),
        ('fixed_only_some_direction',lambda r:r[1]<r[2] or r[5]<r[6]),
        ('live_neither',lambda r:r[1]==r[5]==0),
        ('live_one',lambda r:r[1]+r[5]==1),
        ('live_any',lambda r:r[1]+r[5]>0)]:
        pairs=sorted((n,k,r) for n,k,r in rows if pred(r))
        table[key]=[len(set(k for _,k,r in pairs)),len(pairs),pairs[:1]]
    return len(rows),directional,table


def interval(v,seq):
    a,b=v['snapshot']
    assert [a['checkpoint'],b['checkpoint']]==list(seq)
    c=v['interval']
    assert all(b['highlights'][key]-a['highlights'][key]==val for key,val in c['highlights'].items())
    assert b['end']-a['end']==c['highlights']['cases']
    for x,y,z in zip(a['pairs'],b['pairs'],c['pairs'],strict=True):
        assert x['group']==y['group']==z['group']
        assert y['cases']-x['cases']==z['cases']==1179648
        for mode in ('birth','both'):
            assert all(y[mode][k]-x[mode][k]==v for k,v in z[mode].items())
            for entry in (x,y,z):
                r=entry[mode]
                assert sum(r[k] for k in ('neither','copies_only','departures_only','both'))==entry['cases']


def check_counts():
    rec=read('panel')
    d={int(k):v for k,v in read('distance').items()}
    contacts={int(k):v for k,v in read('contacts').items()}
    assert len(d)==rec['moved']['both']['departures_only_after_merger']==671
    assert len(contacts)==193 and {k:len(v) for k,v in contacts.items()}=={k:v for k,v in d.items() if v>0}
    assert sum(v==-1 for v in d.values())==478 and min(len(v) for v in contacts.values())==8
    assert sorted(k for k,r in contacts.items() if len(r)==8)==[14958,19147]
    total,dircounts,tab=totals(contacts)
    assert total==5125 and dircounts=={(0,0):6165,(1,0):2787,(1,1):964,(0,1):334}
    assert [v[:2] for v in tab.values()]==[[177,688],[188,2366],[104,327],[193,2062],[193,2375],[193,3063]]
    assert [(v[2][0][1],v[2][0][2][0]+1) for v in list(tab.values())[:5]]==[(14958,17),(19147,15),(8258,8),(14958,4),(14958,5)]

    r=read('survey')
    u=read('survey-next')
    interval(r,(29,35))
    interval(u,(35,41))
    assert r['snapshot'][1]==u['snapshot'][0]
    assert r['interval']['pairs'][4]['both']['copies_only']==289586
    assert r['interval']['pairs'][4]['both']['departures_only']==289594
    assert u['interval']['pairs'][4]['both']['copies_only']==290367
    assert u['interval']['pairs'][4]['both']['departures_only']==289765
    p=read('quiet')
    assert p['P']['elsewhere']==[] and p['P']['changed_inheritance']==[]
    assert p['Q']['elsewhere']==[[i,3,1,1,0,1] for i in (18,19,20)]
    assert p['Q']['changed_inheritance']==[['p',3,1,0],['r',1,1,0]]
    return rec,d,contacts


if __name__=='__main__':
    check_counts()
    print('Both intervals, placement panel, receipt distances and substitution counts agree.')

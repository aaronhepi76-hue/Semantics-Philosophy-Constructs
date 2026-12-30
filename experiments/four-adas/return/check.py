"""Check public counts. --full recomputes the entire fixed CPU panel."""
from substitute import *
import boundary
import quiet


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
        ('live_neither',lambda r:r[1]==r[5]==0)]:
        pairs=sorted((n,k,r) for n,k,r in rows if pred(r))
        table[key]=[len(set(k for _,k,r in pairs)),len(pairs),pairs[:1]]
    return len(rows),directional,table


def check(full):
    rec=read('panel')
    d={int(k):v for k,v in read('distance').items()}
    contacts={int(k):v for k,v in read('contacts').items()}
    assert len(d)==rec['moved']['both']['departures_only_after_merger']==671
    assert len(contacts)==193 and {k:len(v) for k,v in contacts.items()}=={k:v for k,v in d.items() if v>0}
    assert sum(v==-1 for v in d.values())==478 and min(len(v) for v in contacts.values())==8
    assert sorted(k for k,r in contacts.items() if len(r)==8)==[14958,19147]
    total,dircounts,tab=totals(contacts)
    assert total==5125 and dircounts=={(0,0):6165,(1,0):2787,(1,1):964,(0,1):334}
    assert [v[:2] for v in tab.values()]==[[177,688],[188,2366],[104,327],[193,2062]]
    assert [(v[2][0][1],v[2][0][2][0]+1) for v in list(tab.values())[:3]]==[(14958,17),(19147,15),(8258,8)]
    for k in (14958,19147,8258):
        assert test_key((k,d[k]))[1]==contacts[k]
    assert json.loads(json.dumps(quiet.report()))==read('quiet')
    v=read('survey')
    a,b=v['snapshot']
    assert [a['checkpoint'],b['checkpoint']]==[29,35]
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
    if full:
        data=compute()
        assert make_record(data)==rec
        assert candidates(data)==d
        assert run(d)==contacts
        assert boundary.report(data)==read('boundary')
    print('CPU panel fully replayed.' if full else 'Saved counts, example substitutions and closure checked.')
    print('GPU comparison with the private archive requires survey.py and the matching pins.')


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--full']):
        sys.exit('Run python3 -B check.py [--full], with assertions enabled.')
    check(bool(sys.argv[1:]))

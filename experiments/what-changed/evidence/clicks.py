"""Sections 1 and 2. Only step() is called to deliver a tick to a recipient."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product
from collections import Counter,defaultdict
from apparatus import (microphones,pairs,trial,SCENES,SHAPES,plan,record,sparse,
                       digest,encode,ZERO,END,openings)
from listener import Side,Totals


def observe(seq,shape):
    stream=microphones(seq,shape)
    sent=shape=='signed'
    recent=Side(sent)
    mean=Side(sent,'mean')
    total=Totals(sent)
    trace=[]
    for t,z in enumerate(stream):
        a=recent.step(z)
        b=mean.step(z)
        total.step(z)
        assert a is not None and b is not None
        assert len(a)==len(b)
        for (i,v,x),(j,w,y) in zip(a,b):
            assert (i,v)==(j,w)
            trace.append((t,i,v,x,y))
        if t==34:
            state=recent.state()
            mean_state=mean.state()
            totals=total.state()
    # Only now bring in the examiner's contributions to check every entry.
    prior=[[],[]]
    expected=[]
    for time,z in sorted(pairs(seq).items()):
        for i,v in enumerate(z):
            if v:
                history=prior[i]
                if not history:
                    msg=kind='first'
                else:
                    msg='rise' if v>history[-1] else 'fall' if v<history[-1] else 'level'
                    delta=v*len(history)-sum(history)
                    kind='above' if delta>0 else 'below' if delta<0 else 'equal'
                expected.append((time+5,i,v,msg,kind))
                history.append(v)
    assert expected==trace
    return dict(input=sparse(stream),reports=trace,totals_before=totals,
                latest_before=state,mean_before=mean_state,
                totals_after=total.state(),latest_after=recent.state(),
                mean_after=mean.state())


def one(shape):
    hist=[]
    f=6 if shape=='signed' else 2
    for a,b,x,y in product((18,20,22),(18,20,22),(1,2),(1,2)):
        seq=((a,(x,0)),(b,(0,y)))
        row=observe(seq,shape)
        left,right=row['totals_before'][2]
        assert right-left==f*(x-y)
        hist.append(dict(launch=[a,b],strength=[x,y],**row))
    def find(a,b,x,y):
        return next(r for r in hist if r['launch']==[a,b] and r['strength']==[x,y])
    base=find(20,20,2,1)
    for j,alt in enumerate([find(22,18,1,2),find(18,22,1,2)]):
        proj=lambda z:[(t,(l,r)[j]) for t,l,r in z['input'] if (l,r)[j]]
        assert proj(alt)==proj(base) and base['input']!=alt['input']
    return hist


def collisions(shape):
    # Two parts summing to four on either side. Or one 4 on each side.
    hist=[]
    for i,j in product((1,2,3),repeat=2):
        seq=((20,(i,j)),(20,(4-i,4-j)),(30,(2,2)))
        hist.append(dict(physical=seq,heard=observe(seq,shape)))
    seq=((20,(4,4)),(30,(2,2)))
    hist.append(dict(physical=seq,heard=observe(seq,shape)))
    assert all(r['heard']==hist[0]['heard'] for r in hist)
    return hist


def named(shape):
    cases={}
    moment=(650,650) if shape=='signed' else (214,214)
    for name in SCENES:
        r=observe(trial(name),shape)
        if 'reversed' not in name:
            assert r['totals_before'][2]==moment
        assert all(row[4]=='equal' for row in r['reports'][-2:])
        live=0 if name.startswith('A') else 1
        assert r['reports'][-2+live][3]==('fall' if 'reversed' in name else 'rise')
        assert r['reports'][-2+(1-live)][3]=='level'
        cases[name]=r
    for a,b in (('A','B'),('A reversed','B reversed')):
        for k in ('totals_before','totals_after','mean_before','latest_after'):
            assert cases[a][k]==cases[b][k]
        for k in ('input','latest_before'):
            assert cases[a][k]!=cases[b][k]
    return cases


def classify(shape):
    kinds=['left_only','right_only','both','two_totals','last_pair','two_means']
    groups={k:defaultdict(set) for k in kinds}
    count=Counter()
    save=[]
    for seq in openings():
        stream=microphones(seq,shape)
        r=observe(seq,shape)
        old=r['latest_before'][1]
        targets=tuple('first' if v is None else 'rise' if v<2 else
                      'level' if v==2 else 'fall' for v in old)
        mean=r['mean_before'][2]
        assert all((len(z),sum(z))==mean[j] for j in (0,1) for z in [[m[j] for _,m in seq if m[j]]])
        keys=(tuple(a[0] for a in stream),tuple(a[1] for a in stream),
              stream,r['totals_before'],old,mean)
        for k,t in zip(kinds,keys):
            groups[k][t].add(targets)
        save.append(dict(shape=shape,levels=[v for _,v in seq],input=r['input'],
                         before=r['reports'],latest=old,mean=mean,
                         moments=r['totals_before'][2],next_if_both_2=targets))
        count['pasts']+=1
        count['registrations']+=len(r['reports'])
    size={}
    for k,idx in groups.items():
        values=Counter(len(s) for s in idx.values())
        size[k]=dict(classes=len(idx),possible_messages=dict(values),
                     ambiguous=sum(n for q,n in values.items() if q>1))
    assert len(groups['both'])==4096 and size['both']['ambiguous']==0
    assert size['two_totals']['ambiguous']>0
    assert len(groups['two_means'])==256 and size['two_means']['ambiguous']>0
    assert len(groups['last_pair'])==16 and size['last_pair']['ambiguous']==0
    return dict(**count,record_classes=size),save


def main():
    data={'plan':plan('01')}
    readings=[]
    for shape in SHAPES:
        summary,table=classify(shape)
        data[shape]=dict(named=named(shape),one_each=one(shape),coincidence=collisions(shape),
                         summary=summary)
        readings.extend(table)
        print(shape,summary)
    assert all(a['before']==b['before'] for a,b in zip(readings[:4096],readings[4096:]))
    record('openings',readings,True)
    data['openings_sha256_unpacked']=digest(b''.join(encode(t)+b'\n' for t in readings))
    record('clicks',data)


if __name__=='__main__':
    main()

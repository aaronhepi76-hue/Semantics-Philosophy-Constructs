"""What enters the next registration? Copies and tests on wholly ordinary histories."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product
from copy import deepcopy
from collections import Counter,defaultdict
from apparatus import (microphones,trial,SCENES,SHAPES,plan,record,ZERO,END,openings,encode,digest)
from listener import Separate,Side

CUT=35 # observer time, not emission time
TREAT=('keep','other','clear')


def deliver(worker,seq,start=0):
    out=[]
    for t,m in enumerate(seq,start):
        changes=worker.step(m)
        assert changes is not None
        out.extend((t,*row) for row in changes)
    return out


def compare(past,z,average):
    if not z:
        return None
    if not past:
        return 'first'
    if average:
        d=z*len(past)-sum(past)
        return 'above' if d>0 else 'below' if d<0 else 'equal'
    return 'rise' if z>past[-1] else 'fall' if z<past[-1] else 'level'


def histories(seq):
    return [[row[i] for t,row in seq if row[i]] for i in range(2)]


def expected(past,probe,average=False):
    return [(CUT,j,x,compare(past[j],x,average)) for j,x in enumerate(probe) if x]


def copies(shape,name):
    seq=trial(name)
    source=microphones(seq,shape)
    assert source[CUT:]==microphones([(30,(2,2))],shape)[CUT:]
    past=histories(seq[:2])
    table={}
    for method in ('saved','replay'):
        before=Side(shape=='signed',method)
        heard=deliver(before,source[:CUT])
        assert before.ear.state()==Separate(shape=='signed').state()
        other=Side(shape=='signed',method)
        opposing=[tuple(reversed(v)) for v in before.record]
        deliver(other,opposing)
        assert other.last==before.last[::-1]
        left=[]
        for reg,memo in product(TREAT,repeat=2):
            w=deepcopy(before)
            if reg=='other':w.last=other.last.copy()
            if reg=='clear':w.last=[None,None]
            if memo=='other':w.record=opposing.copy()
            if memo=='clear':w.record=[ZERO]*len(before.record)
            assert w.ear.state()==before.ear.state()
            restored=deepcopy(w)
            restored.record=before.record.copy()
            restored.last=before.last.copy()
            assert restored.state()==before.state()
            back=deliver(restored,source[CUT:],CUT)
            out=deliver(w,source[CUT:],CUT)
            route=reg if method=='saved' else memo
            theory={'clear':[[],[]],'keep':past,'other':past[::-1]}[route]
            assert out==expected(theory,(2,2)) and back==expected(past,(2,2))
            left.append(dict(earlier_indications=reg,recording=memo,now=out,restored=back))
        table[method]=dict(at_cut=before.state(),earlier=heard,cross=left)
    assert table['saved']['at_cut']==table['replay']['at_cut']
    assert table['saved']['earlier']==table['replay']['earlier']
    return table


def product_check(shape):
    stats=Counter()
    groups=defaultdict(set)
    table=[]
    probes=list(product(range(4),repeat=2))
    inputs={p:microphones([(30,p)],shape)[CUT:] for p in probes}
    for seq in openings():
        material=microphones(seq,shape)[:CUT]
        past=histories(seq)
        versions=[Side(shape=='signed',m) for m in ('saved','replay','mean')]
        a,b,c=[deliver(w,material) for w in versions]
        assert a==b and versions[0].state()==versions[1].state()
        assert all(w.ear.state()==Separate(shape=='signed').state() for w in versions)
        stats['ordinary_prefixes']+=1
        responses=[]
        for probe in probes:
            # Fork the physical state after settling. Only the next incoming
            # numbers are different. The original lists are not mutated.
            reports=[]
            for original in versions:
                w=Side(shape=='signed',original.method)
                if w.record is not None:
                    w.record=original.record.copy()
                    w.last=original.last.copy()
                else:
                    w.sums=original.sums.copy()
                assert w.state()==original.state()
                reports.append(deliver(w,inputs[probe],CUT))
            x,y,z=reports
            assert x==y==expected(past,probe)
            assert z==expected(past,probe,True)
            assert all(a[0]==CUT for a in x)
            stats['pasts_and_probes']+=1
            stats['no_new_click']+=not any(probe)
            stats['observations']+=len(x)
            group=tuple(versions[0].last)
            if probe==(2,2):
                groups[group].add(tuple(a[3] for a in x))
            if probe==(0,0):
                assert x==y==z==[]
            responses.append(([r[3] for r in x],[r[3] for r in z]))
        table.append(dict(levels=[z for t,z in seq],same_as_replay=True,changes=responses))
    assert len(groups)==16 and all(len(x)==1 for x in groups.values())
    assert len(set.union(*groups.values()))==16
    assert stats==dict(ordinary_prefixes=4096,pasts_and_probes=65536,
                       no_new_click=4096,observations=98304)
    return table,dict(stats)


def varied(shape):
    # One actual earlier contribution at a time. Change the earlier 3
    # in A, then change the later 1 instead. Test left, right and both.
    lines=[]
    for first,last in product((1,2,3),repeat=2):
        seq=((20,(first,2)),(22,(last,2)),(30,(2,2)))
        streams=microphones(seq,shape)
        recent=deliver(Side(shape=='signed'),streams)
        mean=deliver(Side(shape=='signed','mean'),streams)
        assert recent[-2:]==expected(histories(seq[:2]),(2,2))
        assert mean[-2:]==expected(histories(seq[:2]),(2,2),True)
        for side in (0,1):
            for which in (0,1,2):
                v=list(seq)
                t,p=v[which]
                new=list(p)
                new[side]=1 if p[side]==3 else 3
                v[which]=(t,tuple(new))
                altered=deliver(Side(shape=='signed'),microphones(v,shape))
                assert all(a==b for a,b in zip(recent,altered) if a[1]!=side)
                assert recent[:2*which]==altered[:2*which]
        lines.append(dict(first=first,last=last,latest=recent,mean=mean))
    return lines


def main():
    data={'plan':plan('01'),'probes':list(product(range(4),repeat=2))}
    saved=None
    for shape in SHAPES:
        table,counts=product_check(shape)
        print(shape,counts,flush=True)
        if saved is None:
            saved=table
        else:
            assert saved==table
        data[shape]=dict(examples={n:copies(shape,n) for n in SCENES},
                         varied=varied(shape),counts=counts)
    record('probes',saved,True)
    data['probes_unpacked']=digest(b''.join(encode(t)+b'\n' for t in saved))
    record('use',data)


if __name__=='__main__':
    main()

"""Challenges to the acoustic decomposition and to the timing rule."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter
from itertools import product
from apparatus import SHAPES,trial,microphones,sparse,plan,record,digest,encode,ZERO
from listener import Separate,Side
from course import Course
import lasting as life
import assignment as together
from use import deliver


def paths(shape):
    all_rows=[]
    counts=Counter()
    for ds in product(range(4,9),repeat=4):
        seq=trial('A')
        raw=microphones(seq,shape,end=60,delays=ds)
        w=Separate(shape=='signed')
        side=Side(shape=='signed')
        decoded=[]
        log=[]
        bad=None
        for i,m in enumerate(raw):
            got=w.step(m)
            report=side.step(m)
            if got is None:
                assert report is None
                bad=i
                break
            if got!=ZERO:
                decoded.append((i-5,got))
            if report:
                log.append((i,report))
        if bad is None:
            assert w.state()==Separate(shape=='signed').state()
            assert microphones(decoded,shape,end=60)==raw
            n=sum(bool(x) for t,p in decoded for x in p)
            tag='same' if tuple(decoded)==seq else 'different' if n==6 else 'number'
        else:
            tag='broken'
        counts[tag]+=1
        all_rows.append(dict(path=ds,failure_at=bad,decoded=decoded,reports=log,kind=tag))
    return dict(counts=counts,paths=all_rows)


def route_effect(shape):
    a=life.scene()
    b=life.scene(None,life.E)
    end=86
    new=(5,7,10,8)
    first=microphones(a[:1],shape,end,delays=new)
    rest=microphones(a[1:],shape,end)
    dat=tuple(tuple(p+q for p,q in zip(xs,ys)) for xs,ys in zip(first,rest))
    cases={'ordinary_5':microphones(a,shape,end),'ordinary_8':microphones(b,shape,end),
           'early_delay':dat,'always':microphones(a,shape,end,delays=new)}
    assert cases['ordinary_8']==cases['early_delay']
    results={}
    for name,mix in cases.items():
        w=Course(shape=='signed')
        res=deliver(w,mix)
        results[name]=dict(pressure=sparse(mix),reports=res,state=w.state())
    assert results['early_delay']==results['ordinary_8']!=results['ordinary_5']
    return results


def late(seq,shape):
    # The arrival pair 62 and 65 is fixed for all these trials.
    w=Course(shape=='signed')
    r=deliver(w,microphones(seq,shape,80))
    assert [t for t,*_ in r[-2:]]==[67,70]
    return tuple(k[-1] for k in r[-2:])


def perturb(shape):
    initial=[((1,3),(0,1)),((1,1),(0,1)),((1,3),(0,3)),
             ((0,3),(0,1)),((1,3),(1,1))]
    def read(edits):
        result=[]
        for ea,eb in initial:
            q=life.scene(ea,eb,edits=edits)
            result.append(late(q,shape))
        return result
    base=read({})
    def item(edits):
        trials=read(edits)
        orig=trials[0]
        retained=[expected[0] in actual for expected,actual in zip(base[0],orig)]
        lengths=[len(entry) for entry in orig]
        changed=[[k for k in range(2) if pair[k]!=orig[k]] for pair in trials[1:]]
        assert all(len(x)==1 for x in base[0])
        if trials==base:
            tag='all_equal'
        elif all(retained):
            tag='retained_and_other'
        else:
            tag='lost'
        return dict(changes=sorted(edits.items()),kind=tag,length=lengths,has=retained,
                    early_effects=changed,full=trials)
    occupied={5,8,*life.COMMON}
    extra=[item({t:(j,1)}) for t in range(0,62) if t not in occupied for j in (0,1)]
    shift=[item({u:None,u+d:(0,2)}) for u in life.COMMON[:-2]
           for d in (-2,-1,1,2) if u+d not in occupied]
    return dict(initial=initial,unmodified=base,insertions=extra,shifts=shift)


def drifts(shape):
    out=[]
    for k,h,end,cut in [('regular',life.scene(life.E,(0,1)),80,67),
                        ('joining_1',together.scene(together.X),96,86),
                        ('joining_2',together.scene(together.Y),96,86)]:
        for drift in (0,1,2,3,13):
            w=Course(shape=='signed',drift=drift)
            obs=deliver(w,microphones(h,shape,end=end))
            recent=[r for r in obs if r[0]>=cut]
            out.append(dict(example=k,tolerance=drift,after=recent))
    return out


def main():
    out=dict(plan=plan('07'))
    sets=[]
    for shape in SHAPES:
        p=paths(shape)
        print(shape,p['counts'])
        print('examples',next((x for x in p['paths'] if x['kind']=='number'),None))
        r=route_effect(shape)
        print('all later',r['always']['reports'][-2:])
        v=perturb(shape)
        for kind in ('insertions','shifts'):
            tags=Counter(q['kind'] for q in v[kind])
            for tag in tags:
                a=next(z for z in v[kind] if z['kind']==tag and
                       (tag!='all_equal' or z['changes'][0][0]>8))
                print(kind,tag,tags[tag],a['changes'],a['full'][0])
        d=drifts(shape)
        print([(q['example'],q['tolerance'],[len(o[-1]) for o in q['after']]) for q in d])
        out[shape]=dict(routes=r,drift=d)
        sets.append((p,v))
    assert sets[0]==sets[1]
    p,v=sets[0]
    out.update(paths_checked=p['counts'],perturbations=v)
    record('paths',p['paths'],True)
    out['paths_unpacked']=digest(b''.join(encode(q)+b'\n' for q in p['paths']))
    record('challenge',out)


if __name__=='__main__':
    main()

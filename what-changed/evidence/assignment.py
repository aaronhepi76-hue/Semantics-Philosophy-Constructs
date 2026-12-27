"""Where can the association be found? All changes are made on copies."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from copy import deepcopy
from itertools import product
from apparatus import SHAPES,microphones,record,plan,sparse,ZERO,digest,encode
from course import Course
from apart import Apart
from lasting import click
from use import deliver
from old_ada import Ada,OPEN,state

TIMES=(14,17,24,27,33,36,43,46,53,55,63,72)
CUT=86
END=96
X=(1,3),(0,1)
Y=(1,1),(0,3)


def scene(earlier,late=(0,2)):
    return (click(5,*earlier[0]),click(8,*earlier[1]))+tuple(
            click(t,0,2) for t in TIMES)+((81,late),)


def project(tails,k):
    return tuple(sorted(set((a,b,row[k]) for a,b,*row in tails)))


def state_part(f,k):
    raw,slots=f.state()
    return raw,tuple(tuple((j,x,project(tails,k)) for j,x,tails in tick) for tick in slots)


def run(seq,shape,details=True,record_at=CUT):
    tape=microphones(seq,shape,end=END)
    f=Course(shape=='signed')
    banks=[Apart(shape=='signed',mode) for mode in ('strength','place')]
    steps=[]
    outside=[]
    for t,m in enumerate(tape):
        if t==record_at:
            before=deepcopy(f)
            split=[w.state() for w in banks]
        row=f.step(m)
        local=[]
        for k,w in enumerate(banks):
            out=w.step(m)
            assert out==tuple((j,x,project(assocs,k)) for j,x,assocs in row)
            if details:
                assert w.state()==state_part(f,k)
            local.append(out)
        if row:
            outside.append((t,row,*local))
        if details:
            steps.append((f.state(),*(w.state() for w in banks)))
    return dict(source=seq,pressure=sparse(tape),outputs=outside,
                before=before.state(),separate=split,after=f.state()),steps,before


def exchange(a):
    ((j,v,records),)=a.slots[8]
    left,right=records
    assert left[:2]==right[:2]==(9,8) and left[2]!=right[2] and left[3]!=right[3]
    left,right=left[:3]+right[3:],right[:3]+left[3:]
    a.slots[8]=((j,v,(left,right)),)


def move(base,ordinary,alternative,tape):
    w=deepcopy(base)
    exchange(w)
    assert w.recent()==base.recent()
    assert all(state_part(w,k)==state_part(base,k) for k in range(2))
    assert w.state()==alternative['before']
    restore=deepcopy(w)
    exchange(restore)
    assert restore.state()==base.state()
    changes={}
    for name,worker,ref in [('restored',restore,ordinary),('reassigned',w,alternative)]:
        changed_state=worker.state()
        changes[name]=dict(before=changed_state,steps=deliver(worker,tape[CUT:],CUT))
        assert changes[name]['steps']==[(t,*q) for t,full,*_ in ref['outputs'] if t>=CUT for q in full]
        assert worker.state()==ref['after']
    return changes


def meeting(shape):
    cases=[run(scene(pair),shape) for pair in (X,Y)]
    (a,sa,base),(b,sb,_)=cases
    assert a['before']!=b['before'] and a['separate']==b['separate']
    assert a['after']==b['after']
    unequal={}
    for k,key in enumerate(('full','strength','place')):
        unequal[key]=[t for t,(u,v) in enumerate(zip(sa,sb)) if u[k]!=v[k]]
    assert a['outputs'][-1][2:]==b['outputs'][-1][2:]
    assert a['outputs'][-1][1]!=b['outputs'][-1][1]
    changes=move(base,a,b,microphones(scene(X),shape,END))
    # A further visit at 86 (five ticks after 81) would start a fresh
    # pair. Instead use a cut five ticks earlier to fit a renewal at +9.
    follow=[]
    for pair in (X,Y):
        shift=tuple((t-5,val) for t,val in scene(pair))+((85,(0,2)),)
        z,_,_=run(shift,shape,record_at=CUT-5)
        follow.append(z['outputs'][-2:])
    assert follow[0][-1]==follow[1][-1]
    return dict(first=a,second=b,different_after_tick=unequal,swap=changes,follow=follow)


def visit(a,values,cover):
    a.start(cover,1)
    logs=[]
    while True:
        m=a.act()
        k=m['ask']
        if k is None:
            logs.append(m)
            break
        reply=values[k] if k<2 else None
        a.hear(reply)
        logs.append(dict(**m,reply=reply))
    return dict(contact=values,cover=cover,log=logs,after=state(a),forecast=m['forecast'])


def check_rows(rows):
    a=Ada(OPEN,'both')
    path=[visit(a,row,2) for row in rows]
    assert [tuple(p[:2]) for p in state(a)['rows']]==list(rows)
    further=[visit(deepcopy(a),(v if c else None,None if c else v),c)
             for c,v in product((0,1),repeat=2)]
    return dict(path=path,kept=state(a)['xy'],later=further)


def comparison(core):
    out={}
    for name in ('first','second'):
        rows=core[name]['outputs'][-1][1][0][-1]
        bits=tuple((int(s=='below'),int(v=='again')) for d,n,s,v in rows)
        x,y=zip(*bits)
        bag=tuple((a,None) for a in sorted(x))+tuple((None,b) for b in sorted(y))
        edit={'kept':bits,'reverse_order':bits[::-1],'reassign':tuple(zip(x,y[::-1])),
              'strength_alone':tuple((a,None) for a in x),
              'place_alone':tuple((None,b) for b in y),'apart':bag}
        out[name]={k:check_rows(v) for k,v in edit.items()}
        for k,v in out[name].items():
            if k in ('kept','reverse_order','reassign'):
                match=(name=='first')!=(k=='reassign')
                assert v['kept']==match
                assert [p['forecast'] for p in v['later']]==([0,1,0,1] if match else [None]*4)
            else:
                assert v['kept']
    assert out['first']['apart']==out['second']['apart']
    return out


def variations(shape):
    items=[]
    for a,b in product(product((0,1),range(1,4)),repeat=2):
        for late in product(range(4),repeat=2):
            seq=scene((a,b),late)
            z,_,_=run(seq,shape,False)
            signature=[]
            for j,x in enumerate(late):
                if not x: continue
                relations=[]
                for site,old in (a,b):
                    delta=8*x-(14+old)
                    relations.append((9,8,('below' if delta<0 else 'above' if delta>0 else 'equal'),
                                        'again' if (j==0 or j==site) else 'new'))
                # Two identical records collapse before the reading, even
                # when the two earlier paths had different event times.
                if a==b:
                    relations=relations[:1]
                signature.append((j,x,tuple(sorted(relations))))
            actual=[s for s in z['outputs'] if s[0]>=CUT]
            assert ([s[1] for s in actual] if actual else [])==([tuple(signature)] if signature else [])
            items.append(dict(early=(a,b),last=late,observed=actual))
    return items


def branches(shape):
    cases={}
    for name,end in [('both',((23,(2,2)),)),('successive',((23,(2,0)),(24,(2,0)))),
                     ('single',((23,(2,0)),)),('quiet',())]:
        seq=((5,(0,3)),(14,(2,0)))+end
        ordinary,_,_=run(seq,shape,record_at=28)
        beyond=ordinary['outputs'][2:]
        report=[v[-1] for t,qs,*_ in beyond for v in qs]
        assert len(report)=={'both':2,'successive':2,'single':1,'quiet':0}[name]
        assert all(len(e)==1 and e[0][1:]==(2,'below','again') for e in report)
        cases[name]=ordinary
    return cases


def main():
    out=dict(plan=plan('06'))
    var=[]
    for shape in SHAPES:
        core=meeting(shape)
        out[shape]=dict(meeting=core,branches=branches(shape))
        print(shape,core['first']['outputs'][-1],core['second']['outputs'][-1])
        print({k:([min(t),max(t)] if t else []) for k,t in core['different_after_tick'].items()})
        old=comparison(core)
        if 'old_worker' in out:
            assert old==out['old_worker']
        out['old_worker']=old
        var.append(variations(shape))
    assert var[0]==var[1]
    record('assignment_variations',var[0],True)
    out['variations_unpacked']=digest(b''.join(encode(q)+b'\n' for q in var[0]))
    record('assignment',out)


if __name__=='__main__':
    main()

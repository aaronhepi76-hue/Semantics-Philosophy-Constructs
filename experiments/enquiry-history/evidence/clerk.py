"""A new caller for two earlier clerks. The only special edits are flagged below."""
import sys,hashlib,json,itertools
from copy import deepcopy
from pathlib import Path
root=Path(__file__).resolve().parent
old=root/'earlier/filing'
sys.path.insert(0,str(old))
from machine import bind,motions
from machine.cascade import booking
if not __debug__:raise RuntimeError('Keep assertions enabled')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
design=sha(root/'Before-the-clerk.txt')
assert design=='7bde583c3bd4e7fc8ba2e037c55bab52159ad1a8695ca86a6310c0f3e626501c'
source=json.loads((old/'source.json').read_text())
for file,digest in source['files'].items():assert digest==sha(old/file)

terms={'P':(4,16,16),'X':(4,16,4),'D':(16,16,16)}
names={t:s for s,t in terms.items()}
def job(w,marks):
    return terms[w],tuple(marks)
who=lambda w:names[w[0]]
def case(which,marks=(1,)):
    return {name:job(name,marks if name=='X' else [0]*len(marks)) for name in which}
def walk(a,live,actual,reply,first=False):
    handles=tuple(range(len(live[actual][1])))
    worker=a.work(dict(live),handles)
    value=None
    out=[]
    while True:
        t=worker.send(value)
        row={'out':t}
        out.append(row)
        if first:break
        if t['kind']=='look':
            value=[(j,live[actual][1][j]) for j in t['fields']]
        elif t['kind']=='issue' and t['act'][0]=='dial':
            assert t['act']==('dial',0) and type(reply) is bool
            value=(reply,())
        else:
            assert t['kind']=='stop' or t['act'][0]=='buy'
            break
        row['in']=value
    worker.close()
    return out
def public(day):
    route=[]
    for r in day:
        o=r['out']
        if o['kind']=='look':route.append(('look',r.get('in',o['fields'])))
        elif o['kind']=='stop':route.append(('stop',o['phase']))
        elif o['act'][0]=='dial':route.append(('call',r.get('in',(None,))[0]))
        else:route.append(o['act'])
    return route
def short(day):
    t=day[0]['out']
    if t['kind']=='look':return 'look'+''.join(str(x) for x in t['fields'])
    if t['kind']=='stop':return 'stop'
    return t['act'][0]
def visit(a,label,marks=(1,)):
    live=case(label[:-1],marks)
    return walk(a,live,label[0],label[-1]=='+')
def first(a,marks=(1,)):
    return walk(deepcopy(a),case('PX',marks),'P',True,first=True)
def volumes(a):
    return [v for group in a.library.rack.values() for v in group]
def archive(a):
    return [(ctx,[dict(leaves=v.leaves,members=sorted(v.members),
                 rows=[(k,sorted(d.items())) for k,d in v.rows.items()],
                 conditions=v.conditions) for v in group])
             for ctx,group in a.library.rack.items()]
def record(a):
    return dict(volumes=deepcopy(archive(a)),number=a.library.number,
                tried=sorted(getattr(a,'repertoire',{}).items()))
def run(labels):
    a=bind.Clerk()
    days=[]
    for label in labels:
        d=visit(a,label)
        days.append(dict(offer=label,full=d,seen=public(d),after=record(a),next=short(first(a))))
    return a,days

def short_histories():
    # Test the two-order implication independently of any wording in the reports.
    # Once the plain file contains a clash, the ordinary procedure on this paper
    # will keep an early look whenever both descriptions are offered.
    output=[]
    for n in range(5):
        for seq in itertools.product(('P+','X+','PX-','P-','X-','PX+'),repeat=n):
            a=bind.Clerk()
            public_days=[]
            for v in seq:public_days.append(public(visit(a,v)))
            expected='look0' if ('PX+' in seq or {'P+','X+','PX-'}<=set(seq)) else 'dial'
            actual=short(first(a))
            assert actual==expected,(seq,expected,actual)
            output.append([seq,public_days,actual])
    return output
def episodes():
    stories=[]
    triple=('P+','X+','PX-')
    for seq in [*itertools.permutations(triple),('P+','X+'),('P+','X+','P-'),
                ('P+','X+','X-'),('PX+',),('PX-',),('PX-','PX+'),('P+','P+','X+','PX-')]:
        a,days=run(seq)
        follow=first(a)
        d=visit(deepcopy(a),'PX+')
        stories.append(dict(sequence=seq,history=days,first=short(follow),later_probe=d,seen=public(d)))
    return stories

def changed_post():
    partial,days=run(['P+','X+'])
    a=deepcopy(partial)
    b=deepcopy(partial)
    normal=visit(a,'PX-')
    # Let both instructions be made and carried out normally.
    # Supply just P to the writing operation on this visit, preserving both
    # instructions available to the immediate purchase.
    enter=b.library.enter
    def separate(ctx,yes,readers,writes):
        assert set(map(who,writes))=={'P','X'} and not yes and set(writes.values())=={('buy',0)}
        return enter(ctx,yes,readers,{k:v for k,v in writes.items() if who(k)=='P'})
    b.library.enter=separate
    edit=visit(b,'PX-')
    del b.library.enter
    assert public(normal)==public(edit) and short(first(a))=='look0' and short(first(b))=='dial'
    c=deepcopy(a)
    for v in volumes(c):v.conditions.clear()
    assert short(first(c))=='dial'
    # Check two rejected explanations. Keep a joined book, but erase the
    # actual NO row, or keep the objection but set aside all address rows.
    d=deepcopy(a)
    for v in volumes(d):
        for k in list(v.rows):
            if not k[0]:del v.rows[k]
        v.compile((0,))
    assert short(first(d))=='look0'
    e=deepcopy(a)
    for v in volumes(e):v.rows.clear()
    assert short(first(e))=='look0'
    # Recompile after removal of only the objection.
    restored=deepcopy(c)
    for v in volumes(restored):v.compile((0,))
    assert record(restored)==record(a)
    return dict(common=days,third_ordinary=normal,third_write_only_P=edit,earlier_public=public(normal),
                later={label:dict(stored=record(obj),next=first(obj),first=short(first(obj)))
                for label,obj in zip(('ordinary','only_P_posted','conditions_removed',
                     'no_row_removed_recompiled','all_rows_removed_after_compiling','recompiled'),
                     (a,b,c,d,e,restored))})
def read_again():
    a,earlier=run(['P+'])
    b=deepcopy(a)
    normal=visit(a,'P+')
    original=bind.Volume.copy
    try:
        bind.Volume.copy=lambda *args:None
        fresh=visit(b,'P+')
    finally:bind.Volume.copy=original
    assert [d[-1]['out']['route'] for d in (normal,fresh)]==['book','fresh']
    assert public(normal)==public(fresh) and record(a)==record(b)
    for label in ['X+','PX-','PX+']:
        assert visit(a,label)==visit(b,label) and record(a)==record(b)
    return dict(first=earlier,unchanged=normal,forced_recalculation=fresh,
                equal_after_repeat=True,following=['X+','PX-','PX+'],full_later_work_same=True)

def prelude(a,handle):
    # Only D is actual. The earlier competing P differs at this one place.
    live=dict(D=job('D',(0,0)),P=job('P',(int(handle==0),int(handle==1))))
    steps=walk(a,live,'D',None)
    assert public(steps)==[('look',[(handle,0)]),('buy',0)]
    assert a.library.number==0
    return dict(offered=live,steps=steps,seen=public(steps))
def alternative_looks():
    examples=[]
    swap=[]
    for marks in itertools.product([0,1],repeat=2):
        controls=[]
        for handles in ((),(0,),(1,),(0,1),(1,0)):
            a=motions.Clerk()
            setup=[prelude(a,j) for j in handles]
            earlier=[visit(a,name,marks) for name in ('P+','X+','PX-')]
            r=record(a)
            if controls:assert r['volumes']==record(controls[0])['volumes']
            controls.append(deepcopy(a))
            f=first(a,marks)
            assert short(f)==('stop' if len(handles)!=1 else 'look'+str(handles[0]))
            assert f[0]['out']['why']==('none' if not handles else 'several') if len(handles)!=1 else True
            # The opening already stands before we supply any answer.
            probes=[]
            for actual,positive in itertools.product('PX',(False,True)):
                d=walk(deepcopy(a),case('PX',marks),actual,positive)
                assert d[0]['out']==f[0]['out']
                if len(handles)==1:
                    resolved=marks[handles[0]]==1
                    end='issue' if resolved or not positive else 'stop'
                    assert d[-1]['out']['kind']==end
                    if end=='issue':
                        expected=(1 if actual=='P' else 17) if positive else 0
                        assert d[-1]['out']['act']==('buy',expected)
                    else:assert d[-1]['out']['phase']=='return'
                probes.append(dict(actual=actual,reply_if_called=positive,day=d,seen=public(d)))
            examples.append(dict(earlier_handles=handles,marks_on_X=marks,prelude=setup,
                           earlier=earlier,prior_state=r,first=short(f),question=f[0],probes=probes))
        for x,y in [(1,2),(2,1),(0,2),(3,1)]:
            a=deepcopy(controls[x])
            a.repertoire=deepcopy(controls[y].repertoire)
            assert record(a)==record(controls[y])
            assert first(a,marks)==first(controls[y],marks)
            swap.append(dict(marks_on_X=marks,before=short(first(controls[x],marks)),
                   transplant=sorted(a.repertoire.items()),after=short(first(a,marks))))
    return examples,swap
def main():
    cases,swaps=alternative_looks()
    data=dict(plan=design,episodes=episodes(),posting=changed_post(),source_test=read_again(),
           repertoire=cases,swap=swaps,short_histories=short_histories())
    print(json.dumps(data,sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()

"""Investigate the ability to obtain independent grounds from early roles.
Only the critic sees its alternatives. Actual settings stay outside."""
from pathlib import Path
import sys,itertools
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from old_trials import common,apart,sha,dump
from one_edit import advance,prepare
from early import sense,compare
from role import FromOrder,indications,allowed
from comparing import Examine
from borrowing import Use
from review import proceed
plan=sha('Before-the-first-position.txt')
assert plan=='6191dfc9c4d4fe7fbab97ac2e39c676d54400311fb3cdec8a1911e7c1aeb1559'
fields={'second':(), 'trace':tuple((i,f) for i in range(4) for f in ('visible_first','visible_last')),
        'participated':tuple((i,'participation') for i in range(4)),
        'C only':((2,'lead'),),'D only':((3,'lead'),),
        'M only':((0,'lead'),(1,'lead')),'everyone':tuple((i,'lead') for i in range(4))}
def copies(orders,slots):
    # In this study (including the exchanged return), A and C act on
    # the present editable copy of the reference trial at C.
    def bit(v):
        return int(len(compare(orders[0],(v[2],v[0],1)))==3)
    current=[0]*4
    a=Examine()
    for v in current:a.admit(v)
    a.open(bit(current))
    u=Use(2,tuple(f for t,f in slots))
    for k in (2,0):
        t,kind=slots[k];u.hear(k,sense(orders[t],(0,0,1),kind)[1])
    course=[]
    for before in range(1,64):
        b=prepare(a)
        z=u.consider(a)
        if z['companion'] is not None:break
        current[b['turn']]^=1
        v=bit(current);a.receive(v)
        course.append((b,v))
    assert before==15 and z['companion']==0 and z['state']=='stopped'
    return dict(table=[bit(v) for v in itertools.product((0,1),repeat=4)],
                       received=course,first=z,before=before)
def sight(orders,slots,extra=(),rev=False,single=False,constraint=True):
    c=FromOrder(tuple(k for t,k in slots),2,extra,rev,single,constraint)
    def obtain(j):
        i,key=c.fields[j];t,k=slots[i]
        return indications(orders[t],k)[key]
    return c,obtain
def check(orders,slots,first,k,starting='after',rev=False,single=False,constraint=True):
    extra=fields[k]
    c,obtain=sight(orders,slots,extra,rev,single,constraint)
    j=first['companion'];c.examine(j)
    for x,v in first['read']:
        assert obtain(x)==v
        c.accept(x,v)
    opening=[]
    if starting=='after':
        # The earlier kind of criticism had first asked for the remaining
        # activity signs. Feed ONLY what it actually asked for and received.
        prior,read=sight(orders,slots,(),constraint=constraint)
        prior.examine(j)
        for x,v in first['read']:prior.accept(x,v)
        opening=proceed(prior,read)
        assert [p['judgement']['request'] for p in opening]==[1,3,None]
        for p in opening:
            x=p['judgement']['request']
            if x is not None:c.accept(x,p['reply'])
    elif starting=='C already':c.accept(4,obtain(4))
    trial=proceed(c,obtain)
    for b in trial:
        h=b['judgement']
        assert slots.index((0,'M')) in h['possible']
        assert h['old'] in ('open','continued' if len(compare(orders[0],(0,0,1)))>1 else 'stopped')
    return dict(access=k,start=starting,reverse=rev,single=single,constraint=constraint,
                fields=c.fields,old=opening,new=trial)
def alternatives(orders,slots):
    c,get=sight(orders,slots,fields['everyone'])
    c.examine(0)
    points=[0,1,2,3,6]
    variants=[]
    for defect in (None,0,1,2,3,6):
        for substitute in ([None] if defect is None else [None,1-get(defect)]):
            c.marks={}
            for i in points:
                if i!=defect:c.accept(i,get(i))
                elif substitute is not None:c.accept(i,substitute)
            result=c.consider()
            variants.append(dict(altered=defect,change=substitute,before=result))
    return variants
def examples():
    out=[]
    for last in ['PYM','YPM']:
        for together in (True,False):
            slots=common if together else apart
            orders=(last,'MPY') if together else ('MPY',last)
            issue=copies(orders,slots)
            conditions=[]
            for f in fields:
                conditions.append(check(orders,slots,issue['first'],f))
            for key in ['C only','everyone']:
                for opt in [dict(starting='early'),dict(rev=True),dict(single=True),
                            dict(starting='early',single=True),dict(constraint=False)]:
                    conditions.append(check(orders,slots,issue['first'],key,**opt))
            conditions.append(check(orders,slots,issue['first'],'C only',starting='C already'))
            out.append(dict(layout=slots,orders=orders,together=together,swapped=not together,
                    old=[sense(orders[t],(0,0,1),k) for t,k in slots],return_record=issue,
                    lead=[indications(orders[t],k)['lead'] for t,k in slots],
                    conditions=conditions,interruptions=alternatives(orders,slots)))
    assert all(r['old']==out[0]['old'] and r['return_record']==out[0]['return_record'] for r in out)
    assert out[2]['lead']==out[3]['lead']
    return out
def one_more():
    c=FromOrder('MMPPPM',2,((2,'lead'),))
    c.examine(0)
    for k,v in enumerate([0,1,0,0,None,None,1]):
        if v is not None:c.accept(k,v)
    issued=c.consider()
    possibilities=[(x.assignment[2],x.continued) for x in c.records()]
    assert set(possibilities)=={(0,False),(5,False)}
    return dict(fields=c.fields,before=issued,alternatives=len(possibilities))
def recode():
    # Reassign the four local names consistently. All original reports
    # and the extra local fact about C are available at this point.
    checks=[]
    for perm in itertools.permutations(range(4)):
        slots=tuple(common[i] for i in perm)
        anchor=perm.index(2)
        c=FromOrder(tuple(k for t,k in slots),anchor,((anchor,'lead'),))
        c.examine(perm.index(0))
        for k,(t,kind) in enumerate(slots):
            c.accept(k,indications(('PYM','MPY')[t],kind)['second'])
        c.accept(4,1)
        note=c.consider()
        assert note['possible']==[perm.index(0)] and note['state']=='required'
        checks.append((perm,note['possible']))
    return checks
def main():
    print(dump(dict(plan=plan,computed=[(o,indications(o,'P'),indications(o,'M')) for o in allowed()],
               cases=examples(),third=one_more(),permutations=recode())))
if __name__=='__main__':main()

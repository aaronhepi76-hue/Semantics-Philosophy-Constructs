"""Predeclared checks on the second process. The first procedure is left
unchanged. Some interventions violate its own usual state on purpose."""
from pathlib import Path
import sys,itertools
from copy import deepcopy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from old_trials import *
from one_edit import prepare
def ready(orders,slots,cut):
    r,e,u=setup(orders,slots,0)
    for k in range(cut-1):advance(r,e)
    before=prepare(r)
    return r,e,u,before
def audit(orders,slots,cut):
    r,e,u,before=ready(orders,slots,cut)
    i=u.anchor
    answer=u.consider(r)
    j=answer['companion']
    assert j in (0,1)
    cases={}
    def observe(name,x=r,v=u):
        cases[name]=v.consider(x)
    observe('actual')
    a=deepcopy(r)
    prior=a.keep[i].pop(j)
    observe('remove',a)
    a.keep[i][j]=prior
    observe('restore',a)
    a=deepcopy(r)
    a.keep[i][j]=(1234,5678)
    observe('unavailable support',a)
    a.keep[i][j]=prior[::-1]
    observe('other order',a)
    a=deepcopy(r)
    a.keep[i][1-j]=a.keep[i].pop(j)
    observe('same observations tied to the other handle',a)
    a=deepcopy(r);a.keep[i].pop(i,None)
    observe('without own entry',a)
    a=deepcopy(r);a.keep[j].pop(i,None)
    observe('without the reverse use',a)
    for witness in prior:
        a=deepcopy(r)
        a.rows[i]=[rec for rec in a.rows[i] if rec.index!=witness]
        observe('drop step '+str(witness),a)
    for k in [0,i]:
        b=deepcopy(u);b.slips[k]^=1
        observe('invert old '+str(k),r,b)
        b=deepcopy(u);del b.slips[k]
        observe('lose old '+str(k),r,b)
    b=deepcopy(u);b.kinds=tuple('R' if kind=='P' else 'S' for kind in u.kinds)
    observe('rename both kinds',r,b)
    b=deepcopy(u);b.kinds=('same',)*4
    observe('erase kind difference',r,b)
    b=deepcopy(u);b.slips={k:e.old(k) for k in range(4)}
    observe('all old readings',r,b)
    assert cases['remove']['state']=='open' and cases['restore']==answer
    assert cases['without the reverse use']==answer==cases['rename both kinds']
    assert cases['same observations tied to the other handle']['state']=='conflict'
    assert cases['unavailable support']['state']=='conflict'
    # Forced alternative old reports at one address. These do not
    # contribute to the comparisons of Examine.
    changed=[]
    for xy in itertools.product((0,1),repeat=2):
        v=deepcopy(u)
        v.slips={i:xy[0],j:xy[1]}
        changed.append(dict(bits=xy,use=v.consider(r)))
    loop=exercise(orders,slots,0)
    reverse=[]
    for k,row in enumerate(loop['events'],1):
        if i in row['before']['held'][j]:reverse.append(k)
    return dict(orders=orders,slots=slots,cut=cut,step=before,cases=cases,
             other_old_values=changed,reverse_first=min(reverse,default=None))
def readings(orders,slots,cross):
    e=Earlier(orders,slots,swap=cross)
    answers=[]
    for word in itertools.product((0,1),repeat=4):
        e.copy=list(word)
        answers.append((word,e.level()))
    return dict(two=[e.reports[i] for i in (2,0)],all_old=e.reports,bit=answers,
                orders=orders,slots=slots,swap=cross,actual=e.original)
def all_copies():
    profiles=[readings(*t) for t in [(stops,common,False),(goes,apart,False),
                    (stops,apart,False),(goes,apart,True),(stops,apart,True)]]
    same,sep,sepstop,spoof,twin=profiles
    assert all(v['two']==same['two'] for v in profiles)
    assert same['bit']==spoof['bit']==twin['bit'] and same['bit']!=sep['bit']==sepstop['bit']
    assert same['all_old']==twin['all_old'] and same['all_old']!=spoof['all_old']
    return profiles
def main():
    print(dump(dict(plan=plan,examples=[audit(stops,common,15),audit(goes,apart,18),
                                   audit(stops,apart,18)],profiles=all_copies())))
if __name__=='__main__':main()

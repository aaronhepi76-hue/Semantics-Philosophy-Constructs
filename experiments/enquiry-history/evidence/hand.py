"""Test one operative connection, and a change of names affecting the order of comparison."""
import sys,json,itertools
from pathlib import Path
from copy import deepcopy
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home))
import three
from machine.passing import Pass
from machine.cascade import survivors
from machine.path import Passer
if not __debug__:raise RuntimeError('Keep assertions enabled')
plan=three.old.clerk.sha(home/'Before-the-hand.txt')
assert plan=='924212a9e3d9f2fcdd554e963474c0ebc4f36b2366b535fbbf8bce389999fc31'
direct=Pass.apply
def flip(i):return {1:3,3:1}.get(i,i)
def local_change(a,order,what):
    signal=[]
    def changed(t,origin,op,*values):
        y=direct(t,origin,op,*values)
        if origin[0]!='request' or y[0]!='inspect' or len(y[2])!=1:return y
        s,fields,single=y
        updated=fields
        active=single
        if what=='fields':updated=tuple(map(flip,fields))
        if what=='eligibility':active=tuple(tuple(map(flip,group)) for group in single)
        if what=='neither':active=()
        if what=='both':active=((1,),(3,))
        revised=s,updated,active
        # Let the old record keep the actual calculation. The intervention
        # is between its return and the operation which reads it.
        n=three.labels(three.old.cases[17][-1])
        signal.append((three.short(t.events[-1][2][0],n),y,revised))
        return revised
    try:
        Pass.apply=changed
        result=three.study(a,17,order)
    finally:Pass.apply=direct
    return dict(order=order,change=what,signals=signal,first=result['first'],
            came_back=result['completed'],kept=[e['supported'] for e in result['exchanges']])
def rename(x):
    d=deepcopy(x)
    for a,b in d['law']:
        a[:]=map(flip,a);b[:]=map(flip,b)
    for question,reply in d['dialog']:
        if question['op']=='paper':
            question['handles']=list(map(flip,question['handles']))
            for p in question['orders']:
                marks=p['properties']
                marks[1],marks[3]=marks[3],marks[1]
        if question['op']=='paper_reply':
            for r in question['batch']:r[0]=flip(r[0])
        if question['op']=='answer':question['frames']=list(map(flip,question['frames']))
        if 'fields' in reply:reply['fields']=list(map(flip,reply['fields']))
    return d
def replay(renamed=False,reverse=False):
    records=[rename(d) if renamed else deepcopy(d) for d in three.old.cases[17]]
    a=Passer()
    earlier=[]
    for i,d in enumerate(records[:-1],1):
        summary,out=three.old.visit(a,d)
        earlier.append(summary['external'])
        assert summary['same_exchange']
    d=records[-1]
    names=three.labels(d)
    packet=d['dialog'][0][0]
    if reverse:
        packet['orders'].reverse()
        d['actual']=len(packet['orders'])-1-d['actual']
    live,obs=survivors(None,packet)
    op=deepcopy(a).work(live,tuple(packet['handles']))
    true=next(op)
    op.close()
    d['dialog'][0][1]=three.old.clean(dict(true,objections=obs))
    gestures=[]
    for rank in [(0,1,2),(0,2,1)]:
        u=three.study(a,17,rank,alternative=(d,names))
        arms=u['first']
        f=arms[1][0] if arms[0]=='look' else None
        clash=next(x for x in u['tests'] if x['ordinary']=='inseparable')
        gestures.append(dict(rank=rank,in_order=clash['whole'],part=clash['seen'],
                           first=arms,physical=flip(f) if renamed else f,completed=u['completed']))
    return dict(recoded=renamed,reversed_offer=reverse,ordinary_history_matches=True,
            prior_public_after_relabelling=earlier,whole_group=three.old.visible(true),pairs=gestures)
def main():
    prefix=three.prepared()
    signals=[]
    for order,what in itertools.product(((0,1,2),(0,2,1)),
              ('ordinary','fields','eligibility','neither','both')):
        item=local_change(prefix,order,what)
        signals.append(item)
        if '--log' in sys.argv:print(order,what,item['first'],file=sys.stderr,flush=True)
    names=[]
    for swap,turn in itertools.product((False,True),repeat=2):
        t=replay(swap,turn)
        names.append(t)
        if '--log' in sys.argv:print(swap,turn,t['whole_group'],[(v['part'],v['physical']) for v in t['pairs']],file=sys.stderr,flush=True)
    print(json.dumps(dict(plan=plan,signals=signals,names=names),sort_keys=True,indent=1))
if __name__=='__main__':main()

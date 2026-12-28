"""A more demanding recoding. Never change any equality at a given reader."""
from pathlib import Path
import sys,itertools,json
from copy import deepcopy
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import three
from machine.cascade import survivors
from machine.path import Passer
if not __debug__:raise RuntimeError('Keep assertions enabled')
plan=three.old.clerk.sha(here/'Before-reordering-the-marks.txt')
assert plan=='0cc4d5c69b49dc555f867fce484dbe383ce67763a1610c87411506fc353a54ba'
def move(d,where,invert):
    d=deepcopy(d)
    def field(xs):
        xs[:]=[where[i] for i in xs]
    for a,b in d['law']:
        field(a);field(b)
    for ask,reply in d['dialog']:
        if ask['op']=='paper':
            field(ask['handles'])
            for o in ask['orders']:
                signs=o['properties']
                old=signs[:]
                for k,u in enumerate(old):
                    signs[where[k]]=1-u if invert and k==0 else u
        elif ask['op']=='answer':field(ask['frames'])
        else:
            assert ask['op']=='paper_reply'
            for pair in ask['batch']:
                i,value=pair
                pair[:]=[where[i],1-value if invert and i==0 else value]
        if 'fields' in reply:field(reply['fields'])
    return d
def trial(indices,invert):
    where={0:indices[0],1:indices[1],2:2,3:indices[2],4:4}
    back={v:k for k,v in where.items()}
    days=[move(x,where,invert) for x in three.old.cases[17]]
    a=Passer()
    history=[]
    for i,d in enumerate(days[:-1]):
        summary,replies=three.old.visit(a,d)
        assert summary['same_exchange'],(i,where,invert)
        history.append(summary['external'])
    d=days[-1]
    names=three.labels(d)
    packet=d['dialog'][0][0]
    live,obs=survivors(None,packet)
    op=deepcopy(a).work(live,tuple(packet['handles']))
    ordinary=next(op)
    op.close()
    d['dialog'][0][1]=three.old.clean(dict(ordinary,objections=obs))
    results=[]
    for order in [(0,1,2),(0,2,1)]:
        t=three.study(a,17,order,alternative=(d,names))
        pick=t['first']
        reached=back[pick[1][0]] if pick[0]=='look' else None
        focus=next(e for e in t['tests'] if e['ordinary']=='inseparable')
        results.append(dict(order=order,original=focus['whole'],earlier=focus['seen'],
                        arm=pick,physical=reached,done=t['completed']))
    paper={names[p]:p[1] for p in live.values()}
    return dict(where=where,invert_earlier_edge=invert,matched=history,offer=paper,
                  unaltered=three.old.visible(ordinary),comparisons=results)
def main():
    rows=[]
    for indices in itertools.permutations((0,1,3)):
        for change in ((False,True) if indices==(0,1,3) else [False]):
            t=trial(indices,change)
            rows.append(t)
            if '--log' in sys.argv:print(indices,change,t['unaltered'],
                [(u['original'],u['earlier'],u['physical']) for u in t['comparisons']],file=sys.stderr,flush=True)
    print(json.dumps(dict(plan=plan,controls=rows),sort_keys=True,indent=1))
if __name__=='__main__':main()

"""The equal-size pair. Combine two registration pulses before grouping.
The timing of capture is supplied. There is no path label from the world.
"""
from itertools import product
from copy import copy
from bench import pair,Circle
from circle import extend,separate
from carry import Running
from hidden import prefix,whole,display
from equal_search import find
from displays import entire


class Join:
    """Expose the ordinary registration on an internal connection.
    Each old alternative carries the first pulse until the next comparison.
    """
    def __init__(self,at_cut):
        self.hold={h:() for h in at_cut[1]}
        self.pairs=None

    def state(self):
        return (False,tuple(sorted(self.hold)))

    def step(self,views,reverse=False):
        (field,)=separate(views)
        now=tuple((j,x) for j,x in enumerate(field) if x)
        future={}
        reports=set()
        joint=set()
        for past in sorted(self.hold,reverse=reverse):
            for after,z in extend(past,now,True,1):
                reports.add(z)
                signal=int(all(tag=='again' for j,n,v,tag in z))
                if self.hold[past]:
                    for was in self.hold[past]:
                        joint.add((was,signal))
                    future[after]=set()
                else:
                    future.setdefault(after,set()).add(signal)
        self.hold={h:tuple(sorted(future[h])) for h in sorted(future)}
        assert tuple(self.hold)==tuple(sorted(self.hold))
        if joint:self.pairs=tuple(sorted(joint))
        return now,tuple(sorted(reports))

    def cross(self):
        a,b=sorted(self.hold)
        assert self.hold[a]!=self.hold[b]
        self.hold[a],self.hold[b]=self.hold[b],self.hold[a]


def category(pulses):
    # A generic equality operation, separate from the procedure keeping
    # possible pairs. Keep disagreement as such if there is any.
    return tuple(sorted({'same' if a==b else 'different' for a,b in pulses}))


def follow(old,road,levels=(2,2,2,2),*,cross=0,reverse=False):
    ordinary=copy(old)
    linked=Join(ordinary.state())
    before=linked.state()
    trace=[]
    for i,((u,v),x,y) in enumerate(zip(road,levels[::2],levels[1::2],strict=True)):
        view=pair(u,v,x,y)
        report=ordinary.step(view)
        other=linked.step(view,reverse)
        assert other==report and linked.state()==ordinary.state()
        if i==0:
            for j in range(cross):linked.cross()
        trace.append(dict(views=view,report=other,state=linked.state(),
                          flags=tuple(linked.hold[k] for k in sorted(linked.hold))))
    return dict(before=before,trace=trace,pairs=linked.pairs,use=category(linked.pairs))


def function_images(pairs):
    return {''.join(map(str,f)):tuple(sorted({f[a*2+b] for a,b in pairs}))
            for f in product((0,1),repeat=4)}


def field_paths(sequence,extra=1,cut=8):
    # Independent checker also covers a departure from the movement rule.
    routes=[(sequence[0],)]
    for places in sequence[1:]:
        routes=[s+(p,) for s in routes for p in (places,places[::-1])
            if all(min((u-v)%6,(v-u)%6)<=extra for u,v in zip(s[-1],p))]
    table=[]
    for path in routes:
        focus=path[cut-1].index(2)
        history=[set(a) for a in zip(*path[:cut])]
        bits=[]
        specific=[]
        for p in path[cut:]:
            visits=[x in seen for x,seen in zip(p,history)]
            specific.append(int(visits[focus]))
            bits.append(int(all(visits)))
            for x,seen in zip(p,history):seen.add(x)
        table.append(dict(places=path,track=tuple(p[focus] for p in path),
                          focus=tuple(specific),flags=tuple(bits)))
    return table


def witnesses():
    search=find()
    x,y=search['first'],search['second']
    assert entire(search['left'])==entire(search['right'])
    road=search['after']
    base=[]
    for row in (x,y):
        device,previous=prefix(row)
        calls=follow(device,road)
        assert follow(device,road,reverse=True)==calls
        crossed=follow(device,road,cross=1)
        assert follow(device,road,cross=2)==calls
        ordinary=display(device,road)
        assert ordinary[-1]['kept']==((1,1) in calls['pairs'])
        assert ordinary[-1]['per']
        using=field_paths(row+road)
        assert len(using)==2
        assert {r['flags'] for r in using}==set(calls['pairs'])
        assert all(r['flags']==r['focus'] for r in using)
        wider=field_paths(row+road,2)
        mismatch=[item for item in wider if item['flags'] not in calls['pairs']]
        base.append(dict(earlier=previous,joined=calls,crossed=crossed,
                         whole=using,original_rule=ordinary,
                         wider=dict(paths=len(wider),contrary=len(mismatch),
                                    example=mismatch[0] if mismatch else None),
                         binary=function_images(calls['pairs'])))
    assert base[0]['earlier'][-1][1]==base[1]['earlier'][-1][1]
    for i in range(2):
        u,v=base[i],base[1-i]
        assert u['joined']['trace']==v['crossed']['trace']
        assert u['joined']['pairs']==v['crossed']['pairs']
    signatures=[s['binary'] for s in base]
    different=[k for k in signatures[0] if signatures[0][k]!=signatures[1][k]]
    opposite=[k for k in different if set(signatures[0][k]).isdisjoint(signatures[1][k])]
    assert set(opposite)=={'0110','1001'}
    # No joining of past and future strengths is required. Try every possible
    # strength assignment for all four additional occupied positions.
    levels=[]
    for vals in product((1,2,3),repeat=4):
        outcomes=[follow(prefix(hist)[0],road,vals) for hist in (x,y)]
        assert outcomes[0]['use']==('different',) and outcomes[1]['use']==('same',)
        for t in (0,1):
            once,twice=[z['trace'][t] for z in outcomes]
            assert once['report']==twice['report'] and once['state']==twice['state']
        assert sorted(outcomes[0]['trace'][0]['flags'])==sorted(outcomes[1]['trace'][0]['flags'])
        levels.append([vals,outcomes[0]['use'],outcomes[1]['use']])
    return dict(found=search,cases=base,distinguish=different,separate=opposite,
                strength_changes=levels)

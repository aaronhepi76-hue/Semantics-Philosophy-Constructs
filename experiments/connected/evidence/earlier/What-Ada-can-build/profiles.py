"""Plan 12. The observer is not given the formula identified in the discussion."""
from itertools import product
from collections import Counter
from expressions import activity,TABLES
from record import record,read
from further import Further


def build(table,seed,worlds):
    device=Further(table)
    device.begin(seed,worlds)
    status=device.go()
    return status,device


def detailed(save=False):
    packet=read('06-activity.json')
    table=packet['normal']['known']
    unready=packet['sealed']['known']
    answers=[]
    for width in range(1,4):
        base=tuple(product((0,1),repeat=width))
        trials=(('current',base[:1]),('together',(base[0],base[-1])),('independent',base))
        for condition,worlds in trials:
            status,r=build(table,0,worlds)
            assert status=='closed'
            assert len(r.rows)==2**len(worlds)
            assert len(r.events)==2*len(r.rows)**2
            assert len({w[0] for w in r.rows})==len(r.rows)
            stages=[]
            for i,(bits,key,src) in enumerate(r.rows):
                if key=='given':intended=(0,)*len(worlds)
                elif key=='port':intended=tuple(w[src[0]] for w in worlds)
                else:
                    assert all(n<i for n in src)
                    a,b=(r.rows[k][0] for k in src)
                    intended=tuple(int(x==y) if key=='X' else int(x and not y)
                                   for x,y in zip(a,b))
                assert intended==bits
                stages.append(1+max(stages[k] for k in src) if key in ('X','Y') else 0)
            answers.append(dict(arity=width,scope=condition,inputs=worlds,rows=r.rows,
                                applications=len(r.events),appearance=stages))
            if width==3 and condition=='independent':
                record('09-uses.jsonl.gz',r.events,save=save)
            reversed_inputs=tuple(reversed(worlds))
            order,alternative=build(table,0,reversed_inputs)
            assert order==status and r.events==alternative.events
            assert all(x[0]==y[0][::-1] for x,y in zip(r.rows,alternative.rows))
            swapped=[((k,tuple(1-e for e in a)),tuple(1-o for o in v)) for (k,a),v in table]
            flipped=tuple(tuple(1-o for o in w) for w in worlds)
            state,opposite=build(swapped,1,flipped)
            assert state==status and r.events==opposite.events
            assert all(x[0]==tuple(1-v for v in y[0]) for x,y in zip(r.rows,opposite.rows))
    assert build(unready,0,base)[0]=='missing table'
    record('09-formed.json',answers,save=save)
    return [(r['arity'],r['scope'],len(r['rows']),max(r['appearance'])) for r in answers]


def all_ops(save=False):
    packet=[]
    totals=Counter()
    opening=0
    inputs=tuple(product((0,1),repeat=2))
    for x,y in product(TABLES,repeat=2):
        earlier=activity(x,y,opening)
        status,z=build(earlier['known'],opening,inputs)
        size=len(z.rows) if status=='closed' else 0
        if size==0:
            assert status=='missing table' and x[0]==y[0]==0
        else:
            assert len(z.events)==2*size**2
            # Every possible recombination really has its outcome present.
            for row1,name1,role1 in z.rows:
                for row2,name2,role2 in z.rows:
                    for rule in (x,y):
                        v=tuple(rule[2*a+b] for a,b in zip(row1,row2))
                        assert v in z.connections
        totals[str(size) if size else status]+=1
        packet.append((x,y,status,size,tuple(bits for bits,n,h in z.rows)))
    record('09-families.jsonl.gz',packet,save=save)
    record('09-counts.json',dict(totals),save=save)
    return dict(totals)


def different_inside(save=False):
    table=read('06-activity.json')['normal']['known']
    worlds=tuple(product((0,1),repeat=2))
    _,r=build(table,0,worlds)
    a,zero=r.rows[1][0],r.rows[0][0]
    one=r.combine('X',a,a)
    also=r.combine('X',zero,zero)
    assert one==also
    difference=r.combine('X',a,zero)
    assert difference!=one
    # Cut just the first input and send the same fixed 0 down that wire.
    if_left_zero=(r.combine('X',zero,a),r.combine('X',zero,zero))
    assert if_left_zero[0]!=if_left_zero[1]
    record('09-reopen.json',dict(worlds=worlds,original=(one,also),
                       left_replaced=if_left_zero,restored=(one,also)),save=save)


def run(save=False):
    d=detailed(save)
    q=all_ops(save)
    different_inside(save)
    return d,q

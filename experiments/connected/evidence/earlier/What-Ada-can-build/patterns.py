"""Plan 03. The outer apparatus makes trial variations.
Together sees only ordered marks. The transfer gets only group membership.
"""
from itertools import product,permutations,combinations,chain
from collections import Counter
from record import Circle,record,sight
from grouping import normalize,Together,apply

FORWARD=(0,1,2,3)
BACK=(0,5,4,3)


def routes(path):
    return tuple((p,(p+3)%6) for p in path)


def rules(path):
    heads=routes(path)
    return (normalize(i for row in heads for i in sorted(range(2),key=row.__getitem__)),
            normalize(p for row in heads for p in sorted(row)))


def raw(path,values):
    # Fixed alignment supplied by repetition and sorting of the current report.
    ordinary=Circle()
    frames=[]
    doses=[]
    for i,sites in enumerate(routes(path)):
        f=tuple(zip(sorted(sites),values[2*i:2*i+2]))
        view=sight(f)
        report=ordinary.step(view)
        assert report is not None and not ordinary.stopped
        assert report[0]==f
        frames.append(view)
        doses.extend(x for p,x in report[0])
    return tuple(doses),tuple(frames)


def bus(outside,flips,order=None,rounds=None):
    # Expose the complete binary variation of each outside group.
    # For six contacts this is at most 64 repeated deliveries.
    width=max(outside)+1
    alphabet=tuple(product((0,1),repeat=width))
    if rounds is not None:
        assert rounds>=len(alphabet)
        alphabet=tuple(alphabet[t%len(alphabet)] for t in range(rounds))
    if order is not None:alphabet=tuple(alphabet[i] for i in order)
    for choices in alphabet+((0,)*width,):
        yield tuple(int(choices[g]!=f) for f,g in zip(flips,outside,strict=True))


def expose(outside,flips,order,save_trace):
    r=Together()
    trace=[]
    for packet in bus(outside,flips,order,64):
        values=tuple(1+2*x for x in packet)
        receive,views=raw(FORWARD,values)
        code,groups=r.take(receive)
        if save_trace:trace.append(dict(views=views,received=receive,recurrence=code,groups=groups))
    assert r.deliver()==outside
    return r.deliver(),trace


def make_groupings(save=False):
    light,place=rules(FORWARD)
    mixed=(0,0,1,2,1,0,2,1)
    assert light!=place!=mixed and light!=mixed
    rows=[]
    for g in (light,place,mixed):
        result,trace=expose(g,(0,)*8,None,True)
        for flips in product((0,1),repeat=8):
            change,_=expose(g,flips,range(63,-1,-1),False)
            assert change==result
        rows.append(dict(observed=trace,retained=result,local_recodings=256))
    assert len({x['observed'][0]['received'] for x in rows})==1
    assert len({x['observed'][-1]['received'] for x in rows})==1
    record('02-prepared.json',rows,save=save)
    return tuple(x['retained'] for x in rows)


def current(path):
    return raw(path,tuple(x for i,sites in enumerate(routes(path)) for _,x in
                          sorted(zip(sites,((1,3) if i<3 else (2,2))))))


def reuse(earlier,save=False):
    work=[]
    for path in (FORWARD,BACK):
        magnitudes,views=current(path)
        outside=rules(path)
        actual=[apply(g,magnitudes) for g in earlier]
        target=[apply(g,magnitudes) for g in outside]
        assert actual[1]==target[1]
        if path==FORWARD:assert actual[0]==target[0]
        else:
            assert actual[0]!=target[0]
            assert actual[0][-1][-1]!=target[0][-1][-1]
        assert apply(earlier[1],magnitudes)==actual[1]
        assert apply(earlier[0],magnitudes)==actual[0]
        work.append(dict(path=path,magnitudes=magnitudes,views=views,applied=actual,
                         examiner=target,actual_grouping=outside,swapped=[actual[1],actual[0]],
                         restored=[actual[0],actual[1]]))
    # A donor differs in a single membership. A separate third group is fixed.
    x=(0,1,2,0,1,2)
    y=(0,1,2,1,1,2)
    def prepared(p):
        r=Together()
        for sample in bus(p,(1,1,0,1,0,1)):r.take(sample)
        return r.deliver()
    a,b=prepared(x),prepared(y)
    assert a==x and b==y
    sample=(1,3,3,2,1,2)
    control=apply(a,sample)
    changed=apply(b,sample)
    assert control[3][-1]==1 and changed[3][-1]==-1
    assert control[-1]==changed[-1]
    assert control==apply(a,sample)
    record('02-transfer.json',dict(trials=work,alter_one=[a,b,sample,control,changed]),save=save)


def partitions(n):
    # Examiner only. No such list is given to Together.
    if n==0:
        yield ()
        return
    for p in partitions(n-1):
        for k in range(max(p,default=-1)+2):yield p+(k,)


def fits(truth,observed):
    return all(len({y for x,y in zip(truth,observed) if x==key})==1 for key in set(truth))


def sweep(save=False):
    family=list(partitions(6))
    assert len(family)==203
    truth_table=[]
    for observed in family:
        available=[s for s in family if fits(s,observed)]
        assert observed in available
        for flips in ((0,)*6,(0,1,0,1,0,1)):
            r=Together()
            for pulse in bus(observed,flips):r.take(pulse)
            assert r.deliver()==observed
        # Ordinary fresh deliveries. A partition is detectable by the
        # full immediate-predecessor readout even when the signs coincide.
        signs=apply(r.deliver(),(1,3,2,1,2,3))
        prior=tuple(None if z[2] is None else z[2][0] for z in signs)
        truth_table.append([observed,available,prior])
    assert len({z[-1] for z in truth_table})==203
    record('02-six.json',truth_table,save=save)
    complete=[]
    for bits in product((0,1),repeat=12):
        # A common reference followed by two variations of six contacts.
        r=Together()
        r.take((0,)*6)
        r.take(bits[:6])
        p=r.take(bits[6:])[1]
        assert p==normalize(zip(bits[:6],bits[6:]))
        complete.append([bits,p])
    record('02-variation.jsonl.gz',complete,save=save)
    return dict(possible_pairs=sum(len(a) for p,a,b in truth_table),
                distinguishable=len({p for _,p in complete}))


def run(save=False):
    g=make_groupings(save)
    reuse(g,save)
    return sweep(save)

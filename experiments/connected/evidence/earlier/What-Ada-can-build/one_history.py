"""Plan 07. Physical generator and independent local rival, never recipients."""
from itertools import product,permutations
from collections import Counter
from record import record,sight,read
from arrivals import Stream,OnArrival
from journeys import PLACES,possibilities

BITS=tuple(product((0,1),repeat=2))
CHOICE=tuple(permutations(range(2)))
ACTIONS=tuple(product(CHOICE,BITS))
KEYS=tuple(zip(PLACES,PLACES[1:]+PLACES[:1]))
ORDINARY=tuple(possibilities(*key) for key in KEYS)


def fire(law,x):
    p,b=law
    return tuple(int(x[i]!=f) for i,f in zip(p,b))


def report(place,marks):
    return sight(tuple(zip(place,(1+2*marks[0],1+2*marks[1]))))


def replay_paths(save=False):
    # Learn the same table from the received displays of plan 06. Do
    # not use the saved table as an answer key inside the new recipient.
    training=Stream(2,False)
    book=read("04-prepared.json")
    for first,last,_,_ in book['views']:
        training.old=None
        training.step(first)
        training.step(last)
    links=training.links.freeze()
    assert all(opts==(possibilities(*key),) for key,opts in links)
    counts=Counter()
    for length in range(1,7):
        for code in product(range(3),repeat=length+1):
            live=OnArrival(links)
            positions=None
            for i,label in enumerate(code):
                pair=PLACES[label]
                z=live.step(sight(tuple(zip(pair,(2,2) if i else (1,3)))))
                if i==0:
                    positions=pair
                    continue
                positions=tuple(next(p for p in pair if (p-q)%6 in (0,1,5)) for q in positions)
                want=tuple(1 if p==positions[0] else -1 for p in pair)
                assert z==('ready',(want,))
                counts['prefixes']+=1
            counts['paths']+=1
    record('05-online.json',dict(connections=links,counts=dict(counts)),save=save)


def sequence(laws,begin,cycles,detour=None):
    x=begin
    yield PLACES[0],x,None
    for t in range(cycles):
        if detour is not None and t==2:
            law=((0,1),detour)
            x=fire(law,x)
            yield PLACES[0],x,law
        for k,law in enumerate(laws):
            x=fire(law,x)
            yield KEYS[k][1],x,law


def example(laws,opening=(0,1),detour=None,cycles=4,recode=None):
    r=Stream()
    plain=Stream(keep=False)
    trace=[]
    permitted={}
    previous=None
    for place,x,law in sequence(laws,opening,cycles,detour):
        sent=x
        if recode:sent=fire(((0,1),recode[place]),x)
        v=report(place,sent)
        event=r.step(v)
        assert event==plain.step(v)
        trace.append(dict(views=v,incident=event,live=plain.links.freeze()))
        if previous is not None:
            key=(previous[0],place)
            remaining={a for a in permitted.get(key,ACTIONS) if fire(a,previous[1])==sent}
            permitted[key]=remaining
            assert tuple(sorted({p for p,m in remaining}))==event['options']
            assert law[0] in event['options']
        previous=(place,sent)
    assert plain.read_again()==()
    assert plain.links.freeze()==r.links.freeze()
    return dict(trace=trace,again=r.read_again(),table=r.links.freeze())


def chosen(save=False):
    ordinary=tuple((p,(0,0)) for p in ORDINARY)
    change=((ORDINARY[0],(1,0)),)+ordinary[1:]
    common=example(ordinary)
    active=example(change)
    only_one=example(ordinary,detour=(1,0))
    both=example(ordinary,detour=(1,1))
    first_pass=[q['incident'] for q in active['trace'][1:4]]
    assert all(z['prior'] is None and len(z['options'])==2 for z in first_pass)
    for t,k in enumerate(active['trace'][4:]):
        assert len(k['incident']['options'])==1
        if t>=3:assert len(k['incident']['prior'])==1
    assert all(len(x)==2 for k,x in common['table'])
    assert all(len(x)==1 for k,x in only_one['table'] if k in KEYS)
    assert all(len(x)==2 for k,x in both['table'])
    assert any(a!=b for a,b in active['again'])
    for codes in product(BITS,repeat=3):
        alt=example(change,recode=dict(zip(PLACES,codes)))
        assert alt['table']==active['table']
    z=Stream()
    # Same start frame at each step, then a one-sided incompatible event.
    conflict=[z.step(report(PLACES[0],x)) for x in ((0,0),(0,0),(0,1))]
    assert conflict[1]['options']==CHOICE and conflict[2]['options']==()
    packet=dict(even=common,odd=active,one=only_one,both=both,conflict=conflict)
    record('05-continuous.json',packet,save=save)


def check_all(save=False):
    rows=[]
    totals=Counter()
    for raw in product(range(8),repeat=3):
        laws=tuple(ACTIONS[i] for i in raw)
        physical=tuple(p for p,m in laws)==ORDINARY
        parity=sum(sum(s) for p,s in laws)%2
        for start in BITS:
            z=example(laws,start,cycles=3)
            sizes=[len(t['incident']['options']) for t in z['trace'][1:]]
            assert sizes[:3]==[2]*3 and sizes[3:]==[2-parity]*6
            pre=[len(t['incident']['prior']) for t in z['trace'][7:]]
            assert pre==[2-parity]*3
            assert all((key,((p,) if parity else CHOICE)) in z['table']
                       for key,(p,b) in zip(KEYS,laws))
            changed=[i for i,(a,b) in enumerate(z['again']) if a!=b]
            rows.append([raw,start,sizes,changed])
            totals['odd' if parity else 'even']+=1
            totals['at_least_one_earlier_comparison_changed']+=int(bool(changed))
            if physical:totals['physical']+=1
    assert totals['odd']==totals['even']==1024
    record('05-prefixes.jsonl.gz',rows,save=save)
    record('05-counts.json',dict(totals),save=save)
    return totals


def run(save=False):
    replay_paths(save)
    chosen(save)
    return check_all(save)

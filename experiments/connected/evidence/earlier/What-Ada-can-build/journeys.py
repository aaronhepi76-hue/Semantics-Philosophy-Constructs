"""Examiner for plan 06. Original physical contacts and an anonymous
operation with the same recipient. No movements enter Local or Continue.
"""
from itertools import permutations,product
from collections import Counter
from record import Circle,sight,record
from continuing import Local,move
from circle import separate

PLACES=((0,3),(1,4),(2,5))
SEQS=tuple(product((0,1),repeat=2))


def physical(s,pulses):
    row=tuple(zip(s,pulses,strict=True))
    view=sight(row)
    (pattern,)=separate(view)
    read=tuple((i,x) for i,x in enumerate(pattern) if x)
    assert read==tuple(sorted(row))
    return view,tuple(i for i,x in read),tuple(x for i,x in read)


def possibilities(source,target):
    result=[p for p in ((0,1),(1,0)) if all((source[k]-target[i])%6 in (0,1,5)
                                              for i,k in enumerate(p))]
    assert len(result)==1
    return result[0]


def deliver(instrument,a,b,procedure,log=None):
    before,first,x=physical(a,procedure)
    p=possibilities(a,b)
    after,second,y=physical(b,tuple(procedure[k] for k in p))
    code,group=instrument.receive((first,second),x,y)
    if log is not None:
        log.append((before,after,code,group))


def sym_sample(n,other,keys,scheme='full',changes=None):
    probe=Local(n)
    samples=[]
    for r,key in enumerate(keys):
        mask=(0,)*n if changes is None else changes[r]
        for g in product((0,1),repeat=n):
            if scheme=='tied' and len(set(g))>1:continue
            if scheme=='first' and len(set(g[1:]))>1:continue
            original=other[r]
            y=tuple(int(g[u]!=m) for u,m in zip(original,mask))
            code,groups=probe.receive(key,g,y)
            samples.append((key,g,y,code,groups))
    return probe.freeze(),samples


def prepare(save=False):
    instrument=Local(2)
    log=[]
    for bits in SEQS:
        for a,b in product(PLACES,repeat=2):
            deliver(instrument,a,b,tuple(1+x*2 for x in bits),log)
    table=instrument.freeze()
    for (a,b),choices in table:assert choices==(possibilities(a,b),)
    # Remove the address distinction. Raw marks remain as before.
    masked=Local(2)
    for bits in SEQS:
        for a,b in product(PLACES,repeat=2):
            p=possibilities(a,b)
            masked.receive('*',bits,tuple(bits[k] for k in p))
    assert masked.freeze()==(('*',()),)
    earlier={}
    for n in (2,3):
        rev=tuple(reversed(range(n)))
        rotate=tuple(range(1,n))+(0,)
        for scheme in ('full','first','tied'):
            book,records=sym_sample(n,(rev,rotate),('x','y'),scheme)
            earlier[str(n)+scheme]=dict(saved=book,samples=records)
    noninjective=sym_sample(2,[(0,0)],['z'])[0]
    assert noninjective==( ('z',()), )
    record("04-prepared.json",dict(views=log,stored=table,masked=masked.freeze(),
                        symbolic=earlier,duplicating=noninjective),save=save)
    return table,earlier


def route_keys(p):return tuple(zip(p,p[1:]))


def circle_trial(stored,sites,new=False):
    keys=route_keys(sites)
    device=move(2,stored,keys)
    opening=(1,3)
    live=sites[0]
    heights=(2,2)
    raw=[]
    original=Circle()
    for t,s in enumerate(sites):
        if t:
            live=tuple(next(q for q in s if (i-q)%6 in (0,1,5)) for i in live)
        view=sight(tuple(zip(s,heights if t else opening)))
        report=original.step(view)
        assert report is not None and not original.stopped
        if new:raw.append((view,report,original.state()))
    want=tuple(live.index(i) for i in sites[-1])
    assert device.paths()==(want,)
    result=device.register(opening,heights)
    assert result==('ready',(tuple(1 if ix==0 else -1 for ix in want),))
    return dict(sites=sites,linked=device.paths(),reply=result,ordinary=raw)


def rename(book,codes):
    # Apply a different relabelling of the two slots at each place-pair.
    return tuple(((a,b),tuple(tuple(codes[a][p[j]] for j in codes[b]) for p in group))
                 for (a,b),group in book)


def circle_trials(book,save=False):
    detail=[]
    for labels in ((0,1,2,0),(0,2,1,0),(0,1,1,0),(0,1,2,0,1,2,0),(0,1,0)):
        route=tuple(PLACES[i] for i in labels)
        trial=circle_trial(book,route,True)
        affected=(PLACES[2],PLACES[0])
        corrupted=tuple((key,(options[0][::-1],) if key==affected else options)
                         for key,options in book)
        keys=route_keys(route)
        changed=move(2,corrupted,keys).register((1,3),(2,2))
        restored=move(2,book,keys).register((1,3),(2,2))
        assert restored==trial['reply']
        assert (keys.count(affected)%2==1)==(changed!=restored)
        assert move(2,book,keys+((PLACES[0],(0,2)),)).status=='no contact'
        detail.append(dict(base=trial,edit=changed,restored=restored))
    all_rows=[]
    for length in range(1,7):
        for indexes in product(range(3),repeat=length+1):
            route=tuple(PLACES[i] for i in indexes)
            trial=circle_trial(book,route)
            rule=trial['linked'][0]
            for mask in product((0,1),repeat=3):
                codes={s:((1,0) if m else (0,1)) for s,m in zip(PLACES,mask)}
                transformed=move(2,rename(book,codes),route_keys(route)).paths()
                assert transformed==(tuple(codes[route[0]][rule[j]] for j in codes[route[-1]]),)
            all_rows.append([indexes,rule,trial['reply'][1][0]])
    record("04-routes.jsonl.gz",all_rows,save=save)
    record("04-circles.json",detail,save=save)
    return Counter(tuple(x[1]) for x in all_rows)


def actual(link,word):
    # Move opening labels forward, independent of Continue's backwards lookup.
    carried=[]
    for start in range(len(next(iter(link.values())))):
        j=start
        for k in word:j=link[k].index(j)
        carried.append(j)
    return tuple(carried.index(j) for j in range(len(carried)))


def symbolic(prepared,save=False):
    rows=[]
    totals=Counter()
    compact=[]
    for n in (2,3):
        options=tuple(permutations(range(n)))
        atom=range(n)
        # Every pair of distinct or identical operations on each width.
        for a,b in product(options,repeat=2):
            key=('x','y')
            for c in product((0,1),repeat=n):
                links,_=sym_sample(n,(a,b),key,changes=(c,c[::-1]))
                assert links==( ('x',(a,)),('y',(b,)) )
            for word in ('xy','yx','xxy','yxy','xyxy','xyyyxx'):
                actual_link=actual({'x':a,'y':b},word)
                assert move(n,links,word).paths()==(actual_link,)
                compact.append([n,a,b,word,actual_link])
        for name in ('full','first','tied'):
            earlier=prepared[str(n)+name]['saved']
            for m in range(1,7):
                for word in product('xy',repeat=m):
                    stable=move(n,earlier,word).paths()
                    fresh=move(n,earlier,word,False).paths()
                    allowed=sorted({actual({'x':x,'y':y},word)
                                    for x,y in product(*dict(earlier).values())})
                    assert tuple(allowed)==stable and set(stable)<=set(fresh)
                    totals[n,name,'diff' if fresh!=stable else 'equal']+=1
                    rows.append([n,name,''.join(word),stable,fresh])
    record("04-words.jsonl.gz",rows,save=save)
    record("04-exact.jsonl.gz",compact,save=save)
    assert len(move(2,prepared['2tied']['saved'],'xx').paths())==1
    assert len(move(2,prepared['2tied']['saved'],'xy').paths())==2
    assert len(move(3,prepared['3tied']['saved'],'xx').paths())==3
    assert len(move(3,prepared['3tied']['saved'],'xxxxxx').paths())==1
    return totals


def run(save=False):
    book,earlier=prepare(save)
    circles=circle_trials(book,save)
    varying=symbolic(earlier,save)
    return circles,varying

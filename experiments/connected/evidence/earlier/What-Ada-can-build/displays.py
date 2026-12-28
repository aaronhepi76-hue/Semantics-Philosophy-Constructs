"""Plans 13 and 14. World, independent application, controls and record."""
from collections import Counter
from itertools import combinations,permutations,product
from record import record
from acts import encode,Expressions
from expressions import X,Y,call
from further import Further
from reaching import Reach,engage

FAMILIES=('free','tied','difference','opposite','direct','conditional','latch')


def display(family,places):
    a,b,d=places
    if family=='free':return a,b,d
    if family=='tied':return a,b,a
    if family=='difference':return a,b,a^b
    if family=='opposite':return a,b,1^a^b
    if family=='direct':return a,b,a^b,d
    if family=='conditional':return a,b,a^b^d,d
    if family=='latch':return a*d,b*d,(a^b)*d
    raise KeyError(family)


class Instrument:
    def __init__(self,family,assignment=(0,1,2)):
        self.family=family
        self.assignment=assignment
        self.places=None

    def __call__(self,move):
        if move is None:self.places=[0,0,0]
        else:
            act,mark=move
            self.places[self.assignment[act]]=mark
        return display(self.family,self.places)


def arrive(sealed=False):
    first=Expressions(0,1,fallow=sealed)
    while True:
        t=first.send()
        if t is None:break
        name,marks=t
        first.arrive(encode(call(X if name=='X' else Y,marks),1))
    return first


def use(first,f,order=(0,1,2),assign=(0,1,2),extend=True):
    reach=Reach(order,tuple(first.marks),extend)
    engage(reach,Instrument(f,assign))
    assert not reach.collisions
    return reach


def margins(rows):
    # Remove all identifiers and all locations in the sequence of deliveries.
    return tuple((c,tuple(sorted(Counter(tuple(s[i] for i in c)
        for s in rows).items()))) for k in (1,2) for c in combinations(range(len(rows[0])),k))


def automatic(ledger,rows):
    z=Further(ledger)
    z.begin(0,rows)
    assert z.go()=='closed'
    return z


def read_out(z,rows):
    # Outside reader follows two actually generated applications.
    # The receiving generator did not require this arrangement as an input.
    dest={(n,i,j):k for n,i,j,k,_ in z.events}
    a,b,c=[z.connections[t] for t in tuple(zip(*rows))[:3]]
    once=dest['X',a,b]
    twice=dest['X',once,c]
    return dict(ids=(a,b,c,once,twice),first=z.rows[once][0],second=z.rows[twice][0],
                patterns=len(z.rows),acts=len(z.events))


def test_new(f,reach):
    # Fresh instrument. Try each representative route anew before two calls.
    device=Instrument(f)
    whole=[]
    for old,route in reach.routes.items():
        seen=device(None)
        for act in route:seen=device(act)
        assert seen==old
        a,b,c=seen[:3]
        p=call(X,(a,b))
        whole.append((seen,p,call(X,(p,c))))
    return whole


def archive_first(save):
    first=arrive()
    ledger=first.log.carry()
    slim=arrive(True)
    before={}
    routes={}
    for f in FAMILIES:
        r=use(first,f)
        routes[f]=r
        rows=tuple(r.routes)
        short=use(first,f,extend=False)
        blocked=use(slim,f)
        assert len(blocked.routes)==1
        z=automatic(ledger,rows)
        result=read_out(z,rows)
        possible={display(f,p) for p in product((0,1),repeat=3)}
        assert (set(rows)==possible)==(f!='latch')
        assert result['patterns']==2**len(rows)
        before[f]=dict(rows=rows,ways=tuple(r.routes.values()),trials=r.receipts,
            calls=sum(len(w) for w,_ in r.receipts),resets=len(r.receipts),
            pairs=margins(rows),one_step=tuple(short.routes),sealed=tuple(blocked.routes),
            forecast=result,full_set=sorted(possible),formed=z.rows)
        record('10-'+f+'.jsonl.gz',z.events,save=save)
    record('10-before.json',before,save=save)
    after={}
    for f,r in routes.items():
        after[f]=test_new(f,r)
        _,single,double=zip(*after[f])
        assert before[f]['forecast']['first']==single
        assert before[f]['forecast']['second']==double
    assert len(set(before['difference']['forecast']['second']))==1
    assert set(before['opposite']['forecast']['second'])=={1}
    assert set(before['free']['forecast']['second'])=={0,1}
    record('10-return.json',after,save=save)
    return before


def pair_test(before,save):
    ledger=arrive().log.carry()
    one,two=before['direct'],before['conditional']
    assert one['pairs']==two['pairs'] and one['rows'][0]==two['rows'][0]
    assert before['difference']['pairs']==before['opposite']['pairs']
    keys=lambda row:(row[0],row[1],row[3])
    a=tuple(sorted(one['rows'],key=keys))
    b=tuple(sorted(two['rows'],key=keys))
    def attach(left,right):
        return tuple(p[:2]+(q[2],)+p[3:] for p,q in zip(left,right,strict=True))
    variants={'same':a,'exchange':attach(a,b),'other':b,'restore':attach(attach(a,b),a),
              'reorder':a[::-1],'both_reordered':b[::-1]}
    evidence={}
    for name,v in variants.items():
        z=automatic(ledger,v)
        result=read_out(z,v)
        evidence[name]=(v,result)
        assert margins(v)==one['pairs']
    def get(n):return evidence[n][1]
    assert get('same')==get('restore')
    assert get('exchange')==get('other')
    assert get('exchange')['second']==tuple(w[3] for w in b)
    assert set(get('same')['second'])=={0}
    assert get('same')['first']==get('other')['first']
    for orig,reverse in (('same','reorder'),('other','both_reordered')):
        for part in ('first','second'):
            assert get(orig)[part]==get(reverse)[part][::-1]
    record('10-exchange.json',evidence,save=save)


def renamings(before,save):
    first=arrive()
    checks=[]
    orders=tuple(permutations(range(3)))
    for f,order,assignment in product(FAMILIES,orders,orders):
        run=use(first,f,order,assignment)
        assert sorted(run.routes)==sorted(before[f]['rows'])
        checks.append((f,order,assignment,tuple(run.routes.items())))
    record('10-reordered.jsonl.gz',checks,save=save)


def run(save=False):
    before=archive_first(save)
    pair_test(before,save)
    renamings(before,save)
    return {k:(len(v['rows']),len(v['one_step']),v['resets'],v['calls'],
              v['forecast']['second']) for k,v in before.items()}

"""Plan 04. Compare live possibilities with full assignments of variations."""
from itertools import combinations,product
from collections import defaultdict,Counter
from record import record
from grouping import Partial,spread

FAMILY=((0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2))
EDGES=((0,1),(0,2),(1,2))
OPEN=((0,0,None),(None,0,0),(0,None,0))
BLOCK=((0,0,None),(None,0,0),(1,None,0))


def pairwise(family):
    return tuple(tuple(sorted({int(g[i]==g[j]) for g in family})) for i,j in EDGES)


def take(rows,limit=None):
    p=Partial(limit)
    trace=[]
    for row in rows:
        options=p.take(row)
        trace.append(dict(received=row,groups=options,
                          conventions=tuple(p.possibilities[g] for g in options),
                          separate=pairwise(options)))
    return trace,p.possibilities


def prepare(save=False):
    out=[]
    prepared=[]
    for case in (BLOCK,OPEN):
        trace,p=take(case)
        fewer,q=take(case,2)
        one,r=take(case,1)
        out.append(dict(all=trace,two=fewer,one=one))
        prepared.append((p,q,r))
    assert set(prepared[0][0])==set(FAMILY[1:])
    assert set(prepared[1][0])==set(FAMILY)
    assert not prepared[0][2] and prepared[1][2]
    assert pairwise(prepared[0][0])==pairwise(prepared[1][0])
    assert pairwise(prepared[0][1])==pairwise(prepared[1][1])
    record('03-partial.json',out,save=save)
    return prepared


def use(prepared,save=False):
    out=[]
    for z in prepared:
        variants=[]
        for book in z:
            offered=spread(book,0,0)
            cuts=spread({g:x for g,x in book.items() if len(set(g))==3},0,0)
            singles=tuple(spread(book,i,x) for i in range(3) for x in (0,1))
            def solo(t,i):return all(y is None for k,y in enumerate(t) if i!=k)
            both=any(all(any(solo(t,i) for t in spread({g:h},i,0)) for i in (0,1))
                     for g,h in book.items())
            apart=all(any(solo(t,i) for t in spread(book,i,0)) for i in (0,1))
            assert both==((0,1,2) in book)
            variants.append(dict(offers=offered,all_reached=any(None not in a for a in offered),
                                 isolated=cuts,singles=singles,linked=both,apart=apart))
        out.append(variants)
    assert not out[0][0]['all_reached'] and out[1][0]['all_reached']
    for a,b,c in out:
        assert a['singles']==b['singles']
        assert a['linked'] and not b['linked'] and a['apart'] and b['apart']
    assert out[0][2]['offers']==()
    record("03-delivery.json",out,save=save)


def complete():
    # Independent outside table of all complete physical assignments. Each
    # source takes one of two values on each of the three occasions.
    full=defaultdict(lambda:defaultdict(set))
    for p in FAMILY:
        k=len(set(p))
        for old in product((0,1),repeat=3*k):
            for reverse in product((False,True),repeat=3):
                visible=tuple(int(old[t*k+p[j]]!=reverse[j]) for t in range(3) for j in range(3))
                response=tuple(int(reverse[0]!=reverse[j]) if p[j]==p[0] else None for j in range(3))
                full[visible][p].add(response)
    assert len(full)==512
    return full


def sweep(save=False):
    full=complete()
    table=[]
    counts=Counter()
    joint=defaultdict(set)
    for flat in product((None,0,1),repeat=9):
        rows=tuple(flat[i:i+3] for i in (0,3,6))
        p=Partial()
        for r in rows:options=p.take(r)
        sent=set(spread(p.possibilities,0,0))
        expected=defaultdict(set)
        for f in product(*[(0,1) if x is None else (x,) for x in flat]):
            for g,outputs in full[f].items():
                expected[g].update(outputs)
        assert options==tuple(sorted(expected))
        assert sent==set().union(*expected.values())
        projected=pairwise(options)
        joint[projected].add(options)
        code=''.join('1' if x in options else '0' for x in FAMILY)
        counts[code]+=1
        offered=sorted(''.join('.' if item is None else str(item) for item in q) for q in sent)
        table.append([''.join('.' if x is None else str(x) for x in flat),code,offered])
    info=dict(order=FAMILY,count=dict(counts),collisions=[[k,sorted(v)] for k,v in joint.items() if len(v)>1])
    record("03-table.jsonl.gz",table,save=save)
    record("03-counts.json",info,save=save)
    return info


def run(save=False):
    prepared=prepare(save)
    use(prepared,save)
    return sweep(save)

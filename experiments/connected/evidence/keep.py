"""The result of one automatic use becomes material for a later one.
Only the ordered surviving pairs and fixed public operations pass."""
from pathlib import Path
from itertools import product
from collections import Counter
import sys,json,gzip
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import HERE,deposit
from four import codes,choices,laws,surround
from more import outside
from same import make
from live import permitted


def stock():
    with gzip.open(HERE/'records/24-formed.jsonl.gz') as f:
        first=json.loads(next(f))
    register=tuple(map(tuple,first['calibration']))
    assert register==codes
    # These are registered pieces in the order of that calibration.
    parts=tuple(first['members']['none'])
    assert parts==choices
    return register,parts


def compatible(register,received):
    return [(i,j) for i,x in enumerate(register) for j,y in enumerate(register)
            if (x[0],y[1])==received]


def by_change(register,received,allowed):
    return tuple((i,j) for i,j in compatible(register,received) if (i,j) in allowed)


def by_contacts(register,received,side,changes):
    # Latent component can be either bit. All possible old and later
    # component settings admitted by the supplied condition are retained.
    def matches(i,j,u,v):
        a,b=side
        return ((a is None or (u^register[i][1])==a)
                and (b is None or (v^register[j][0])==b))
    return tuple((i,j) for i,j in compatible(register,received) if
                 any(matches(i,j,r,r^d) for r,d in product((0,1),changes)))


def margins(options):
    left=sorted({i for i,j in options})
    right=sorted({j for i,j in options})
    return tuple(product(left,right))


def make_all(register):
    first=[]
    derived=[]
    for report in codes:
        possible=compatible(register,report)
        assert len(possible)==4
        for mask in range(16):
            # Add all edges outside the four. Every source row has
            # a possible successor even when the observed cell is empty.
            exclude={pair for k,pair in enumerate(possible) if not mask&(1<<k)}
            rule=[(i,j) for i in range(4) for j in range(4) if (i,j) not in exclude]
            assert len(set(i for i,j in rule))==4
            kept=by_change(register,report,rule)
            first.append(dict(heard=report,mask=mask,rule=rule,kept=kept))
        for side in codes:
            compute=lambda s,change:by_contacts(register,report,s,change)
            common=compute(side,(0,))
            crossed=compute(side,(1,))
            free=compute(side,(0,1))
            separate=[compute(s,(0,)) for s in ((side[0],None),(None,side[1]))]
            assert len(common)==len(crossed)==2 and not set(common)&set(crossed)
            assert free==margins(common)==margins(crossed)==separate[0]==separate[1]
            derived.append(dict(report=report,side=side,common=common,crossed=crossed,
                            free=free,separate=separate))
    return first,derived


def prepare(kept,parts,frames):
    # Every position is assembled from just a retained pair coordinate,
    # a reference into the shared catalogue, and a new surrounding.
    return [[(make(parts[i],f),make(parts[j],f)) for f in frames] for i,j in kept]


def apply(rows,returns):
    if not rows:
        return ('!'*256,)*2
    bits=[[(returns[x],returns[y]) for x,y in pairs] for pairs in rows]
    effects=['','']
    for a,b in product(range(16),repeat=2):
        pairs=[(s[a][0],s[b][1]) for s in bits]
        effects[0]+=str(permitted([x&y for x,y in pairs]))
        effects[1]+=str(permitted([int(x==y) for x,y in pairs]))
    return tuple(effects)


def canonical():
    reg,parts=stock()
    rows,samples=make_all(reg)
    deposit('26-prior.json',dict(register=reg,parts=parts,records=rows,contacts=samples))
    frames=[surround(i) for i in range(2,18)]
    before=[]
    for rec in rows:
        links=rec['kept']
        before.append(dict(full=prepare(links,parts,frames),
                           separate=prepare(margins(links),parts,frames),
                           first=prepare(links[:1],parts,frames)))
    routed=[{k:prepare(rec[k],parts,frames) for k in ('common','crossed','free')} for rec in samples]
    deposit('26-acts.jsonl.gz',before+routed)
    # The actual new actions were assembled above. This outside reader
    # has already been used in 24, where only separate effects were tested.
    stock0=laws(codes)
    table={make(x,f):outside(make(x,f),stock0) for x in parts for f in frames}
    result=[{k:apply(v,table) for k,v in rec.items()} for rec in before+routed]
    totals=[]
    for i,r in enumerate(codes):
        blocks=result[i*16+1:i*16+16]
        whole={b['full'][0] for b in blocks}
        alone={b['separate'][0] for b in blocks}
        fixed={b['first'][0] for b in blocks}
        assert len(whole)==15 and len(alone)==9 and len(fixed)==4
        assert result[16*i]['full']==('!'*256,)*2
        changed1=sum(rec['full']!=rec['separate'] for rec in blocks)
        changed2=sum(rec['full']!=rec['first'] for rec in blocks)
        totals.append((r,len(whole),len(alone),len(fixed),changed1,changed2))
    # Effects 5=0101 and 3=0011 read old B and new A in this calibration.
    k=16*5+3
    for rec,r in zip(samples,result[64:]):
        s,t=rec['side']
        expected=int(s==t)
        assert int(r['common'][1][k])==expected
        assert int(r['crossed'][1][k])==1-expected
        assert r['free'][1][k]=='?'
    deposit('26-uses.jsonl.gz',result)
    deposit('26-totals.json',totals)
    print('distinct conjunctions, changes vs separate and first',totals)


def side_history():
    # Examiner: recompute actual readings for all held histories and
    # compare what is feasible under each stated grant, including a false one.
    reg,_=stock()
    check=[]
    counts=Counter()
    for i,j,u,v in product(range(4),range(4),(0,1),(0,1)):
        report=(reg[i][0],reg[j][1])
        readings=(u^reg[i][1],v^reg[j][0])
        frozen=by_contacts(reg,report,readings,(0,))
        changed=by_contacts(reg,report,readings,(1,))
        open_set=by_contacts(reg,report,readings,(0,1))
        good=int(reg[i][1]==reg[j][0])
        sense=lambda s:permitted([int(reg[h][1]==reg[k][0]) for h,k in s])
        answers=list(map(sense,(frozen,changed,open_set)))
        assert (i,j) in open_set and (i,j) in (frozen if u==v else changed)
        assert answers[u^v]==good and answers[1-(u^v)]!=good and answers[-1]=='?'
        counts[u==v,answers[0]==good]+=1
        check.append((i,j,u,v,report,readings,good,answers))
    deposit('26-origin.json',check)
    print('side component stable, forced agreement matches',counts)


if __name__=='__main__':
    canonical()
    side_history()

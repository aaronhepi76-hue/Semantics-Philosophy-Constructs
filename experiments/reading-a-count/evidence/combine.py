"""Compile one response from the unknown count at J and clipped other counts."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction
from itertools import product
from bench import names, exclude, q, d, label, mask, give, active, emit
from field import State
from schedule import Builder, J, K, perform, prefix
from compare import histories, z, checked, fixed, at
from scalar import compile_part


def shift(builder, site, amount):
    m = len(builder.sites)-2
    down = max(0,(-amount+m-1)//m)
    builder.times('S'+site,down)
    builder.times(site+'C',amount+m*down)


def offset_others(b, target, value):
    for i in exclude(b.sites[1:-1],target):
        shift(b,i,-value)


def digits(bounds):
    w, N = {}, 1
    for i,L in bounds.items():
        w[i] = N
        N *= L+1
    return w,N


def codebook(bounds,R,rule):
    w,N = digits(bounds)
    labels = {}
    for values in product(range(R+1),*(range(v+1) for v in bounds.values())):
        r,*others = values
        t = dict(zip(bounds,others))
        labels[N*r+sum(w[i]*t[i] for i in bounds)] = int(rule(r,t))
    assert set(labels) == set(range((R+1)*N))
    return labels


def make(bounds,R,bits):
    w,N = digits(bounds)
    b = Builder(len(bounds)+3)
    assert set(bounds) == set(exclude(b.sites[1:-1],J))
    assert set(bits) == set(range((R+1)*N))
    expand = compile_part(b.sites,{r:N*r for r in range(R+1)})
    expand.append(b)
    offset_others(b,J,expand.repeats)
    for i,L in bounds.items():
        for h in reversed(range(L)):
            shift(b,i,-h)
            for k in range(w[i]):
                b.force('S')
                b.put(J,i,f'write-{i}-{h}-{k}')
            shift(b,i,h)

    b.put(key='written')  # forced silence for inspecting the common cut
    answer = compile_part(b.sites,{i:i for i in bits},bits)
    answer.append(b)
    offset_others(b,J,answer.repeats)
    reverse = compile_part(b.sites,{i:i//N+i%N for i in bits})
    reverse.append(b)
    offset_others(b,J,reverse.repeats)
    for i,L in bounds.items():
        for h in range(L):
            for k in range(w[i]):
                cut = h+w[i]*h+k
                shift(b,i,-cut)
                b.force(exclude(b.sites,'S'+i))
                b.put(J,i,f'complete-{i}-{h}-{k}')
                shift(b,i,cut)
        b.count(i+J,w[i]*L)
        offset_others(b,i,w[i]*L)

    H = expand.H+answer.H+reverse.H
    m = len(bounds)+1
    for i in bits:
        parts = expand.pairs[i//N], answer.pairs[i], reverse.pairs[i]
        assert tuple(map(sum,zip(*parts))) == (H,m*H)
    return fixed(b,H,m*H)


def odd(r,t):
    return (r+sum(t.values()))%2


def inspect(bounds,R,values):
    m = len(bounds)+1
    sites = names(m+2)
    bits = codebook(bounds,R,odd)
    plan = make(bounds,R,bits)
    w,N = digits(bounds)
    stats = []
    second_count = 0
    for values_at_sites in product(range(R+1),*values):
        r,*others = values_at_sites
        t = {i:min(x,bounds[i]) for i,x in zip(bounds,others)}
        target = (r+sum(t.values()))%2
        args = {J:r,**dict(zip(bounds,others))}
        for index,old in enumerate(histories(sites,args)):
            second = index==0 and r==0 and sum(others)==1
            run = checked(old,plan,target,second=second)
            second_count += second
            stored = run.reads['written'].before
            assert z(stored) == r*N+sum(w[i]*t[i] for i in bounds)
            assert run.reads['read'].seen=='S'
            for i in bounds:
                assert z(stored,i)==args[i]+w[i]*t[i]
                pair = q(stored,i,J)-q(old,i,J)
                assert pair == w[i]*t[i]
                increments = q(run.end_core,i,J)-q(old,i,J)
                extra = sum(w[h]*bounds[h] for h in bounds if h!=i)
                assert increments==w[i]*bounds[i]+Fraction(extra,m-1)
            if index==0:
                stats.append([r,*others,z(stored),str(d(run.reads['read'].before,J)),target])
    return dict(sites=sites,order=list(bounds),bounds=bounds,R=R,
                table=''.join(str(bits[i]) for i in sorted(bits)),
                read=at(plan),contacts=len(plan.contacts),gain=plan.gain,
                checked=2*len(stats),second=second_count,
                pair_before_equalisation={i:str(w[i]*bounds[i]+Fraction(
                    sum(w[h]*bounds[h] for h in bounds if h!=i),m-1)) for i in bounds},
                columns=['J',*bounds,'written','read D in first history','pulse'],rows=stats)



def contribution():
    bits = codebook({'A':1},1,odd)
    plan = make({'A':1},1,bits)
    index = at(plan,'write-A-0-0')
    old = prefix(2,[('A','')])
    other = prefix(2,[('','')])
    # These histories give J the same row, pulse inputs and contacts to begin.
    j = names(4).index(J)
    assert old.loads[j] == other.loads[j] and old.pulses == other.pulses
    intact = checked(old,plan,1,second=True)
    quiet = checked(other,plan,0)
    tag = 'write-A-0-0'
    missed = perform(old,plan,{tag:('drop','S')})
    skipped = perform(old,plan,{tag:('skip_pair','A'+J)})
    assert label(intact.reads[tag].after)==label(skipped.reads[tag].after)
    assert label(missed.reads[tag].after)==J
    assert q(intact.reads[tag].after,J,'A')-q(skipped.reads[tag].after,J,'A')==1
    # Recompute the next step without A. No listener was intermediate there.
    before = intact.reads[tag].after
    high,mid,_ = plan.contacts[index]
    assert not mid and active(before,'A')
    absent = State(before.pulses & ~mask(4,'A'),before.loads)
    assert give(before,high,mid) == give(absent,high,mid)
    table = []
    for what,r in zip(('other','intact','miss S','skip AJ'),(quiet,intact,missed,skipped)):
        visit = r.reads['read']
        a = r.reads[tag]
        table.append([what,label(a.after),str(d(visit.before,J)),active(visit.after,J)])
    assert [v[-1] for v in table]==[0,1,0,0]
    return dict(write=index,next_high=high,next_middle=mid,read=at(plan),contacts=len(plan.contacts),
                columns=['history or intervention','at write','later input','later pulse'],cases=table)


if __name__=='__main__':
    records = [inspect({'A':1},1,([0,1,2,5],)),
               inspect({'A':1,K:1},1,([0,1,3],[0,1,2])),
               inspect({K:1,'A':1},1,([0,1,3],[0,1,2])),
               inspect({'A':2},2,([0,1,2,5],))]
    emit(dict(runs=records,intervention=contribution()))

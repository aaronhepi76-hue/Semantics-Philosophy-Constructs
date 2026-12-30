"""Two-prefix argument for a single fixed ordinary result on edited states.
Test execution depends only on its inputs and which pulses occur.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import combinations,product
from collections import Counter
from contacts import F, emit, on, q, d, label, send, centred, run, names, edges, build
from shifts import check, signature


def result(s,test):
    if test=='different':
        readings=[]
        for cue in ('2','3'):
            s=send(send(s,cue),'','1')
            readings.append(on(s,1))
        return int(readings[0]!=readings[1])
    if test=='immediate':
        return on(send(s,'','3'),3)
    if test=='on 2':
        return on(send(send(s,'2'),'','3'),3)
    if test=='relay':
        return on(run(s,['1',('','2'),('','3')]),3)
    if test=='picture':
        return on(run(s,['1',('','23'),('','4')]),4)
    raise ValueError(test)


def inverse(n,ops):
    # Every prefix here is forced. The sum over a full size class is uniform.
    out=[]
    for group in ops:
        assert isinstance(group,tuple) and all(isinstance(k,int) for k in group)
        if 2<=len(group)<n:
            out.extend(c for c in combinations(names(n),len(group)) if c!=tuple(sorted(group)))
    return out


def local_move(s,site,test):
    """Seek an actual incident increase that changes T at fixed final mask.
    Failure of this bounded search would mean unknown, except where a proof
    of constancy is available separately.
    """
    n=len(s.loads)
    choices=((),)+tuple((x,) for x in names(n))
    alphabet=edges(n)
    # In the three-site relay starting at Q12=1, Q13>Q23>Q12
    # requires five whole increases. One comes from the final edge.
    for length in range(5 if n==3 else 4):
        for initial in product(alphabet,repeat=length):
            for p in choices:
                t=list(initial)+[p]
                z=run(s,t)
                v=result(z,test)
                for other in names(n):
                    if other==site:
                        continue
                    e=tuple(sorted((site,other)))
                    if result(run(s,[e]+t),test)!=v:
                        return t,e
    return None


def both(a,b,test):
    n=len(a.loads)
    candidate=check(a,b)
    if candidate is None:
        return {'kind':'same all ordinary pulses'}
    u,i,answers=candidate
    assert centred(run(a,u+inverse(n,u)))==centred(a)
    moved=local_move(a,i,test)
    swap=False
    if moved is None:
        swap=True
        a,b=b,a
        moved=local_move(a,i,test)
    if moved is None:
        assert test=='different' and n==3
        for v in (a,b):
            delta=q(v,1,2)-q(v,1,3)
            assert delta.denominator!=1
            assert result(v,test)==1
        return {'kind':'variable pulses, inactive test'}
    t,e=moved
    other=next(k for k in e if k!=i)
    fired=on(send(run(a,u),(other,),(i,)),i)
    assert fired==answers[int(swap)]
    via=u+[((other,),(i,))]+inverse(n,u)+t
    alt=([] if fired else [e])+t
    pairs=[]
    for initial in (a,b):
        z=run(initial,via)
        y=run(initial,alt)
        assert z.pulses==y.pulses
        pairs.append([result(y,test),result(z,test)])
        if initial==b:
            assert centred(z)==centred(y)
    assert pairs[0][0]!=pairs[0][1] and pairs[1][0]==pairs[1][1]
    # Restore the given ordering in the public record.
    if swap:
        pairs.reverse()
    forced,conditional=map(list,zip(*pairs))
    assert (sum(forced)==1) != (sum(conditional)==1)
    return {'kind':'forced' if sum(forced)==1 else 'conditional',
            'site':i,'edge':e,'wrote_in_variable_domain':fired,'swapped':swap,
            'conditional_inputs':via,'conditional':conditional,'forced_inputs':alt,'forced':forced}


def selected():
    single=lambda x:build(3,[x,0,0])
    a,b=single(F(1,2)),single(F(3,2))
    assert both(a,b,'different')['kind']=='variable pulses, inactive test'
    assert result(a,'different')==result(b,'different')==1
    assert result(single(0),'different')==0
    # Present positivity differs, table and all translated contrasts agree.
    p,q0=build(3,[1,0,0],(3,)),build(3,[1,0,0],(1,))
    assert signature(p)[1]==signature(q0)[1] and signature(p)[0]!=signature(q0)[0]
    assert both(p,q0,'on 2')['kind']=='conditional'
    # Forced-only changes cannot carry a previous difference outside row 3
    # to the direct cue at that row.
    assert a.loads[2]==b.loads[2]
    absent=both(a,b,'on 2')
    assert absent['kind']=='conditional'
    return {'only_mask':both(p,q0,'immediate'),'unseen_row':absent,
            'only_second_domain_varies':both(a,single(0),'different'),
            'no_active_domain':both(a,b,'different'),
            'not_recoverable':both(single(F(1,4)),a,'on 2')}


def samples(n):
    m=len(edges(n))
    first=[build(n,[val]+[0]*(m-1)) for val in
           (0,F(1,4),F(1,2),1,F(3,2))]
    second=[build(n,[F((j*k+1)%7,k+2) for j in range(m)],(k,))
            for k in range(1,n+1)]
    # Same loads, distinct previous sets, plus a nonzero uniform table.
    other=[build(n,[1]+[0]*(m-1),(3,)),build(n,[F(2,5)]*m)]
    return first+second+other


def many(n):
    s=samples(n)
    tests=('different','immediate','on 2','relay') if n==3 else ('immediate','on 2','relay','picture')
    summary={}
    for test in tests:
        counts=Counter()
        records={}
        for i,j in combinations(range(len(s)),2):
            item=both(s[i],s[j],test)
            counts[item['kind']]+=1
            if item['kind'] in ('forced','conditional'):
                records.setdefault(item['kind'],[i,j,item])
        summary[test]=[dict(counts),records]
    return {'starting_points':[[label(z),[str(q(z,i,j)) for i,j in edges(n)]] for z in s],
            'test_results':summary}


if __name__=='__main__':
    emit({'formats':'Sites 1-based. A forced group is a list. A nested pair gives high, intermediate.',
          'cases':selected(),'three':many(3),'four':many(4)})

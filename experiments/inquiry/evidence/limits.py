"""Independent checks of the investigator's inferences. No recipient
is handed these counts, formulae, tables or solutions."""
from pathlib import Path
import sys,itertools
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from criticism import Reconsider
from returns import dump,sha,partitions
plan=sha('Before-the-general-checks.txt')
assert plan=='b84ba6a964193e14921f1f69b04f7cc142d0c3aaf734c67513b13150f6be25f2'
product=itertools.product
perms=itertools.permutations
def full_table(n,shared,both):
    # Individually enumerate total sheets and permutations. Compare
    # with the critic, which extends a partial placement recursively.
    rows=[]
    for bits in product((0,1),repeat=2*n):
        for order in perms(range(n)):
            counts=tuple(bits[k]+bits[n+m] for k,m in enumerate(order))
            if not both and 2 in counts:continue
            if shared and len({bool(x) for x in counts})>1:continue
            assoc=[0]*(2*n)
            for i,j in enumerate(order):
                assoc[i]=n+j;assoc[n+j]=i
            rows.append((tuple(assoc),bits,bool(counts[0])))
    return rows
def check_critic():
    results=[]
    for n in range(1,4):
        for shared,both in product((False,True),repeat=2):
            cases=full_table(n,shared,both)
            totals=Counter();lengths=Counter()
            for entries in product((None,0,1),repeat=2*n):
                c=Reconsider('P'*n+'M'*n,0,shared,both)
                c.examine(n)
                for j,v in enumerate(entries):
                    if v!=None:c.accept(j,v)
                filtered={r for r in cases if all(r[1][k]==v for k,v in c.marks.items())}
                actual={(r.assignment,r.old,r.continued) for r in c.records()}
                assert filtered==actual
                a,b=({u for eq,u,_ in filtered if (eq[0]==n)==v} for v in (True,False))
                report=c.consider()
                assert set(report['possible'])=={k[0] for k,_,_ in filtered}
                ans={v for k,u,v in filtered}
                assert report['old']==('stopped' if ans=={False} else 'continued' if ans=={True} else 'open')
                condition='inconsistent' if not a and not b else 'withdraw' if not a else 'required' if not b else 'open' if a==b else 'ask'
                assert report['state']==condition
                totals[condition]+=1
                if condition=='ask':
                    lab,check=report['prospect']
                    lengths[len(check)]+=1
                    own,rival=(a,b) if lab=='supports' else (b,a)
                    permits=lambda s,sub:any(all(v[k]==val for k,val in sub) for v in s)
                    assert permits(own,check) and not permits(rival,check)
                    assert all(permits(rival,check[:k]+check[k+1:]) for k in range(len(check)))
                    assert all(i not in c.marks for i,v in check)
                if a and b:
                    c.single=True
                    one=c.consider()
                    informative=[j for j in range(2*n) if {u[j] for u in a}!={u[j] for u in b}]
                    assert (one['request'] in informative if informative else one['request'] is None)
            results.append(dict(n=n,shared=shared,both=both,possibilities=len(cases),
                            partial=sum(totals.values()),outcomes=totals,arities=lengths))
    return results

def possible(bits,orders):
    """Direct partial-completion test. Unknowns outside this trial can
    all stay quiet. At the anchor consider each possible old outcome."""
    n=len(bits)//2
    partners=set();work=set();mates=set()
    for pattern in orders:
        if any(bits[x]==bits[y+n]==1 for x,y in enumerate(pattern)):continue
        partners.add(pattern[0])
        mates.add(pattern.index(0))
        val=bits[n+pattern[0]]
        if val is None:work.update((0,1))
        else:work.add(val)
    return partners,work,mates
def partial():
    results=[]
    for n in range(2,6):
        outcomes=Counter();examples={}
        orders=list(perms(range(n)))
        for tail in product((None,0,1),repeat=2*n-2):
            v=(0,)+tail[:n-1]+(0,)+tail[n-1:]
            high=v.count(1)
            friends,work,mates=possible(v,orders)
            if high>n:
                assert not friends
                outcomes['impossible']+=1;continue
            assert bool(friends) and friends!={0} and (0 in friends)==(high<n)
            assert work==({1} if high==n else {0} if all(x==0 for x in v[n:]) else {0,1})
            condition='apart' if high==n else ('stop' if work=={0} else 'open')
            outcomes[condition]+=1
            if condition=='apart':
                assert friends=={j for j,v in enumerate(v[n:]) if v==1}
                assert mates=={j for j,v in enumerate(v[:n]) if v==1}
                if len(friends)>1 and len(mates)>1:
                    examples.setdefault('both still have alternatives',dict(places=v,P=sorted(friends),M=sorted(mates)))
                if len(friends)>1:examples.setdefault('P still has alternatives',dict(places=v,P=sorted(friends),M=sorted(mates)))
        assert bool('both still have alternatives' in examples)==(n>=4)
        results.append(dict(n=n,total=sum(outcomes.values()),outcomes=outcomes,examples=examples))
    return results
def unreliable():
    summary=[]
    for n in range(2,5):
        patterns=list(perms(range(n)))
        for errors in range(3):
            found=Counter()
            for x in product((0,1),repeat=2*n-2):
                w=(0,)+x[:n-1]+(0,)+x[n-1:]
                considered=set()
                for e in range(errors+1):
                    for blank in itertools.combinations([i for i,b in enumerate(w) if b==1],e):
                        bits=tuple(a if j not in blank else 0 for j,a in enumerate(w))
                        considered.update(possible(bits,patterns)[0])
                required=max(0,sum(w)-errors)
                assert bool(considered)==(required<=n)
                assert (0 in considered)==(required<n)
                found['impossible' if not considered else 'open' if 0 in considered else 'apart']+=1
            summary.append(dict(n=n,spuriously_high_at_most=errors,truth=found))
    # A possible further trial, even if both of its slots were missed.
    coverage=[]
    for n in range(2,5):
        new=list(perms(range(n+1)))
        for tail in product((0,1),repeat=2*n-2):
            if sum(tail)!=n:continue
            v=(0,)+tail[:n-1]+(None,0)+tail[n-1:]+(None,)
            answers=possible(v,new)[0]
            assert 0 in answers and len(answers)>1
            coverage.append((n,v))
    return summary,coverage

def sums():
    tests=[]
    for n,top in [(1,2),(2,2),(2,3),(3,2)]:
        places=range(n);points=range(2**n)
        flips=[(i,j,tuple((x,x|(1<<i),x|(1<<j),x|(1<<i)|(1<<j)) for x in points
                     if not (x&((1<<i)|(1<<j))))) for i,j in itertools.combinations(places,2)]
        ways=[]
        for p in partitions(n):
            masks=[sum(1<<i for i in places if p[i]==k) for k in sorted(set(p))]
            ways.append((p,masks))
        counts=Counter();example=None
        for values in product(range(top+1),repeat=2**n):
            counts['tables']+=1
            pairs=set();directions=set()
            sign=lambda a,b:(a>b)-(a<b)
            for i,j,corners in flips:
                for a,b,c,d in corners:
                    if values[d]-values[c]!=values[b]-values[a]:pairs.add((i,j))
                    if sign(values[d],values[c])!=sign(values[b],values[a]) or sign(values[d],values[b])!=sign(values[c],values[a]):
                        directions.add((i,j))
            assert directions<=pairs
            if directions<pairs:
                counts['hidden']+=1
                if example is None:example=dict(table=values,exact=sorted(pairs),sign=sorted(directions))
            for p,masks in ways:
                counts['divisions']+=1
                joined=all(p[i]==p[j] for i,j in pairs)
                rebuilt=all(values[k]==values[0]+sum(values[k&m]-values[0] for m in masks) for k in points)
                assert joined==rebuilt
        tests.append(dict(n=n,maximum=top,counts=counts,example=example))
    # Count up to one. All marks may be separate in the old work.
    total=[sum(x) for x in product(range(2),repeat=2)]
    clipped=[min(t,1) for t in total]
    independent=[(0,1),(2,3)]
    recombined=[(0,2),(1,3)]
    moved=[]
    for v in product((0,1),repeat=4):
        def amount(links):return sum(any(v[k] for k in link) for link in links)
        moved.append((v,amount(independent),amount(recombined)))
    return dict(checks=tests,plain=total,clipped=clipped,after=moved)
def main():
    defects,coverage=unreliable()
    print(dump(dict(plan=plan,complete=check_critic(),partial=partial(),
                    unreliable=defects,extra=coverage,independence=sums())))
if __name__=='__main__':main()

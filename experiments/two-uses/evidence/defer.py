"""How many pasts give different replies to the stipulated complete cycles?"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product
from collections import Counter, defaultdict
from bench import F, d, emit, groups, totals
from many import ready, counts, destinations, cycle, check, start, first_call, close


def disclose(s,k):
    sites=destinations(s)
    t,bits=check(s,'',''.join(i*k for i in sites))
    result=tuple(bits[j*k:(j+1)*k] for j in range(len(sites)))
    for got,r in zip(result,counts(s),strict=True):
        assert got==tuple(int(j<r) for j in range(k))
    assert not any(counts(t))
    return tuple(map(sum,result))


def all_states(m,k,mixed):
    initial=ready(m)
    sites=destinations(initial)
    current=Counter({initial:1})
    # No calls, or all lists from 0 through length 3.
    calls=[''.join(seq) for length in range(4 if mixed else 1)
           for seq in product(sites,repeat=length)]
    collection=[]
    for age in range(1,k+1):
        nxt=Counter()
        for s,mass in current.items():
            for subset in groups(sites):
                for word in calls:
                    z,bits=check(s,subset,word)
                    nxt[z]+=mass
        current=nxt
        assert sum(current.values())==(2**m*len(calls))**age
        answers=defaultdict(set)
        by_total=defaultdict(set)
        for s in current:
            r=counts(s)
            observed=disclose(s,age)
            answers[r].add(observed)
            by_total[totals(s)].add(observed)
            if age<=m:
                assert all(t%(m+1)==n for t,n in zip(totals(s)[1:-1],r,strict=True))
        assert len(answers)==(age+1)**m
        assert all(v=={vec} for vec,v in answers.items())
        joins=sum(len(opts)>1 for opts in by_total.values())
        collection.append([age,sum(current.values()),len(current),len(by_total),joins,len(answers)])
    return collection


def matched(m,same_calls):
    rows=[]
    for first,second in [('A','B'),('B','A')]:
        s=ready(m)
        g,a=('AB',first) if not same_calls else (first,'AB')
        s,_=check(s,g,a)
        for _ in range(m+int(same_calls)):
            s,_=check(s,second,'')
        z,_=start(s,'')
        after,output=check(s,'',destinations(s))
        assert counts(s)[destinations(s).index(first)]==0
        assert counts(s)[destinations(s).index(second)]==m+1
        assert output==tuple(int(second==i) for i in destinations(s))
        rows.append([g,a,second,totals(s),counts(s),d(z,'A','S'),output])
    assert rows[0][3]==rows[1][3] and rows[0][4]!=rows[1][4]
    return rows


def delayed(m):
    initial=ready(m)
    s=initial
    sites=destinations(s)
    for i in range(37):
        s,_=check(s,sites,'B'*(i%4+1))
    first=[]
    for g in ('','A'):
        t,r=check(s,g,'A'*40)
        first.append(r)
    assert [j for j,(a,b) in enumerate(zip(*first),1) if a!=b]==[38]
    rows=[]
    for extra in range(m+2):
        for erased in (None,0):
            a,_,p=cycle(initial,'A','A'*(1+extra),erase=erased)
            rem=counts(a)[0]
            assert rem==(max(m-extra,0) if erased is not None else 0)
            u,r=check(a,'','A'*(m+1))
            assert sum(r)==rem
            rows.append([extra,erased is not None,sum(p),rem,sum(r)])
    return [counts(s),[sum(r) for r in first],rows]


def lost_current(m):
    # Withhold the present S signal at one read, varying its position.
    z,_=start(ready(m),'A')
    result=[]
    for index in range(m):
        s=z
        hist=[]
        for j,partner in enumerate('C'*(m-1)+'S'):
            s,bit=first_call(s,'A',partner,stop=(index==j))
            hist.append(bit)
        s=close(s)
        before=counts(s)[0]
        futures=[]
        for _ in range(2):
            # The initial count may be negative. The normal induction
            # is not used for an interrupted activity.
            s,a,b=cycle(s,'A','A')
            futures+=list(b)
        if index<m-1:
            assert before==-1 and futures==[0,1]
        else:
            assert before==m and futures==[1,1]
        result.append([index+1,hist,before,futures])
    return result


if __name__=='__main__':
    emit(dict(state_columns=['cycles','histories','states','total vectors',
                             'totals with conflicting answers','different replies'],
              no_call_histories={m:all_states(m,k,False) for m,k in [(2,5),(3,4),(4,3),(5,2)]},
              m2_mixed=all_states(2,4,True),
              matched_columns=['first receipt','first calls','all further receipts',
                               'totals S first C last','counts','A on S','following activity in site order'],
              matched={m:{'same':matched(m,True),'different':matched(m,False)} for m in range(2,8)},
              delayed_columns=['after 37','successes without / with one new A',
                               'extra calls, interrupted, first successes, remaining, next successes'],
              delayed={m:delayed(m) for m in range(2,7)},
              local_columns=['loss at call step','immediate responses','residual','two further responses'],
              one_cue={m:lost_current(m) for m in range(2,7)}))

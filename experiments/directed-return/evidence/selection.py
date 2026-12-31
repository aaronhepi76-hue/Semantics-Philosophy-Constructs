"""Selection and first use beyond the earlier light, always compared before interpretation."""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from collections import Counter
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shift import bits,places,build,cut,film,blocks_to_event,through


def start(t,k,role):
    o,i,u,x=role
    rate=t.t
    offset=t.base-t.strength(t.initial,'a',t.V[0])
    assert abs(offset-rate)<rate*rate
    outside=offset+4*rate
    d=[outside]*t.n
    d[o]=outside+(k+1)*rate-1
    d[i]=outside+rate-1
    d[u]=outside+k*rate
    return d


def phases(t,k,role):
    """Combine identical active sets arithmetically, only on the examiner side."""
    d=start(t,k,role)
    threshold=0
    groups=[]
    while max(d)>threshold:
        members=[j for j,f in enumerate(d) if f>threshold]
        floor=min(d[j] for j in members)
        quantum=F(1,len(members))-t.t
        count=ceil((floor-threshold)/quantum)
        assert count>=1
        groups.append((bits(members),count))
        threshold+=count*quantum
    if k>=1:
        assert groups[-1]==(1<<role[2],1)
    else:
        assert len(groups)==1 and groups[0][0].bit_count()==t.n-2
    return groups


def exact_count(t,k):
    assert k>=t.d-1
    a=t.base-t.strength(t.initial,'a',t.V[0])
    fall=F(1,t.n-1)-t.t
    first=ceil((a+4*t.t)/fall)
    both=ceil((a+(k+5)*t.t-1-first*fall)/(F(1,2)-t.t))
    return first+max(both,0)+1


def event(t,k,side,centre=1,sign=1,verify=False):
    role,a,b=film(t.n,centre,sign)
    o,i,u,x=role
    state=cut(t,a,b,k,side)
    if verify:
        assert state==cut(t,a,b,k,side,direct=True)
    predictions=phases(t,k,role)
    prior=[mask for mask,num in predictions for _ in range(num)]
    blocks=len(prior)
    assert k>0 and 2*blocks*(t.d-2)>=4*(k-21*t.d)
    if k>=t.d-1:
        assert blocks==exact_count(t,k)
    two=blocks_to_event(t,state,2,blocks+2)
    three=blocks_to_event(t,state,3,blocks+2)
    tally=Counter()
    for j,((reset,mid,stopped),(s2,m2,last)) in enumerate(zip(two,three,strict=True)):
        assert mid==stopped==m2 and s2==reset
        assert t.visible(mid)==prior[j]
        assert t.active(reset)=={'a'} and t.active(mid)=={'a',*t.lights(prior[j])}
        current=t.visible(last)
        if j<blocks-1:
            is_pair=prior[j].bit_count()==2
            assert current==(1<<i if is_pair else 0)
            assert last.loads==mid.loads
        else:
            assert current==bits([i,x])
            assert t.amount(mid,t.V[x])>0
            omit=t.visit(mid,(),t.V,omit=(t.V[u],t.V[x]))
            omit_companion=t.visit(mid,(),t.V,omit=('a',t.V[x]))
            assert t.visible(omit)==1<<i and omit_companion==last
            assert t.visible(t.visit(mid,(),t.V))==current
        tally[current.bit_count()]+=1
    assert j+1==blocks and prior[-1]==1<<u
    # Two contacts again after a single response. With no new partners nothing changes.
    after=list(through(t,mid,2,2))
    assert all(t.active(z)=={'a'} and z.loads==mid.loads for _,z,_ in after)
    return blocks,t.amount(mid,t.V[x]),tally


def short_examples():
    for grid in (False,True):
        t=build(16,grid)
        for k in (1,24,25,26,27,235):
            blocks,amt,_=event(t,k,False,verify=True)
            if not grid and k==1:
                assert blocks==7 and amt==F(34,9)
            yield [grid,k,blocks,str(amt)]


if __name__=='__main__':
    print(json.dumps(list(short_examples()),indent=2))

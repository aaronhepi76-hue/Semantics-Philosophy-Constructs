"""The forward passage and a prepared starting difference without a film."""
from pathlib import Path
from collections import Counter
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from passage import (read,build,film,advance,flow,prepare,bits,places,single,pulses,shape)


def stop(t,line):
    assert t.active(line[0])==t.active(line[1])=={'a'}
    assert t.active(line[2])==set()
    assert line[0].loads==line[1].loads==line[2].loads
    assert next(flow(t,line[2],1))==tuple(line)


def test(t,k,i=1,sign=1):
    role,a,b=film(t.n,i,sign)
    o,_,u,x=role
    number,*one=single(t,a,b,k)
    support=read(t,one[2])
    assert [j for j,f in enumerate(support) if f>0]==[x]
    assert all(-1<value<=0 for j,value in enumerate(support) if j not in role)
    assert 0<support[x]<=1
    assert support[i]<-1
    # At the critical boundary the rounded preparation can move a tie.
    assert support[u]<=-1
    extra=int(support[o]>-1)
    if not t.rounded:
        assert extra==int(k>=t.d-6)
    series=advance(t,one,t.n+1)
    length=t.n-2+extra
    for j,(reset,middle,third) in enumerate(series[:length]):
        pos=(u+sign*j)%t.n
        pair=bits([(pos-1)%t.n,(pos+1)%t.n])
        assert t.active(reset)=={'a'}
        assert t.active(middle)=={t.V[pos],'a'}
        assert t.active(third)==set(t.lights(pair))
        # The sole middle cost and two third gains before the next reset.
        before,after,last=map(lambda s:read(t,s),(reset,middle,third))
        assert before[pos]>0 and after[pos]==before[pos]-(t.d-1)
        assert all(last[l]==after[l]+((pair>>l)&1) for l in range(t.n))
        if j+1<length:
            assert last[(pos+sign)%t.n]>0 and last[(pos-sign)%t.n]<=0
    stop(t,series[length])
    return length,number,series


def rival(t,k,i=1,sign=1):
    count,num,series=test(t,k,i,sign)
    role,a,b=film(t.n,i,sign)
    o,_,u,x=role
    blocked=[i] if count==t.n-1 else [i,o]
    initial=prepare(t,u,blocked)
    compared=list(flow(t,initial,len(series)))
    assert pulses(compared)==pulses(series)
    assert all(c.loads!=s.loads for cset,sset in zip(compared,series,strict=True)
               for c,s in zip(cset,sset,strict=True))
    stop(t,compared[count])
    return count


def marks(t):
    neighbours=(1,3)
    answers=[]
    for active in ((),(1,),(3,),neighbours):
        frame=prepare(t,2,active)
        first,second=flow(t,frame,2)
        assert shape(t,first)==[[2],[1,3]]
        assert t.visible(second[1])==bits(set(neighbours)-set(active))
        answers.append(dict(suppressed=list(active),next=places(t.visible(second[1]))))
    return answers


def cases():
    rows=[]
    differences=[]
    totals=Counter()
    for n in (*range(16,26),31,32,37,41,53,64):
        d=n+11
        delays=list(range(1,d-1)) if n<=25 else [1,3,d-7,d-6,d-3,d-2]
        for grid in (False,True):
            t=build(n,grid)
            visits=0
            lengths=Counter()
            for k in delays:
                size,start,seq=test(t,k)
                lengths[size]+=1
                visits+=3*(start-1+len(seq))
                totals['passages']+=1
                if size!=n-2+int(k>=d-6):
                    differences.append([n,grid,k,size])
                if not grid and k in (1,d-7,d-6,d-2):
                    assert rival(t,k)==size
                    totals['film_free_comparisons']+=1
            rows.append(dict(n=n,grid=grid,comparisons=len(delays),visits=visits,
                             passage_sizes=dict(lengths)))
    for grid in (False,True):
        t=build(16,grid)
        for k in (1,20,21,25):
            for i in range(16):
                for s in (-1,1):
                    if grid:
                        test(t,k,i,s)
                    else:
                        rival(t,k,i,s)
                        totals['oriented_film_free']+=1
                    totals['oriented']+=1
    return dict(totals=dict(totals),rows=rows,rounded_exceptions=differences,
                marks_at_16=marks(build(16)))


if __name__=='__main__':
    print(json.dumps(cases(),sort_keys=True,indent=2))

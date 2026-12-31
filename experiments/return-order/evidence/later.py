"""Earlier eligibility can change which later partner matters."""
from pathlib import Path
from fractions import Fraction as F
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from passage import single,build,read,flow,advance,shape,places,bits,cut
from field import State
from orders import stop
from redirect import altered


def first(t, k, blocks=3):
    number,*start=single(t,3,6,k)
    return number,advance(t,start,blocks)


def change_back(t):
    data=[]
    for k in (25,26,27):
        num,seq=first(t,k)
        shapes=list(map(lambda r:shape(t,r),seq))
        assert shapes[:2]==[[[2],[1,3]],[[3],[2,4]]]
        assert shapes[2][0]==([2,4] if k==26 else [4])
        at=read(t,seq[0][2])[2]
        assert at=={25:-F(13,7),26:-F(3,5),27:-F(121,10)}[k]
        assert read(t,seq[1][2])[2]==at+1
        data.append(dict(k=k,block=num,first_three=shapes,entry_2_after_pair=str(at)))
    return data


def constant_p(t):
    number,seq=first(t,290)
    assert number==30
    actual=cut(t,3,6,290,False)
    seen=[]
    for j in range(1,number+1):
        reset=t.visit(actual,'a',())
        mid=t.visit(reset,'a',t.V)
        if j==number:
            assert t.visible(mid)==bits([1,2]) and read(t,reset)[1]==1
            break
        seen.append(t.visible(mid).bit_count())
        actual=t.visit(mid,'p',t.V)
    assert seen==[15]*7+[2]*22
    # One-time replacement at the end of a different prefix.
    single_use=altered(t,seq[0],'other_partner')
    next_block=next(flow(t,single_use,1))
    assert t.visible(next_block[1])==1<<3
    return dict(block=number,single_replacement_next=3,
                replacing_every_time=places(t.visible(mid)))


def distant(t):
    num,seq=first(t,414)
    assert num==39
    r,mid,ordinary=seq[1]
    assert read(t,seq[0][2])[0]==read(t,seq[0][2])[2]==-F(1,10)
    amount=t.amount(mid,'V0')
    assert amount==F(121,315)
    side=t.visit(mid,(),t.V,omit=('V3','V2'))
    # Compute the altered local drives for both recipients before combining pulses.
    more=t.visit(mid,(),t.V,omit=('V3','V0'))
    assert not t.lit(more,'V0') and not t.lit(side,'V2')
    partial=State(mid.pulses & ~(1<<t.ix['V3']),mid.loads)
    active=tuple(v for v in t.V if t.amount(partial if v in ('V2','V0') else mid,v)>0)
    both=t.visit(mid,active,())
    assert t.visible(both)==(t.visible(side)&t.visible(more))
    data=[]
    for third,expected in zip((ordinary,side,both),([0,2,4],[0,4],[4]),strict=True):
        line=next(flow(t,third,1))
        assert places(t.visible(third))==expected
        assert places(t.visible(line[1]))==(expected if len(expected)>1 else [])
        if len(expected)==1:
            stop(t,line)
        data.append([expected,shape(t,line)[0]])
    return dict(block=num,drive_at_zero=str(amount),third_then_next=data)


if __name__=='__main__':
    t=build(16)
    print(json.dumps(dict(change=change_back(t),other=constant_p(t),distant=distant(t)),indent=2,sort_keys=True))

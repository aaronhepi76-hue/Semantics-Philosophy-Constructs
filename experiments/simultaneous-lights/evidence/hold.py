"""Same contacts after the 28th visit. Never use step signs to generate a pulse."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from field import State, drive
from histories import films, bits
from twelve import build


def joined(n,pair):
    x,y = [i for i in range(n) if pair >> i & 1]
    return (x-y)%n in (1,n-1)


def follow(t, initial, duration, frozen=False):
    states = [initial]
    for _ in range(duration):
        next_state = t.visit(states[-1],(),t.V)
        if frozen:
            next_state = State(next_state.pulses,states[-1].loads)
        states.append(next_state)
    return states


def read(t, before, mask=None):
    # Intercept before p only. Nobody else is given intermediate input on this visit.
    exposed = before if mask is None else State(before.pulses & mask,before.loads)
    return t.lit(t.visit(exposed,(),('p',)),'p')


def restored_p(t, state):
    return t.change(state,[('p',x,-t.gain(state,'p',x)) for x in t.sites if x!='p'])


def induction(t, first, centre):
    """An exact two-visit induction on full link increments and all visual drive slopes."""
    sides = ((centre-1)%t.n, (centre+1)%t.n)
    change = [(t.V[sides[0]],t.V[sides[1]],1)]
    second,third,fourth = follow(t,first,3)[1:]
    assert t.visible(first)==1<<centre and t.visible(second)==bits(sides)
    assert third == t.change(first,change) and fourth == t.change(second,change)
    for old,new,following in ((first,third,second),(second,fourth,third)):
        assert old.pulses == new.pulses
        for j,v in enumerate(t.V):
            f = t.amount(old,v)
            slope = t.amount(new,v)-f
            predicted = 0 if j not in sides else (t.t if old is first else t.t-1)
            assert slope == predicted
            # The drive is affine at fixed incoming pulses and fixed per-cycle increment.
            # Active signs must stay strictly positive, quiet signs must stay nonpositive.
            if t.lit(following,v):
                assert f > 0 and slope >= 0
            else:
                assert f <= 0 and slope <= 0


def prefix(t,a,b):
    return t.sequence(t.initial,t.prefix(a,b)+t.suffix(None))


def test(t,a,b,arrivals,counts):
    n=t.n
    run=prefix(t,a,b)
    prop_a=joined(n,a)
    prop_b=joined(n,b)
    translate=prop_b and len(set(arrivals.values()))==1
    exchange=prop_b and a==b
    exterior=prop_b and not translate and not exchange
    initial=run[-1]
    expected=0 if not prop_b else (a&b if n>=16 and translate else b)
    assert t.visible(initial) == expected
    assert expected==(0 if not prop_b else (a&b if n>=16 and (a&b).bit_count()==1 else b))
    def reply(lights):
        if lights.bit_count()==2 and joined(n,lights):
            return lights
        return bits(i for i in range(n) if not lights & ~bits(((i-1)%n,i,(i+1)%n)))
    assert t.visible(run[8])==reply(a)
    recalled=b | (a if prop_a and n>15 else 0)
    r=(recalled^b).bit_count()
    assert t.visible(run[13])==recalled and t.visible(run[17])==((1<<n)-1)^recalled
    assert t.visible(run[14])==reply(recalled)
    for pos in (14,18):
        active=sorted(t.active(run[pos-1]))
        share=F(1,2+r if pos==14 else n-2-r)
        assert len(active)-1==share.denominator
        x,y=active[:2]
        assert t.strength(run[pos-1],x,y)-t.strength(run[pos-2],x,y)==share
    assert t.visible(run[24]) == t.visible(run[25]) == 0
    assert all(t.gain(initial,'p',v)==0 for v in t.V)
    assert sum(initial.loads[t.ix['p']])-sum(t.initial.loads[t.ix['p']])==t.scale
    assert read(t,initial)==prop_b
    states=follow(t,initial,6)
    persists=translate and n>=16
    if persists:
        centre=(a&b).bit_length()-1
        induction(t,initial,centre)
        sides=bits(((centre-1)%n,(centre+1)%n))
        assert [t.visible(z) for z in states]==[a&b,sides,a&b,sides,a&b,sides,a&b]
        assert t.visit(run[-2],(),t.V,skip=t.V[centre]) == State(0,initial.loads)
        counts['two_phase_certificates']+=1
    else:
        if not prop_b or exchange:
            stop=1
        elif exterior and n==7:
            stop=2
        else:
            stop=3
        assert [t.visible(z) for z in states]==[expected if i<stop else 0 for i in range(7)]
    # A helper p tested in place of the next V-only visit.
    prior=states[3]
    assert read(t,prior)==persists
    assert read(t,restored_p(t,prior))==persists
    assert t.amount(prior,'p')==prior.pulses.bit_count()*(1+t.t)
    assert not read(t,prior,0)
    for v in t.lights(t.visible(prior)):
        assert read(t,prior,1<<t.ix[v])
        counts['single_deliveries']+=1
    blank=t.visit(initial,(),())
    assert blank==State(0,initial.loads)
    assert not read(t,follow(t,blank,3)[-1])
    if persists:
        reinstated=t.visit(blank,t.lights(a&b),())
        assert reinstated == initial
    frozen=follow(t,initial,3,frozen=True)
    assert read(t,frozen[-1])==(prop_b and not exchange)
    if exchange or exterior:
        retained=State(initial.pulses,run[-2].loads)
        late=follow(t,retained,3)
        assert read(t,late[1])
        assert read(t,late[3])==(exterior and n>=8)
        if exchange:
            assert all(t.amount(retained,v)==6*t.t for v in t.lights(b))
            assert not t.visible(late[2])
    counts['films']+=1
    counts['p_at_29']+=read(t,initial)
    counts['p_at_32']+=read(t,prior)
    counts['p_at_32_frozen']+=read(t,frozen[-1])
    counts['extra_at_14']+=int(bool(r))


def four(n):
    for initial in ((n-1,0),(1,2),(1,0),(n-1,2)):
        yield bits(initial),3,{i:1 if (i-x)%n==1 else -1 for i,x in enumerate(initial)}


def sweep(n,rounded):
    t=build(n,rounded)
    counts=Counter()
    full=n<=19
    for a,b,directions in (films(n,2) if full else four(n)):
        test(t,a,b,directions,counts)
    if full:
        assert counts['p_at_29']==4*n
        assert counts['p_at_32']==(2*n if n>=16 else 0)
        assert counts['p_at_32_frozen']==3*n
    return dict(n=n,rounded=rounded,full=full,counts=counts)


if __name__ == '__main__':
    rows=[sweep(n,r) for n in (*range(7,20),21,32,53,128) for r in (False,True)]
    print(json.dumps(rows,indent=2,sort_keys=True))

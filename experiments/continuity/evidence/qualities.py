"""The examiner selects courses. Neither input stream knows the other order.
Locations are marked in fresh earlier inputs, never by a source identifier."""
import itertools,json,sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest
from deliveries import CHANGES
import together
plan=digest('Before-two-qualities.txt')
assert plan=='ecea0db25bdd7ac9b5b0e198a3cc9c4bb5b3ac24986bd483a8e6f1818ef52864'
assert digest('serial.py')=='d53eee06801a19e1fdc77916408e61a2defffaa59bd738c76ec2dd5627329908'
# The third and fourth changes from the earlier schedules are onsets.
# New contributions here always have strength two.
ALL=tuple(itertools.permutations(tuple((i,2 if s else 0) for i,s in CHANGES)))
ORIGIN=(0,3)
CURRENT=(1,2)
ALT=(0,1)*4
FLIP=(1,0)*4
L_TO_L=((0,0),(1,2),(3,0),(2,2))
L_TO_H=((3,0),(1,2),(0,0),(2,2))
REFRESH=tuple((i,j,2) for j in CURRENT for i in (0,1))


def feed(m,xs,log=None):
    for signal in xs:
        m=together.change(m,signal)
        if log is not None:
            log.append(dict(delivered=signal,current=m[1],joint=m[2],state=m[0]))
    return m


def prepare(orders,raised,pattern=ALT,log=None):
    m=together.blank(4)
    initial=tuple((i,j,2+int(j in raised[i])) for j in ORIGIN for i in (0,1))
    start=feed(m,initial,log)
    streams=[iter(order) for order in orders]
    return feed(start,((i,*next(streams[i])) for i in pattern),log)


def status(m):
    assert m[2]==tuple(a==b=='below' for a,b in zip(*m[1]))
    return dict(below=tuple(tuple(j for j in CURRENT if signs[j]=='below') for signs in m[1]),
                both=tuple(i for i in CURRENT if m[2][i]))


def reverse_rough(m):
    # Current signs stay fixed. Only the two live earlier amounts move.
    states,views,joint=m
    row,waiting=states[1]
    revised=row[:1]+(row[2],row[1])+row[3:]
    return (states[:1]+((revised,waiting),),views,joint)


def one_case(orders,raised):
    log=[]
    point=prepare(orders,raised,log=log)
    fixed=feed(point,REFRESH,log)
    moved=reverse_rough(point)
    assert moved[1:]==point[1:]
    replaced=feed(moved,REFRESH)
    back=reverse_rough(moved)
    assert back==point and feed(back,REFRESH)==fixed
    expected=tuple(sorted(set(status(fixed)['below'][0])&
                          {3-j for j in status(fixed)['below'][1]}))
    assert status(replaced)['both']==expected
    return dict(orders=orders,raised=raised,log=log,
                actual=status(fixed),exchanged=status(replaced),restored=status(feed(back,REFRESH)))


def route(order):
    target=[]
    for place in ORIGIN:
        raised=((place,),())
        here=feed(prepare((order,order),raised),REFRESH)
        active=status(here)['below'][0]
        assert len(active)<=1
        target.append(active[0] if active else None)
    return tuple(target)


def reordered(a,b,raised):
    pair=(a,b)
    states=set()
    interim=set()
    # Hold order within each quality, vary interleaving of the streams.
    for positions in itertools.combinations(range(8),4):
        schedule=tuple(0 if i in positions else 1 for i in range(8))
        log=[]
        m=prepare(pair,raised,schedule,log)
        states.add(feed(m,REFRESH))
        interim.add(tuple(k['joint'] for k in log[4:]))
    assert len(states)==1
    return dict(interleavings=70,different_joint_traces=len(interim),different_final_states=len(states))


def main():
    outcome=Counter()
    choices=((),(0,),(3,),(0,3))
    routes={order:route(order) for order in ALL}
    variations=0
    changed=0
    for a,b in itertools.product(ALL,repeat=2):
        route_a,route_b=routes[a],routes[b]
        bijection=(set(route_a)==set(route_b)==set(CURRENT))
        aligned=bijection and route_a==route_b
        shape='aligned' if aligned else 'crossed' if bijection else 'not separate'
        whole=[]
        for raised in itertools.product(choices,repeat=2):
            point=prepare((a,b),raised)
            final=feed(point,REFRESH)
            observed=status(final)
            other=feed(prepare((a,b),raised,FLIP),REFRESH[::-1])
            assert final==other
            assert status(point)==observed
            expected=tuple(tuple(sorted({dest for j,dest in zip(ORIGIN,r)
                                  if j in marks and dest is not None}))
                           for r,marks in zip((route_a,route_b),raised))
            assert observed['below']==expected
            assert set(observed['both'])==set(expected[0]).intersection(expected[1])
            altered=feed(reverse_rough(point),REFRESH)
            after=status(altered)
            assert after['below'][0]==expected[0]
            assert after['below'][1]==tuple(sorted(3-i for i in expected[1]))
            assert feed(reverse_rough(reverse_rough(point)),REFRESH)==final
            changed+=observed['both']!=after['both']
            variations+=1
            if all(len(c)==1 for c in raised):
                if bijection:
                    assert bool(observed['both'])==((raised[0]==raised[1])==aligned)
                whole.append((raised,observed['both']))
        # Two diagonal cases must both appear, separately and at distinct places.
        diagonal=[hit for key,hit in whole if key[0]==key[1]]
        infer=all(len(h)==1 for h in diagonal) and diagonal[0]!=diagonal[1]
        assert infer==aligned
        outcome[shape]+=1
    assert outcome=={'aligned':8,'crossed':8,'not separate':560}
    examples={}
    interleavings={}
    for orderkey,pair in [('aligned',(L_TO_L,L_TO_L)),('crossed',(L_TO_L,L_TO_H))]:
        for key,raised in [('same earlier',((0,),(0,))),('different earlier',((0,),(3,)))]:
            name=orderkey+' | '+key
            examples[name]=one_case(pair,raised)
            interleavings[name]=reordered(*pair,raised)
    print(json.dumps(dict(plan=plan,orders=outcome,variations=variations,edited_responses=changed,
                          route_check=[dict(order=o,earlier_to_now=r) for o,r in routes.items()],
                          examples=examples,interleavings=interleavings),indent=1,sort_keys=True))
if __name__=='__main__':
    main()

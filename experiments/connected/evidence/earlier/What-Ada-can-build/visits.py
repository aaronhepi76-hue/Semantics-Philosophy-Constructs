"""Plan 25. The connection to the older experiment is manufactured here."""
from itertools import product,permutations
from record import record,sight,Circle
from joint_old import Join
from conditions import UseTogether
from passage_tests import FIRST,TEST
from passage import organise_input
from counterforms import reply

BEFORE=('04 05 45 34 23 12 12 02','14 05 45 34 23 23 12 02')
NEXT='01 05'
AB=((2,1,1,0),(2,2,0,0))


def pulses(key,rotation=0,reverse=1,swap=0):
    visits=tuple(tuple(sorted((rotation+reverse*int(z))%6 for z in frame))
                 for frame in (BEFORE[key]+' '+NEXT).split())
    original=Circle()
    rows=[]
    for i,places in enumerate(visits):
        views=sight(tuple((j,2) for j in places))
        old=original.step(views)
        assert not original.stopped
        if i==7:saved=Join(original.state())
        if i>=8:
            assert old==saved.step(views)
            assert original.state()==saved.state()
        if i==8:
            for j in range(swap):saved.cross()
        extra=() if i<7 else tuple(saved.hold.items())
        rows.append((views,old,original.state(),extra))
    # Outside construction of all physical histories. This part does
    # not enter the recurrent process.
    real=[visits[:1]]
    for frame in visits[1:]:
        real=[past+(here,) for past in real for here in permutations(frame)
              if all((u-v)%6 in (0,1,5) for u,v in zip(past[-1],here))]
    forms=set()
    for route in real:
        tag=tuple(int(all(route[t][i] in [step[i] for step in route[:t]]
                          for i in (0,1))) for t in (8,9))
        forms.add(tag)
    if swap%2==0:assert forms==set(saved.pairs)
    return dict(views=rows,pulses=saved.pairs,paths=real,physical=tuple(sorted(forms)))


def scene(plan,rel,inputs=(0,0),**opts):
    a=UseTogether(plan)
    for mark in inputs:a.read(mark)
    return a.apply(rel,**opts)


def show(save):
    p=organise_input(TEST,FIRST)
    early=[pulses(i) for i in range(2)]
    u,v=(item['pulses'] for item in early)
    assert u==((0,1),(1,0)) and v==((0,0),(1,1))
    assert all(a[:3]==b[:3] for a,b in zip(early[0]['views'][-2:],early[1]['views'][-2:]))
    assert all(pulses(i,swap=2)['pulses']==early[i]['pulses'] for i in (0,1))
    assert all(pulses(i,swap=1)['pulses']==early[1-i]['pulses'] for i in (0,1))
    device=UseTogether(p)
    assert tuple((t[0],t[2]) for t in device.cases)==((AB[0],1),(AB[1],0))
    record('20-forms.json',dict(history=early,forecast=device.cases,act=device.act,
                              crossings=[pulses(i,swap=1) for i in (0,1)]),save=save)
    samples=[]
    for k in (0,1):
        links=early[k]['pulses']
        cases={x:scene(p,links,law=x) for x in ('given','inverted','either','separate','cut')}
        cases.update(first=scene(p,links,(0,None)),second=scene(p,links,(None,0)),
                     changed=scene(p,links,(0,1)),extra=scene(p,links,exception=(0,)),
                     free=scene(p,links,confirmed=((0,0),)),both=scene(p,links,(1,1)),
                     flip=scene(p,links,(1,0),held=1))
        cases['only_retained']=scene(p,links,exception=(0,),narrow=cases['given']['operating'])
        assert cases['given']['operating']==(AB if k else AB[1:])
        assert all(cases[t]['operating']==cases['given']['operating']
                   for t in ('inverted','either','only_retained'))
        assert all(cases[t]['operating']==AB for t in ('separate','cut','first','second','extra'))
        assert cases['free']['operating']==AB[1:]
        assert cases['changed']['operating']==(tuple() if k else AB[:1])
        assert cases['flip']['operating']==(tuple() if k else AB[1:])
        samples.append(cases)
    record('20-conditions.json',samples,save=save)
    return p


def wider(p,save):
    # Two possible actual devices which gave the same entire earlier activity.
    pair=[
        {'q':(2,(0,0,0,0)),'r':(1,(1,0)),'u':(1,(0,0)),'v':(0,(1,))},
        {**FIRST.rules,'u':(0,(0,)),'v':(0,(1,))}]
    assert all(reply(q,w,0)==v for q in pair for w,v in p['earlier'])
    act=p['attempts'][0]
    assert [reply(q,act,0) for q in pair]==[1,0]
    suite=[]
    for key,turn,side in product((0,1),range(6),(-1,1)):
        real=pulses(key,turn,side)
        for hold in (0,1):
            for values in product((0,1),repeat=2):
                current=scene(p,real['pulses'],values,held=hold)
                expected=[]
                for r,q in enumerate(pair):
                    possibilities=[tuple(hold if t else reply(q,act,0) for t in status)
                                  for status in real['physical']]
                    if values in possibilities:expected.append(AB[r])
                assert current['operating']==tuple(expected)
                suite.append((key,turn,side,hold,values,expected,current))
    record('20-rotations.jsonl.gz',suite,save=save)
    return len(suite)


def run(save=False):
    return wider(show(save),save)

"""Plan 08. The two unknown tables live on this side only.
A fixed order of bits gives results on 00, 01, 10, 11 respectively.
"""
from itertools import product
from collections import Counter
from record import record
from acts import Expressions,Registrations,encode

INPUTS=tuple(product((0,1),repeat=2))
TABLES=tuple(product((0,1),repeat=4))
X=(1,0,0,1)
Y=(0,0,1,0)


def call(table,args):return table[2*args[0]+args[1]]


def activity(x=X,y=Y,opening=0,n=1,sealed=False,both=False,missing=(),detail=False):
    rules={'X':x,'Y':y}
    z=Expressions(opening,n,sealed)
    if both:z.initial(1-opening)
    log=[]
    while True:
        sent=z.send()
        if sent is None:break
        before=dict(z.marks)
        name,args=sent
        value=call(rules[name],args)
        ticks=encode(None if sent in missing else value,n)
        comparisons=z.arrive(ticks)
        if detail:
            log.append(dict(sent=sent,wire=ticks,new=comparisons,
                       before=tuple(before.items()),after=tuple(z.marks.items()),
                       event=z.events[-1],pending=tuple(z.queue)))
    return dict(trace=log,acts=z.events,known=z.log.carry(),effects=z.log.effects())


def primitives(packet):
    found={key:values[0] for key,values in packet['known'] if len(values)==1}
    return tuple(''.join(str(found.get((n,i),'.')) for i in INPUTS) for n in ('X','Y'))


def implied(packet,op):
    by_input=dict(packet['known'])
    return tuple(''.join(map(str,r)) for r in TABLES
                 if all(all(call(r,a)==v for v in outcomes)
                        for (name,a),outcomes in by_input.items() if op==name))


def results(save=False):
    normal=activity(detail=True)
    set_aside=activity(detail=True,sealed=True)
    seeded=activity(detail=True,both=True)
    no1=activity(detail=True,missing=(('X',(0,0)),))
    halted=activity((0,1,0,0),Y,detail=True)
    changed=activity(X,(0,0,0,1),detail=True)
    assert primitives(normal)==('1001','0010')==primitives(seeded)
    assert normal['acts']!=seeded['acts']
    assert normal==activity(detail=True)
    assert changed['known']!=normal['known']
    assert [x for x in changed['known'] if x[0][0]=='X']==[x for x in normal['known'] if x[0][0]=='X']
    assert primitives(set_aside)==('1...','0...')
    assert primitives(no1)==('....','0...')
    assert primitives(halted)==('0...','0...')
    assert len(implied(set_aside,'X'))==len(implied(halted,'X'))==8
    assert len(implied(no1,'X'))==16
    # Same input with no entry, zero, repeated zero and then both marks.
    pulse=Registrations()
    gap=[]
    for v in (None,0,0,1):
        pulse.observe('X',(0,0),v)
        gap.append((tuple(pulse.entries),pulse.carry(),tuple(pulse.conflicts)))
    assert [len(c) for _,_,c in gap]==[0,0,0,2]
    record('06-activity.json',dict(normal=normal,sealed=set_aside,both_given=seeded,
                        missing=no1,halted=halted,changed=changed,conflict=gap),save=save)
    return normal


def coupling(save=False):
    # A second response stream without stable correspondence can hide the
    # assignment even with the entire two streams retained. The example here
    # permits two outstanding responses and keeps the first and last fixed.
    first,second=(0,0,1,1),(0,1,0,1)
    def unlabelled(rule,order):
        return tuple(INPUTS),tuple(call(rule,INPUTS[i]) for i in order)
    straight=tuple(range(4))
    swap=(0,2,1,3)
    a=unlabelled(first,straight)
    b=unlabelled(second,swap)
    c=unlabelled(second,straight)
    assert a==b and a!=c
    possible=tuple(w for w in TABLES if any(unlabelled(w,p)==a for p in (straight,swap)))
    assert possible==(first,second)
    # Giving the private mechanism entirely to the recipient still says
    # nothing about an independently varied external mechanism.
    private=activity(X,first)
    jointly=[]
    for outside in (first,second):
        ordinary=call(outside,(0,0))
        own=activity(X,first)
        if_linked=activity(X,outside)
        assert own==private
        jointly.append(dict(external=outside,incoming=ordinary,own=primitives(own),
                         same_rule=primitives(if_linked),outside_effect=call(outside,(0,1))))
    assert jointly[0]['incoming']==jointly[1]['incoming']
    assert jointly[0]['outside_effect']!=jointly[1]['outside_effect']
    record('06-contact.json',dict(views=(a,b,c),allowed=possible,private=jointly),save=save)


def sweep(save=False):
    book=[]
    totals=Counter()
    for opening,x,y in product((0,1),TABLES,TABLES):
        base=activity(x,y,opening)
        reached=primitives(base)
        blocked=activity(x,y,opening,sealed=True)
        fed=activity(x,y,opening,both=True)
        for width in (2,3,5):
            assert activity(x,y,opening,width)==base
        new=any(call(table,(opening,opening))!=opening for table in (x,y))
        assert (base['known']==fed['known'])==new
        assert len(blocked['known'])==2
        lengths=[len(implied(base,key)) for key in ('X','Y')]
        assert lengths==([1,1] if new else [8,8])
        assert len(base['effects'])==(8 if new else 0)
        for op,slot,held,i,j,delta in base['effects']:
            rel=x if op=='X' else y
            aa,bb= ((0,held),(1,held)) if slot==0 else ((held,0),(held,1))
            assert int(call(rel,aa)!=call(rel,bb))==delta
        book.append([opening,x,y,reached,primitives(blocked),lengths,len(base['effects'])])
        totals[opening,int(new)]+=1
    assert dict(totals)=={(k,v):(64,192)[v] for k,v in product((0,1),repeat=2)}
    record("06-all.jsonl.gz",book,save=save)
    return totals


def run(save=False):
    results(save)
    coupling(save)
    return sweep(save)

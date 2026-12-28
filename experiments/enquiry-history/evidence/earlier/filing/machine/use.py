"""The executable Placed from itinerary with descriptions open to application.
The ordinary projections are unchanged. The new contexts of a call are
parameters of the operation already at work. A bare descriptor sees only raw.
"""
from .itinerary import (Clerk,Journal,Bindery,prepare,FILE,REACH,PRACTICE,RETURNS,
                        FULL,passage as previous_passage)
from .exchange import leg as projection
from .conduct import A,W,mark,company,make

def leg(op,raw,*frame):
    if callable(op):return op(raw,*frame)
    return projection(op,raw)

def passage(pages,context,op):
    book=Journal()
    where=[]
    act,h,u=context
    for i,(src,reply,readers,actions) in enumerate(pages,1):
        material=((A,src),(A,context),('reply',reply),('readers',readers),
                  (W,company(actions)),('occasion',i))
        if leg(op,src,mark(src,*material))!=leg(op,context,mark(context,*material)):continue
        book.enter(act,u,reply,readers)
        where.append(i)
    return where,book

class Placed:
    """The original entry operation at an address returned by a description."""
    def __init__(self,program):
        self.scheme=program
        self.cargo=None
        self.number=None
        self.shelf=Bindery()
        self.veto={}
        self.used=set()

    def add(self,raw,reply,readers,writes):
        self.used.add(FILE)
        home=leg(self.scheme[FILE],raw,mark(raw,(W,company(writes))))
        rack=self.shelf.rack
        previous=rack.get(home,[])
        self.shelf.rack={raw:previous}
        entry=self.shelf.enter(raw,reply,readers,writes)
        rack[home]=self.shelf.rack[raw]
        self.shelf.rack=rack
        new=[]
        for status in entry['first']:
            key=home,status['address'],status['owners']
            if key in self.veto:continue
            birth=self.shelf.number,raw,status['owners'],status['sources']
            self.veto[key]=birth
            new.append(birth)
        return dict(home=home,found=entry,arose=new)

    def see(self,contact,owners):
        self.used.add(FILE)
        return self.shelf.find(leg(self.scheme[FILE],contact,mark(contact,(W,company(owners)))),owners)

    def against(self,raw,who):
        block=[]
        for n,where,needed,origins in self.veto.values():
            self.used.add(REACH)
            op=self.scheme[REACH]
            material=((A,raw),(A,where),(W,company(needed)),(W,company(who)),
                      ('occasion',n),('sources',origins))
            if (leg(op,raw,mark(raw,*material))==leg(op,where,mark(where,*material))
                    and set(needed)<=who):
                block.append((n,where,needed,origins))
        return block

    def possession(self,pages,call,handles):
        learned={}
        for k in handles:
            for i,record in enumerate(pages,1):
                past=record[0]
                if not past[2]:continue
                self.used.add(PRACTICE)
                op=self.scheme[PRACTICE]
                present=(call,handles,(k,))
                material=((A,past),(A,present),('occasion',i),('reply',record[1]),
                          ('readers',record[2]),(W,company(record[3])))
                if leg(op,past,mark(past,*material))==leg(op,present,mark(present,*material)):
                    learned.setdefault(k,i)
        return learned

    def propose(self,pages,live,handles,call):
        outer=self
        class Case(Clerk):
            def grounds(self,act,take,who):
                return outer.against((act,handles,take),who)
        test=Case()
        test.repertoire=self.possession(pages,call,handles)
        route,selection=test.proceedings(live,handles)
        if len(route)!=1:return route,'undecided',dict(selection=selection)
        contact=call,handles,route[0]
        op=self.scheme[RETURNS]
        self.used.add(RETURNS)
        if self.cargo is not None:
            indices,audit,judgement=make(self.cargo,contact,live,pages,op,self.number)
        else:
            indices,routine=passage(pages,contact,op)
            audit=prepare(live,call,route[0],routine)
            judgement=audit['state']
        if op==FULL:
            seen=indices
            check=audit
        else:
            seen,basis=passage(pages,contact,FULL)
            check=prepare(live,call,route[0],basis)
        facts=dict(selection=selection,visits=indices,attempt=audit)
        if op!=FULL:facts.update(original=seen,check=check)
        status={judgement} if op==FULL else {judgement,check['state']}
        if 'blocked' in status:return route,'blocked',facts
        if 'untried' in status:return route,'untried',facts
        return route,'written',facts

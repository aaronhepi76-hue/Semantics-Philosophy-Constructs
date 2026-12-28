"""A movement, the instructions for carrying it, and procedures in service.
Previous calls are immutable in the exercise of a conjecture.
"""
from .motions import Clerk
from .cascade import booking
from .instructions import Journal
from .bind import Bindery
from .carry import prepare
from .exchange import leg,demand,changes

FILE,REACH,PRACTICE,RETURNS=range(4)
FULL=(0,1,2)
INHERITED=(FULL,(0,2),(2,),FULL)

def passage(pages,context,op):
    book=Journal()
    where=[]
    act,h,u=context
    for i,(src,reply,readers,actions) in enumerate(pages,1):
        if leg(op,src)!=leg(op,context):continue
        book.enter(act,u,reply,readers)
        where.append(i)
    return where,book

class Placed:
    """The original entry operation at an address returned by a description."""
    def __init__(self,program):
        self.scheme=program
        self.shelf=Bindery()
        self.veto={}
        self.used=set()

    def add(self,raw,reply,readers,writes):
        self.used.add(FILE)
        home=leg(self.scheme[FILE],raw)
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
        return self.shelf.find(leg(self.scheme[FILE],contact),owners)

    def against(self,raw,who):
        block=[]
        for n,where,needed,origins in self.veto.values():
            self.used.add(REACH)
            op=self.scheme[REACH]
            if leg(op,raw)==leg(op,where) and set(needed)<=who:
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
                if leg(op,past)==leg(op,(call,handles,(k,))):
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
        indices,routine=passage(pages,contact,op)
        audit=prepare(live,call,route[0],routine)
        if op==FULL:
            seen=indices
            check=audit
        else:
            seen,basis=passage(pages,contact,FULL)
            check=prepare(live,call,route[0],basis)
        facts=dict(selection=selection,visits=indices,attempt=audit)
        if op!=FULL:facts.update(original=seen,check=check)
        status={audit['state'],check['state']}
        if 'blocked' in status:return route,'blocked',facts
        if 'untried' in status:return route,'untried',facts
        return route,'written',facts

class Agreement:
    def __init__(self,books):
        self.books=books

    def copy(self,owners,reply,readers):
        views=[book.copy(owners,reply,readers) for book in self.books]
        if any(r is None for r in views):return None
        for owner in owners:assert len({r[owner][0] for r in views})==1
        return {w:(views[0][w][0],tuple(v[w][1] for v in views)) for w in views[0]}

class Store:
    """Several ways of putting away identical records may coexist."""
    def __init__(self,start):
        self.pages=[]
        self.number=0
        self.schemes={k:Placed(k) for k in start}

    def replay(self,scheme):
        book=Placed(scheme)
        for row in self.pages:book.add(*row)
        return book

    def find(self,context,owners):
        answers=[self.schemes[p].see(context,owners) for p in sorted(self.schemes)]
        if any(a is None for a in answers):return None
        return Agreement(answers)

    def enter(self,context,reply,frames,writes):
        entry=(context,reply,frames,writes)
        self.pages.append(entry)
        self.number+=1
        return [(p,self.schemes[p].add(*entry)) for p in sorted(self.schemes)]

def same_call(live):
    names={next(booking(b)) for b,_ in live.values()}
    if len(names)==1:
        name=next(iter(names))
        if name[0]=='dial':return name

class Voyage(Clerk):
    start=(INHERITED,)
    change=staticmethod(changes)
    reconsider=True
    protect=True

    def __init__(self):
        super().__init__()
        self.library=Store(self.start)
        self.earlier=[]

    def proceedings(self,live,handles):
        call=same_call(live)
        if call is None:return super().proceedings(live,handles)
        request=(dict(live),handles,call)
        s=self.library
        active=list(sorted(s.schemes))
        old={p:s.schemes[p].propose(s.pages,*request) for p in active}
        record={p:set(s.schemes[p].used) for p in active}
        out=dict(present=active,used=[(p,sorted(record[p])) for p in active])
        copies={}
        def book(p):
            if p not in copies:copies[p]=s.replay(p)
            return copies[p]
        def perform(p,job):
            if p in old and job is request:return old[p]
            return book(p).propose(s.pages,*job)
        if self.reconsider:
            ok,route,memo=demand(active,record,request,
                 self.earlier if self.protect else [],perform,self.change)
            out.update(memo)
            if ok:
                s.schemes={p:s.schemes[p] if p in s.schemes else s.replay(p) for p in sorted(ok)}
        else:
            p,=active
            route=old[p][0]
            out.update(first=[(p,*old[p])],changes=[],named=[(p,route)])
        out['live_rules']=sorted(s.schemes)
        self.earlier.append(request)
        return route,dict(examination=out)

class Unmoved(Voyage):
    reconsider=False

class Careless(Voyage):
    protect=False

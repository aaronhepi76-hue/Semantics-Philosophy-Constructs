"""A record of employment of open calculations at the ordinary dispatcher."""
from .itinerary import FULL,prepare,Journal
from .opening import Stock

A='contact'
W='orders'

def company(rows):
    return tuple(enumerate(sorted(rows)))

def mark(label,*material):
    return {0:(A,label),**{i:m for i,m in enumerate(material,1)}}

class Methods:
    def __init__(self,pages,description=FULL):
        self.pages=pages
        self.description=description

    def __call__(self,name,*args):
        if name=='consult':
            from .use import passage
            contact,=args
            where,book=passage(self.pages,contact,self.description)
            return tuple(where),tuple(book.seen)
        if name=='sources':return args[0][0]
        if name=='entries':return args[0][1]
        if name=='outgoing':return args[0][0]
        if name=='initial':return args[0][2]
        if name=='continue':
            live,act,path,entries=args
            journal=Journal()
            for row in entries:journal.enter(*row)
            return prepare(dict(live),act,path,journal)
        if name=='decision':return args[0]['state']
        raise KeyError(name)

def make(cargo,contact,live,pages,description,number):
    # This is the working preparation. Its result determines whether
    # the movement can proceed, just as in Placed.propose.
    t=cargo.start(Methods(pages,description),number)
    case=t.begin(A,0,contact)
    orders=t.begin(W,1,tuple(live.items()))
    retrieval=t.do('consult','volume',case)
    who=t.do('sources','sources',retrieval)
    record=t.do('entries','entries',retrieval)
    a=t.do('outgoing','telephone',case)
    path=t.do('initial','movement',case)
    program=t.do('continue','directions',orders,a,path,record)
    way=t.do('decision','decision',program)
    return list(who[1]),program[1],way[1]

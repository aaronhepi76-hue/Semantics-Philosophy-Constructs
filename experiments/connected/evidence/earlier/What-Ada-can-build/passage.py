"""The same two contacts, a bounded return path and a further recipient.
A mark and the means of admitting it into an automatic comparison have
separate inputs. This design treats only a registered free delivery as
a further result of the original operation."""
from last_mark import LastMark
from still_possible import Still
from within import Within
from stretches import interact


def organise_input(word,receive,limit=3):
    first=LastMark()
    for mark in word:first.take(mark)
    interact(first.activity(),receive)
    earlier=Still(first)
    uses=[]
    batch={}
    for slots,shape in first.choices:
        b=Within(first.tokens,slots,earlier.book)
        if b.clash:continue
        local=[]
        for seq,result,outer,at,part,sub,why in b.offer():
            if limit is None or len(seq)<=limit:
                batch[seq]=None
                local.append((seq,result,outer,at,part,sub))
        uses.append((slots,shape,tuple(local)))
    return dict(opening=word,earlier=tuple(earlier.book.items()),
                initial=first.choices,uses=tuple(uses),attempts=tuple(batch))


class FurtherContact:
    def __init__(self,packet):
        self.opening=tuple(packet['opening'])
        self.active={}
        self.occurrences=[]
        self.clashes=[]
        self.moves=tuple(tuple(w) for w in packet['attempts'])
        for slots,shape,edits in packet['uses']:
            self.active[tuple(slots)]=(tuple(shape),tuple(edits))

    def receive(self,seq,mark,path,permit=True):
        step=len(self.occurrences)
        self.occurrences.append((seq,mark,path))
        if mark is None or path!='free' or not permit:return
        for k,(_,edits) in tuple(self.active.items()):
            diff=tuple((j,v) for j,(w,v,*_) in enumerate(edits)
                       if tuple(w)==seq and v!=mark)
            if diff:
                self.clashes.append((step,k,diff))
                del self.active[k]

    def use(self):
        # Keep a family of whole programmes, one per surviving arrangement.
        w=self.opening
        return tuple((k,tuple(w[:i]+w[-1:]+w[end:] for i,end in enumerate(shape)))
                     for k,(shape,edits) in self.active.items())

    def state(self):
        return (tuple(self.occurrences),tuple(self.clashes),self.use())

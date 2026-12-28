"""No slot count or symbol vocabulary enters either contact. The dossier
is explicitly an ordered stream with a supplied end. A recognizable
return convention and the same order of writing and reading are grants."""
from collections import defaultdict


def organise(length,accepted):
    pieces={}
    for start,end in accepted:
        if start in pieces:return 'several ends',None
        pieces[start]=end
    if not length or pieces.get(0)!=length:return 'no whole',None
    if len(pieces)!=length:return 'unfinished',None
    ports=[]
    for start in range(length):
        here=start+1
        line=[]
        while here<pieces[start]:
            line.append(here)
            here=pieces[here]
        if here!=pieces[start]:return 'crossed',None
        ports.append((pieces[start],tuple(line)))
    return 'organised',tuple(ports)


class Stretches:
    def __init__(self,width):
        self.sequence=()
        self.width=width
        self.parts=defaultdict(list)
        self.tried=[]
        self.returns={}
        self.unread=[]

    def take(self,mark):
        self.sequence+=(mark,)
        end=len(self.sequence)
        for i in range(end-1,-1,-1):
            self.parts[i].append(mark)

    def activity(self):
        n=len(self.sequence)
        for i in range(n):
            fragment=()
            for x in self.parts[i][:self.width]:
                fragment+=(x,)
                point=i,i+len(fragment)
                response=yield fragment
                self.tried.append((point,fragment,response))
                if response is None:self.unread.append(point)
                elif response[0]=='return':self.returns[point]=response[1]
                elif response!=('reject',):raise ValueError('unknown reply')
        self.state,self.ports=organise(n,self.returns)
        # A gap can still leave enough information if other grants imply
        # the missing return. Here unfilled starts remain unavailable.
        return self.state

    def place(self,ports=None):
        if ports is None:ports=self.ports
        if ports is None:return
        for i,(end,smaller) in enumerate(ports):
            for j,(other,_) in enumerate(ports):
                if other==j+1:
                    fresh=self.sequence[:i]+(self.sequence[j],)+self.sequence[end:]
                    yield i,end,j,fresh

    def again(self,ports=None):
        history=[]
        for task in self.place(ports):
            observation=yield task[-1]
            history.append((*task,observation))
        return history


def interact(stream,contact):
    try:
        act=next(stream)
        while True:
            response=contact(act)
            act=stream.send(response)
    except StopIteration as end:
        return end.value

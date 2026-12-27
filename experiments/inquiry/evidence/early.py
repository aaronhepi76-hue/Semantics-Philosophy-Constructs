"""An external trial and its issue. A single turn on the working copy
yields only a bit about the third comparison on one replay.
The second step belongs to the old, unedited comparison.
"""
from itertools import combinations
def compare(order,w):
    earlier=[]
    for i,j in combinations(order,2):
        equal=w['PMY'.index(i)]==w['PMY'.index(j)]
        earlier.append((i+j,equal))
        if not equal:break
    return earlier
def sense(order,w,pos):
    steps=compare(order,w)
    trace=[int(pos in a) for a,b in steps]+[0]*(3-len(steps))
    if pos==order[-1]:
        trace[:2]=[1,0]
    return tuple(trace)
class Earlier:
    word=(0,0,1)
    def __init__(self,orders,layout,focus=0,swap=False,quiet=False):
        assert all(k in ('MPY','PMY','PYM','YPM') for k in orders)
        assert len({k[-1] for k in orders})==1
        assert set(layout)=={(t,s) for t in range(len(orders)) for s in 'PM'}
        self.orders=orders
        self.layout=layout
        self.anchor=layout.index((focus,'P'))
        self.original=[compare(o,self.word) for o in orders]
        self.reports=[sense(orders[t],self.word,pos) for t,pos in layout]
        self.copy=[0]*len(layout)
        self.watching=focus
        self.returns=tuple(((1-t if swap and pos=='M' else t),pos) for t,pos in layout)
        self.capped=quiet
    def old(self,i):
        return self.reports[i][1]
    def later_input(self):
        new=list(self.word)
        for k,(t,pos) in enumerate(self.returns):
            if t==self.watching:new['PMY'.index(pos)]=self.copy[k]
        return tuple(new)
    def level(self):
        if self.capped:return 0
        issued=compare(self.orders[self.watching],self.later_input())
        return int(len(issued)==3)
    def turn(self,i):
        self.copy[i]=1-self.copy[i]
        return self.level()

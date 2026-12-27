"""A new recipient for an unfinished expression. Its standard
occupation never asks whether two old reports belong together."""
from dataclasses import dataclass
from itertools import permutations,product
from early import compare
from role import FromOrder,allowed,indications

@dataclass(frozen=True)
class Possibility:
    assignment:tuple
    old:tuple
    order:tuple
    word:tuple
    expectation:int

def exercise(order,word):
    return int(len(compare(order,word))==3)

class Continue(FromOrder):
    def __init__(self,kinds,focus,extra,sheets,live,reverse=False):
        super().__init__(kinds,focus,extra,reverse)
        assert kinds[focus]=='P'
        self.sheets=sheets
        self.live=live
        self.current=()
    def records(self):
        # This procedure is given the earlier operations and the form of
        # an unfinished entry. It builds possible bindings before any
        # new report. All are kept for inspection, including rejected ones.
        left=tuple(i for i,x in enumerate(self.local) if x=='P')
        right=tuple(i for i,x in enumerate(self.local) if x=='M')
        orders=tuple(allowed(self.bound))
        signs={(o,s):indications(o,s) for o in orders for s in 'PM'}
        for m in permutations(right):
            link=[None]*len(self.local)
            for i,j in zip(left,m):link[i]=j;link[j]=i
            for arrangement in product(orders,repeat=len(left)):
                at=[None]*len(self.local)
                for i,j,o in zip(left,m,arrangement):at[i]=at[j]=o
                row=tuple(signs[at[k],self.local[k]][key] for k,key in self.fields)
                if any(row[k]!=v for k,v in self.marks.items()):continue
                p=self.sheets[self.live]
                w=(p[self.i],p[link[self.i]],1)
                yield Possibility(tuple(link),row,tuple(at),w,exercise(at[self.i],w))
    def consider(self):
        rows=tuple(self.records())
        self.current=rows
        low=[x for x in rows if not x.expectation]
        high=[x for x in rows if x.expectation]
        issue=dict(focus=self.i,live=self.live,held=tuple(sorted(self.marks.items())),
                 request=None,forecast=None,prospect=None)
        if not rows:return dict(issue,state='inconsistent')
        if not low or not high:
            issue.update(state='prepared',forecast=rows[0].expectation)
            return issue
        test=self.separate(low,high)
        if test is None:return dict(issue,state='open')
        issue.update(request=test[1][0][0],prospect=(int(test[0]=='opposes'),test[1]))
        return dict(issue,state='ask')
    def export(self):
        # A further procedure has no access to the enquiries or the
        # actual earlier trials. Export agreement among the surviving
        # bindings, by the same general rule for all positions.
        result=[]
        for i in range(len(self.local)):
            contacts={x.assignment[i] for x in self.current}
            result.append(contacts.pop() if len(contacts)==1 else None)
        return tuple(result)

def use_after(address,bindings,marks):
    j=bindings[address]
    if j is None:return dict(state='open',reads=(),forecast=None)
    # Reaching a third comparison is invariant under the order of
    # comparing. Use a fixed order on the new word here.
    word=marks[address],marks[j],1
    return dict(state='prepared',reads=((address,marks[address]),(j,marks[j])),
                forecast=exercise('PMY',word))

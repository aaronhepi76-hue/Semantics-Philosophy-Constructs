"""An exchange of one input at one previous application in an attempt.
Identical alternative values have a common trial, with every source recorded.
"""
from collections import defaultdict

class Pass:
    def __init__(self,intervention=None):
        self.events=[]
        self.intervention=intervention
        self.delivered=False

    def apply(self,origin,operation,*values):
        index=len(self.events)
        if self.intervention is not None:
            when,field,piece=self.intervention
            if when==index:
                assert not self.delivered
                values=values[:field]+(piece,)+values[field+1:]
                self.delivered=True
        outcome=operation(*values)
        self.events.append((origin,operation.__name__,values,outcome))
        return outcome

    def moves(self):
        past=defaultdict(lambda:defaultdict(list))
        for j,(place,operation,values,outcome) in enumerate(self.events):
            for slot,data in enumerate(values):
                for supply,earlier in past[operation,slot].items():
                    if supply!=data:
                        yield (j,slot,supply),tuple(earlier)
                past[operation,slot][data].append(j)

def circulate(do,select=None):
    first=Pass()
    baseline=do(first)
    variants=[]
    for change,earlier in first.moves():
        position,slot,piece=change
        sources=tuple(i for i in earlier if select is None or select(first,i,position,slot))
        if not sources:continue
        alternative=Pass(change)
        reply=do(alternative)
        assert alternative.delivered
        assert alternative.events[:position]==first.events[:position]
        assert alternative.events[position][:2]==first.events[position][:2]
        variants.append(dict(at=position,argument=slot,from_events=sources,
                             result=alternative.events[position][-1],now=reply))
    return dict(base=baseline,events=first.events,variants=variants)

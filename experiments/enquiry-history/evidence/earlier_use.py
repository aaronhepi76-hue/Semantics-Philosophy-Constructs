"""Which result actually bears on the earlier objection?
Local tests on the reconsideration without forcing a new original history."""
from pathlib import Path
import itertools,json,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import three
from machine import path
from machine.passing import Pass
from machine.itinerary import same_call
from machine.cascade import survivors
if not __debug__:raise RuntimeError('Keep assertions enabled')

class Change(Pass):
    def __init__(self,erase=()):
        super().__init__()
        self.seen=[]
        self.erase=erase
    def apply(self,origin,op,panel,handles):
        reply=super().apply(origin,op,panel,handles)
        if origin[0]=='resume' and origin[2]==() and origin[-1]==(True,(2,),(0,)):
            self.seen.append(len(self.events)-1)
            assert reply[0]=='inseparable'
            if len(self.seen) in self.erase:return ('agreement',(),())
        return reply

def trial(case,a):
    day=three.old.cases[case][-1]
    names=three.labels(day)
    packet,expected=day['dialog'][0]
    live,_=survivors(None,packet)
    job=live,tuple(packet['handles']),same_call(live)
    results=[]
    for i,policy in enumerate(a.adopted):
        for n in range(4):
            for subset in itertools.combinations((1,2,3),n):
                t=Change(subset)
                proposal=path.direction(policy,job,a.library.pages,t)
                assert len(t.seen)==3
                if not n:
                    assert three.old.clean(t.events)==expected['reconsidered'][i]['events']
                    assert three.old.clean(proposal)==expected['reconsidered'][i]['base']
                r=[j for j,z in enumerate(t.events) if z[0][0]=='request']
                results.append(dict(scheme=i+1,interrupted=subset,events=t.seen,
                    used_arguments=[three.short(t.events[j][2][0],names) for j in t.seen],
                    earlier_proposal=proposal,request=[three.short(t.events[j][2][0],names) for j in r]))
    return results
if __name__=='__main__':
    a=three.prepared()
    print(json.dumps(dict(plan=three.second,trials={n:trial(n,a) for n in (1,9,17)}),
            sort_keys=True,indent=1))

"""Keep the same way of finding relevant replies. Switch the claim."""
import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from review import invoke,proceed,Reconsider,goes,stops,apart,common,sha,dump
from early import compare
plan=sha('Before-changing-the-question.txt')
assert plan=='f09a5a6a28bc7486df0600d2a63b17b1887d446c19355e6746d414a431cc9eb5'

class Directed(Reconsider):
    def contemplate(self,claim,conclusion,objection_only):
        self.claim=claim
        self.go=conclusion=='continued'
        self.adverse=objection_only
    def consider(self):
        p=self.proposal
        assert p is not None
        rows=list(self.records())
        def accepts(r):
            if self.claim=='connection':return r.assignment[self.i]==p
            return r.continued==self.go
        yes=[r for r in rows if accepts(r)]
        no=[r for r in rows if not accepts(r)]
        holders=sorted(set(r.assignment[self.i] for r in rows))
        answers=sorted(set(r.continued for r in rows))
        old=('continued' if answers[0] else 'stopped') if len(answers)==1 else 'open'
        generated=self.separate(yes,no) if yes and no else None
        if self.adverse and generated and generated[0]=='supports':
            generated=None
        status='required' if not no else 'withdraw' if not yes else 'ask' if generated else 'open'
        record=dict(claim=self.claim,candidate=p,marks=tuple(sorted(self.marks.items())),
             possible=holders,alternatives=(len(yes),len(no)),old=old,prospect=generated,
             request=generated[1][0][0] if generated else None,state=status)
        if self.claim=='connection' and not self.adverse:
            original=super().consider()
            assert original=={k:v for k,v in record.items() if k!='claim'}
        return record

def next_use(old):
    return None if old=='open' else int(old=='stopped')
def fit(s,t):
    if s and t:return None
    if not s and not t:return 'PYM'
    return 'PMY' if s else 'MPY'
def construct(m,p,slots):
    data=(0,m,0,p)
    order=[]
    for k in (0,1):
        first=fit(data[slots.index((k,'P'))],data[slots.index((k,'M'))])
        if first is None:return
        order.append(first)
    return tuple(order)
def actual(order,slots):
    original=[compare(o,(0,0,1)) for o in order]
    return tuple(int(len(original[t])>1 and place in original[t][1][0]) for t,place in slots)

def episode(use,orders,slots,claim,single,reverse,adverse):
    sheet=actual(orders,slots)
    critic=Directed(tuple(kind for t,kind in slots),2,reverse=reverse,single=single)
    assert use['state']=='stopped' and use['companion']==0
    for k,v in use['read']:
        assert sheet[k]==v
        critic.accept(k,v)
    critic.examine(use['companion'])
    critic.contemplate(claim,use['state'],adverse)
    direct=next_use(use['state'])
    log=proceed(critic,sheet.__getitem__)
    end=log[-1]['judgement']
    considered=next_use(end['old'])
    answer=dict(prior=direct,reviewed=considered,log=log)
    # Only now do we exercise the new word on the original order at C.
    # It is never passed on to the critic.
    answer['actual']=int(len(compare(orders[slots[2][0]],(0,1,0)))>=2)
    if considered is not None:assert considered==answer['actual']
    return answer

def main():
    uses=[invoke(stops,common,False)['without_review'],invoke(goes,apart,True)['without_review']]
    assert uses[0]==uses[1]
    cases=[]
    for m,p,layout in itertools.product(range(2),range(2),(common,apart)):
        orders=construct(m,p,layout)
        if orders is None:continue
        assert actual(orders,layout)==(0,m,0,p)
        for claim,single,rev,oppose in itertools.product(('connection','consequence'),(False,True),(False,True),(False,True)):
            issue=episode(uses[0],orders,layout,claim,single,rev,oppose)
            cases.append(dict(B=m,D=p,layout=layout,orders=orders,claim=claim,single=single,
                            reversed=rev,objection_only=oppose,record=issue))
    print(dump(dict(plan=plan,at_start=uses[0],cases=cases)))
if __name__=='__main__':main()

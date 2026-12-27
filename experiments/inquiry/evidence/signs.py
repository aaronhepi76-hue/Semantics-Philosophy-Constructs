"""External apparatus and examination. Nothing is sent except one indication."""
from pathlib import Path
import hashlib,itertools,sys,json
from collections import Counter
from dataclasses import asdict,replace
from copy import deepcopy
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home))
from returns import Surface,Visitor,related,partitions,from_word,word,start,activate,detail,dump,sha
from with_signs import WithSigns
plan=sha('Before-using-the-sign.txt')
assert plan=='b45caef3168d97ff06c4666da20ff9a1f1e791ea1b09687e66a1186bf88fd9a7'
class Local(Surface):
    def __init__(self,issued,signs,trigger,wiring=None):
        super().__init__(issued,signs,wiring)
        self.trigger=trigger
    def exercise(self,i):
        self.signs[i]=1-self.signs[i]
        new=self.signs[i]
        if self.trigger is None or new==self.trigger:
            if self.after is not None:moves=self.after[i]
            else:moves=next(q for q in self.issues if i in q)
            for j in moves:
                if j!=i:self.signs[j]=1-self.signs[j]
        return self.expose(i)
def make(p,signs,trigger,reader,coupling=None):
    e=Local(p,signs,trigger,coupling)
    a=start(e,reader)
    return a,e
def impose(a,x):
    assert a.pending is None
    a.pending=a.forecast(x)
    return a.pending
def key(table):
    return {k:table[k] for k in ['p','initial','trigger','reader']}
def run_case(p,initial,trigger,reader=WithSigns,coupling=None,base=24,cap=84):
    a,e=make(p,initial,trigger,reader,coupling)
    events=[]
    occ=0
    trials=[]
    current=None
    while len(events)<cap:
        if occ>=base and not a.program:break
        step=activate(a,e)
        j=len(events);events.append(step)
        before=step['before']
        q=before['prepared']
        check=q['trial']
        if check is None:occ+=1
        else:
            if current is None:current=j
            if not before['todo']:
                assert q['place']==check[0][0]
                trials.append((current,j,check[1]==q['intervened']))
                current=None
    # Keep pending work visible on the cut, without taking a new reading.
    final=a.resolve()
    return dict(p=p,initial=initial,reader=reader.__name__,trigger=trigger,
        coupling=coupling,events=events,exercises=trials,ordinary=occ,
        at_limit=len(events)>=cap,pending=a.program,final=final,used=detail(a),suspended=a.unsettled)
def compare(t):
    signed=t['reader']=='WithSigns'
    last=list(t['initial'])
    g=t['coupling'] or related(t['p'])
    n=len(g)
    per=[set() for _ in range(n)]
    actual=[]
    d=[]
    novel=[]
    for j,s in enumerate(t['events']):
        b=s['before'];m=b['motion'];q=b['prepared']
        h=q['intervened']
        u=t['trigger']
        k=tuple(actual[-len(h):]) if h else ()
        assert h==(k if signed else tuple(a for a,v in k))
        alt=sum(1 for i,v in k if m in g[i] and (u is None or u==v))
        assert s['reply']==(last[m] if alt%2 else 1-last[m])
        if q['expectation'] is not None and q['expectation']!=s['reply']:d.append(j)
        if q['expectation'] is not None and h not in per[m]:
            if any(v in q['settled_by'] for v in h):
                novel.append((j,b['motion'],s['reply']==q['expectation'],q['trial'] is None))
        per[m].add(h);actual.append((m,s['reply']));last[m]=s['reply']
    if signed:
        for x,terms in enumerate(t['used']):
            for i,v in terms:
                assert i!=x and x in g[i] and (t['trigger'] is None or t['trigger']==v)
        assert not t['suspended']
    return {**key(t),**{k:t[k] for k in ('used','suspended','ordinary','at_limit','exercises','pending')},
        'wrong_at':d,'new_uses':novel,'number':len(actual),
        'record':hashlib.sha256(dump(t['events']).encode()).hexdigest()}
def overview(summaries):
    results=[]
    for v,w in itertools.product([None,0,1],['Visitor','WithSigns']):
        rows=[t for t in summaries if t['trigger']==v and t['reader']==w]
        results.append(dict(trigger=v,reader=w,worlds=len(rows),
           any_use=sum(any(r['used']) for r in rows),
           held_open=sum(bool(r['suspended']) for r in rows),
           ordinary_unfinished=sum(r['ordinary']<24 for r in rows),
           unrealised_word=sum(any(not trial[-1] for trial in r['exercises']) for r in rows),
           new_contexts=sum(bool(r['new_uses']) for r in rows)))
    return results
def main():
    summaries=[];examples=[]
    for p in partitions(4):
        for bits in itertools.product([0,1],repeat=4):
            for u in (None,0,1):
                for kind in (Visitor,WithSigns):
                    t=run_case(p,bits,u,kind)
                    summaries.append(compare(t))
                    if p in [(0,0,1,2),(0,1,0,2)] and bits==(0,1,1,0) and u==1:examples.append(t)
    print(dump(dict(plan=plan,overview=overview(summaries),summaries=summaries,examples=examples)))
if __name__=='__main__':main()

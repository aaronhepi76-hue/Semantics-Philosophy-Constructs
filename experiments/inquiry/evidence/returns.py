"""First enquiry. All measurements and controls outside the recipient."""
import sys,itertools,json,hashlib
from pathlib import Path
from dataclasses import asdict
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home))
from visiting import Visitor
from surfaces import Surface,partitions,from_word,related
if not __debug__:raise ValueError('Run with assertions enabled')
def sha(p):return hashlib.sha256((home/p).read_bytes()).hexdigest()
plan=sha('Before-the-first-return.txt')
assert plan=='ed8ad726d0939497234fd21ff0ffb55d871fb90d0af6e16bfbe109ece73bce35'
assert sha('visiting.py')=='45d79e1bfda299e490abe1752b5dd4f9bad739e5d147324d5a7a66278489a5e6'
assert sha('surfaces.py')=='96fe693cba44a51f7a712db706068d66e2a15f39b9c6db68fdce6ea956393eba'
def dump(j):return json.dumps(j,sort_keys=True,separators=(',',':'))

class Doubled(Visitor):
    def build_ordinary(self):
        return [i for i in range(len(self.last)) for _ in (1,2)]
class Back(Visitor):
    def build_ordinary(self):return list(reversed(super().build_ordinary()))
def detail(a):
    return tuple(tuple(sorted(row)) for row in a.uses)
def start(surface,agent=Visitor):
    a=agent()
    for i in range(len(surface.signs)):
        given=surface.expose(i)
        assert a.admit(given)==i
    return a
def activate(a,s):
    x,steps=a.next_place()
    before=dict(decisions=steps,motion=x,prepared=asdict(a.pending),
                retains=detail(a),left=list(a.unsettled),todo=a.program)
    reply=s.exercise(x)
    return dict(before=before,reply=reply,comparison=asdict(a.receive(reply)))
def run(p,signs,wiring=None,agent=Visitor,length=24,limit=160):
    s=Surface(p,signs,wiring)
    a=start(s,agent)
    stream=[]
    ordinary=0
    while len(stream)<limit:
        if ordinary>=length and not a.program:break
        step=activate(a,s)
        stream.append(step)
        if not step['before']['prepared']['trial']:ordinary+=1
    # A cut in a continuing occupation. Preserve pending proposals separately.
    last=a.resolve()
    return dict(issued=p,signs=signs,wiring=wiring,occupation=agent.__name__,
            events=stream,ordinary=ordinary,cut=len(stream)==limit,
            end=dict(decisions=last,retains=detail(a),left=list(a.unsettled),
                     pending=a.program))
def effective(p):
    return tuple(tuple(j for j in targets if j!=i) for i,targets in enumerate(related(p)))
def description(t):
    edges=t['end']['retains']
    facts=effective(t['issued']) if t['wiring'] is None else tuple(
           tuple(i for i,members in enumerate(t['wiring']) if i!=j and j in members)
           for j in range(len(t['issued'])))
    assert all(set(e)<=set(d) for e,d in zip(edges,facts))
    assert not t['end']['left']
    actions=[step['before'] for step in t['events']]
    proposals=[(j,pr) for j,s in enumerate(actions) for pr in s['decisions'] if pr[0]=='try']
    constructed=[(j,pr) for j,s in enumerate(actions) for pr in s['decisions'] if pr[0]=='retain']
    return dict(issued=t['issued'],signs=t['signs'],occupation=t['occupation'],wiring=t['wiring'],
            actions=[s['motion'] for s in actions],retains=edges,effects=facts,
            absent=tuple(tuple(sorted(set(d)-set(e))) for e,d in zip(edges,facts)),
            scheduled=proposals,built=constructed,ordinary=t['ordinary'],cut=t['cut'],
            pending=t['end']['pending'])
def word(k):
    return ''.join('ABCDEFGH'[i] for i in k)
def show(t):
    print('signal',t['signs'],'order',t['issued'])
    for j,s in enumerate(t['events']):
        d=s['before'];p=d['prepared'];x=d['motion']
        if d['decisions']:print('    ',d['decisions'])
        print('%3d %s %s %7s %1s > %s %s'%(j,'*' if p['trial'] else '.',word([x]),
              word(p['intervened']),str(p['expectation']),s['reply'],[word(e) for e in d['retains']]))
    print(t['end'])
def main():
    n=4
    cases=[];tables=[]
    for p in partitions(n):
        for worker in (Visitor,Doubled,Back):
            base=run(p,(0,)*n,agent=worker)
            micro=description(base)
            variation=[]
            for sign in itertools.product([0,1],repeat=n):
                trial=run(p,sign,agent=worker)
                changed=description(trial)
                assert {**changed,'signs':micro['signs']}==micro
                for s,t in zip(base['events'],trial['events'],strict=True):
                    f=sign[t['before']['motion']]
                    assert (s['reply']!=t['reply'])==f
                    b,c=(w['before']['prepared']['expectation'] for w in (s,t))
                    assert (c is None if b is None else c==(b^f))
                variation.append(hashlib.sha256(dump(trial['events']).encode()).hexdigest())
            tables.append(dict(result=micro,sign_variants=variation))
        # Same present answers, independent issuance.
        signs=(0,1,1,0)
        reference=run(p,signs)
        paired=run(tuple(range(n)),signs,related(p))
        assert reference['events']==paired['events'] and reference['end']==paired['end']
        cases.append(reference)
    special=[]
    for matrix in [((0,1),(1,),(2,),(3,)), ((0,1),(1,2),(2,3),(3,0)),
                   ((0,1,2),(1,2),(2,),(3,)), ((0,),(1,),(2,),(3,))]:
        t=run((0,0,0,0),(0,1,1,0),matrix)
        special.append(dict(trial=t,result=description(t)))
    print(dump(dict(plan=plan,cases=cases,summaries=tables,other=special)))
if __name__=='__main__':main()

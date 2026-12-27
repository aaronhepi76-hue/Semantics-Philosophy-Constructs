"""Record the whole course, with only the public indications supplied to Examine."""
import sys,hashlib,json,itertools
from pathlib import Path
from collections import Counter
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home))
from returns import sha,partitions,word,dump,from_word
from comparing import Examine,change
from gauge import Gauge
plan=sha('Before-changing-one-mark.txt')
assert plan=='c766839bdecc20e4a1c5ac2cb174a71c1fd88de0b985cc3e27277cba0073e65c'
def fresh(p,w,law='any',later=None,invert=False,reader=Examine):
    e=Gauge(p,w,law,later,invert)
    r=reader()
    for i,v in enumerate(e.copy):
        assert r.admit(v)==i
    r.open(e.level())
    return r,e
def kept(r):return tuple(tuple(sorted(fields)) for fields in r.keep)
def prepare(r):
    v=r.meter
    j,why,f=r.request()
    return dict(turn=j,held=kept(r),previous=v,prepared=f,copy=r.pending[1],steps=why,
            question=r.examination,still=r.agenda)
def advance(r,e):
    before=prepare(r)
    assert before['copy']==tuple(e.copy)
    after=e.turn(before['turn'])
    change_seen=r.receive(after)
    return dict(before=before,reading=after,effect=change_seen)
def course(p,w,law='any',later=None,invert=False,reader=Examine,bound=24,cap=180):
    r,e=fresh(p,w,law,later,invert,reader)
    first=r.meter
    n=0
    log=[]
    while n<bound or r.agenda:
        if len(log)>=cap:break
        h=advance(r,e)
        log.append(h)
        n+=int(h['before']['question'] is None)
    last=r.check()
    return dict(origin=p,initial=w,measure=law,later=later,inverted=invert,level=first,
         reader=reader.__name__,ordinary=n,events=log,held=kept(r),left=r.unsettled,
         further=last,agenda=r.agenda,at_limit=len(log)==cap)
def local(p,w,law,i):
    e=Gauge(p,w,law);a=e.level();b=e.turn(i)
    return (b>a)-(b<a)
def available(p,law):
    # Examiner's calculation on all working assignments. Never passed in.
    n=len(p)
    full=list(itertools.product((0,1),repeat=n))
    result=[]
    for i in range(n):
        table={w:local(p,w,law,i) for w in full}
        result.append(tuple(k for k in range(n) if any(table[w]!=table[change(w,k)] for w in full)))
    return tuple(result)
def sig(t,allowed):
    assert not t['left']
    assert all(set(f)<=set(a) for f,a in zip(t['held'],allowed))
    trials=[];formed=[];new=[];mixed=[];wrong=[]
    seen=set()
    for k,row in enumerate(t['events'],1):
        b=row['before'];i=b['turn'];f=b['prepared']
        for evt in b['steps']:
            if evt[0]=='try':trials.append(k)
            elif evt[0]=='retain':formed.append((k,evt[1][0],evt[2]))
        guess=f['expectation']
        if guess is not None:
            if guess!=row['effect']:wrong.append(k)
            if (i,b['copy']) not in seen and len(f['fields'])>=2:
                new.append((k,guess==row['effect']))
            if len(f['fields'])>=2:mixed.append(k)
        seen.add((i,b['copy']))
    return dict(origin=t['origin'],initial=t['initial'],law=t['measure'],held=t['held'],
         available=allowed,started=trials,formed=formed,new=new,uses=mixed,failed=wrong,
         ordinary=t['ordinary'],length=len(t['events']),pending=t['agenda'],
         sha=hashlib.sha256(dump(t).encode()).hexdigest())
def census():
    cases=[]
    for n in range(1,5):
        for p in partitions(n):
            for op in ['any','all','disagree','marks','saturate']:
                allowed=available(p,op)
                for w in itertools.product((0,1),repeat=n):
                    t=course(p,w,op)
                    cases.append(sig(t,allowed))
    return cases
def main():
    summaries=census()
    old=[from_word(x) for x in ('AABB','ABAB','ABBA')]
    examples=[]
    z=(0,)*4
    for p in old:
        for op in ['any','marks','disagree','saturate']:
            t=course(p,z,op)
            counterpart=course((0,1,2,3),z,op,later=p)
            assert t['events']==counterpart['events']
            flipped=course(p,z,op,invert=True)
            assert [r['before']['turn'] for r in t['events']]==[r['before']['turn'] for r in flipped['events']]
            assert t['held']==flipped['held']
            examples.append(t)
    print(dump(dict(plan=plan,examples=examples,summaries=summaries)))
if __name__=='__main__':main()

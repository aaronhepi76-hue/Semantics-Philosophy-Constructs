"""The simulated apparatus and the passive handoff. No comparison worker here."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import sys, json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"source"))
from stream import Pickup
from sense import PulseFile

if not __debug__:raise SystemExit("Use ordinary Python with assertions enabled.")

def check(name):
    for row in (ROOT/"prior"/name).read_text().splitlines():
        code,p=row.split("  ",1)
        assert sha256((ROOT/p).read_bytes()).hexdigest()==code,p

def dump(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)

def plain(x):
    return json.loads(dump(x))

def wave(success,fast):
    """The first arrangement of the crossed experiment. p = 3, 4 at 11."""
    history=[]
    v=F(0)
    for t in range(16):
        driven=9 if t in (0,12) else 4 if t==11 else 0 if t==4 and success else None
        v=F(driven) if driven!=None else v*(F(3,5) if fast and t==7 else F(9,10))
        history.append([t,driven,str(v)])
    return history

def steady():
    # A preceding start and successful dark sample, then never reset a device.
    return [[-9,"6561/1000"],[-5,"0"],[-1,"0"]]

def one(k,r,x):
    y=k.sample(F(x))
    assert r.step(F(x)) is None
    return dict(x=x,pulse=y,pickup={name:getattr(k,name) for name in k.__slots__},
                recorder=plain(vars(r)))

def baseline():
    # Four physically possible pulse sequences followed by exactly the same
    # set of alternatives. Retain complete, separate readiness and level logs.
    out=[]
    for x,y in product((0,1),repeat=2):
        for a,b in product((0,1),repeat=2):
            k=Pickup()
            r=PulseFile(1)
            early=[one(k,r,u) for _,u in steady()]
            trials=[]
            for success,fast in [(x,y),(a,b)]:
                field=wave(success,fast)
                polls=[one(k,r,u) for t,_,u in field if t%4==3]
                trials.append(dict(written=success,fast=fast,field=field,polls=polls))
            out.append(dict(warm=early,cycles=trials))
    return out

def table():
    # Exhaust the only two possible starting readiness values. A socket's
    # retained bit is the pulse on the fourth look, not a computed answer.
    samples={}
    for s,f,q in product((0,1),repeat=3):
        k=Pickup()
        k.ready=bool(q)
        xs=[x for t,_,x in wave(s,f) if t%4==3]
        p=[k.sample(F(v)) for v in xs]
        assert not k.ready
        if (s,f) in samples:assert samples[s,f]==p[-1]
        samples[s,f]=p[-1]
    return samples

class Contacts:
    def __init__(self,n):
        self.units=[Pickup() for _ in range(n)]
        for unit in self.units:
            for t,v in steady():unit.sample(F(v))
    def frame(self,conditions):
        rows=[]
        for k,(s,f) in zip(self.units,conditions,strict=True):
            poll=[]
            for t,_,v in wave(s,f):
                if t%4!=3:continue
                pulse=k.sample(F(v))
                poll.append([v,pulse,int(k.ready)])
            rows.append(poll)
        return rows

if __name__=="__main__":
    check("01.sha256")
    check("unchanged.sha256")
    print(dump(baseline()))

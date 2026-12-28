"""Plan 17. A free occurrence might yield either mark. Holding its old
value is an intervention too. Every alteration returns to a fresh copy."""
from itertools import product
from record import record,read
from uses import Copy
from applied import prepare,Expressions,Latest
from return_use import Change,replace
from expressions import X,Y
from edits import actual
from functools import lru_cache


def conditions(n):
    return tuple({i:v for i,v in enumerate(row) if v is not None}
                 for row in product((None,0,1),repeat=n))


def pack(rows):
    # Nine bits per separate exposure, earliest occurrence first.
    return ''.join(format(sum(x<<j for j,x in enumerate(r)),'03x') for r in rows)


def appointed(agent,settings):
    @lru_cache(None)
    def make(op):
        rows=agent.rows if op is None else replace(agent.rows,op)
        scene=Copy(agent.original,tuple(t for _,t in rows),agent.ledger)
        return tuple(scene.changed(setting) for setting in settings)
    base=make(None)
    for i,op in enumerate(agent.formed()):
        trial=make(op)
        ref=base if i<len(agent.operations) else make(
            agent.operations[agent.further[i-len(agent.operations)].at])
        hits=[j for j,(a,b) in enumerate(zip(ref,trial)) if a!=b]
        few=min(hits,key=lambda j:len(settings[j])) if hits else None
        witness=None if few is None else (few,tuple(settings[few].items()),ref[few],trial[few])
        yield op,len(hits),witness,pack(trial)


def execute(current,forecasts,settings,save):
    device,agent=current[1:3]
    name='13-'+type(device.first).__name__
    book=[]
    for i,(op,number,witness,expected) in enumerate(forecasts):
        device.apply(op)
        result=pack(device.perform(row) for row in settings)
        device.reset()
        assert result==expected
        book.append((op,result))
    record(name+'-enacted.jsonl.gz',book,save=save)
    data=[r[:-1] for r in forecasts]
    record(name+'-examples.json',data,save=save)
    return data


def separate(current,save):
    device,agent=current[1:3]
    original=device.archive
    op=Change(8,0,1,6)
    assert op in agent.operations
    rows=[]
    for mark in ({},{6:1},{1:0},{1:0,6:0},{1:0,6:1}):
        a=device.perform(mark,True)
        device.apply(op)
        b=device.perform(mark,True)
        device.reset()
        rows.append((tuple(mark.items()),a,b))
    assert rows[0][1:]==rows[1][1:]
    assert all(a[-1][-1]==b[-1][-1] for _,a,b in rows[:-1])
    assert rows[-1][1][-1][-1]==0 and rows[-1][2][-1][-1]==1
    new_y=(0,0,0,0)
    cases=dict(free=actual(original,X,Y),initial=actual(original,X,Y,{0:1}),
               late=actual(original,X,Y,{6:0}),
               role=actual(original,X,Y,{}, {(6,0):0}),
               rule=actual(original,X,new_y),
               both=actual(original,X,Y,{0:1,1:0}),
               role_again=actual(original,X,Y,{0:1,1:0},{(6,0):0}),
               rule_again=actual(original,X,new_y,{0:1,1:0}))
    def outcomes(k):return tuple(t[-1] for t in cases[k])
    assert outcomes('role')==outcomes('late')==outcomes('rule')
    assert cases['late']!=cases['role']
    assert outcomes('role_again')!=outcomes('rule_again')
    record('13-effect.json',dict(control=rows,other=cases),save=save)


def local(save):
    # May a used role vary given independent control of preceding
    # results but a possible shared supplier for the other role?
    rows=[]
    for table,side,other in product(product((0,1),repeat=4),range(2),range(3)):
        def f(x,y):return table[2*x+y if side==0 else 2*y+x]
        cases=[(bits,f(bits[0],bits[other]),f(bits[1],bits[other]))
               for bits in product((0,1),repeat=3)]
        works=any(v!=w for b,v,w in cases)
        sensitive=any(f(0,x)!=f(1,x) for x in (0,1))
        assert works==sensitive
        rows.append((table,side,other,cases,works))
    record('13-local.jsonl.gz',rows,save=save)


def run(save=False):
    packets=[prepare(m,False) for m in (Expressions,Latest)]
    variations=conditions(9)
    forecasts=[]
    for packet in packets:
        name='13-'+type(packet[1].first).__name__
        proposed=list(appointed(packet[2],variations))
        record(name+'-prepared.jsonl.gz',proposed,save=save)
        forecasts.append(proposed)
    data=[execute(t,p,variations,save) for t,p in zip(packets,forecasts)]
    separate(packets[0],save)
    local(save)
    return [(sum(k>0 for _,k,_ in d[:16]),sum(k>0 for _,k,_ in d[16:]),d[12]) for d in data]

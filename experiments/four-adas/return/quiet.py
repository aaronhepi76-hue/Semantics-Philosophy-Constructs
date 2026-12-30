"""The zero-delivery condition, two independent checks and the selected lives."""
from itertools import product
from substitute import *
from reference import _four_mix


def condition(z):
    n = len(z.s)
    return max(z.s) < 3 and all(z.s[(i-1-z.p[i]) % n] < 2 for i in range(n))


def local_table(sim):
    # m=0 disables both receiver-specific modifications of the store.
    result=[]
    for s,x in product(range(3),range(2)):
        h = _four_mix(sim.a ^ ((4*s+2*x)*0x27d4eb2d))
        line = [s,x,h&3,int((h>>16)&7==0),int((h>>19)&7==0)]
        assert line[2] == (1,0,2)[s] and line[3]==0
        result.append(line)
    return result


def independent(n):
    found = 0
    for high in product(range(2),repeat=n):
        marks = tuple(2*h for h in high)
        possible = any([condition(FourState(marks,p,(0,)*n)) for p in product(range(2),repeat=n)])
        adjacent = any(h and high[i-1] for i,h in enumerate(high))
        assert possible == (not adjacent)
        found += int(possible)
    return found


def trace(sim,life):
    t = next(i for i,z in enumerate(life.states) if i>=17 and condition(z))
    fixed = life.pulses[t]
    assert all(condition(z) and z.p == life.states[t].p for z in life.states[t:])
    assert all(v == fixed for v in life.pulses[t:])
    assert not any(any(v) for v in life.incoming[t:])
    return dict(local_start=local(life.start), incoming=bits(life.inputs()),
                act=life.act, t=t, local_before_17=local(life.states[16]),
                local_after_17=local(life.states[17]), local_final=local(life.end),
                sender_17=8-life.states[16].p[0],
                at_20=[bits(row) for row in life.states[20]],
                after_20=bits(life.pulses[20]), final=[bits(row) for row in life.end])


def report():
    k=14958
    sim=CopyRing(k,True)
    a,b=originals(sim)
    assert local(a.start)==local(b.start) and a.marks==b.marks
    assert a.marks[16]==0
    diff=differing(a.inputs(),b.inputs())
    result=dict(k=k,marks=bits(a.marks),steps=[t+1 for t in diff],zero_table=local_table(sim),
                possible={str(n):independent(n) for n in range(4,9)})
    for name,h in [('P',a),('Q',b)]:
        x=free(sim,h,16)
        assert free(sim,h)==h and play(sim,h,x.inputs())==x
        assert x.act != h.act and differing(x.inputs(),h.inputs())==[16]
        assert not any(h.inputs()[17:])
        times=[i for i in range(65)
               if any(u[1:]!=v[1:] for u,v in zip(h.states[i],x.states[i]))]
        changed_inputs=[i+1 for i in range(64) if h.incoming[i][1:]!=x.incoming[i][1:]]
        others = [[u+1,i+1,1+(i-1-h.states[u].p[i])%8,
                   1+(i-1-x.states[u].p[i])%8,h.incoming[u][i],x.incoming[u][i]]
                  for u in range(64) for i in range(1,8)
                  if h.incoming[u][i]!=x.incoming[u][i]]
        settings = [[field,i+1,a,b] for field in ('p','r') for i,(a,b) in
                    enumerate(zip(getattr(h.end,field),getattr(x.end,field))) if a!=b]
        assert others == ([] if name=='P' else [[u,3,1,1,0,1] for u in (18,19,20)])
        assert settings == ([] if name=='P' else [['p',3,1,0],['r',1,1,0]])
        if name=='P':
            assert not times
            # A post-review counterexample. Change only the last outside bit.
            assert h.marks[-1]==0
            alt=sim.life(64,h.start,marks=h.marks[:-1]+(1,))
            variant=free(sim,alt,16)
            for old,new in ((h,alt),(x,variant)):
                assert old.incoming==new.incoming and old.pulses==new.pulses and old.act==new.act
            assert alt.end.r[0]!=variant.end.r[0] and h.end[1:]==x.end[1:]
            result['last_mark_one_P']=dict(original=trace(sim,alt),changed=trace(sim,variant))
        result[name]=dict(original=trace(sim,h),changed=trace(sim,x),
                          elsewhere=others,changed_inheritance=settings,
                          first_other_state=times[0] if times else None,
                          first_other_delivery=changed_inputs[0] if changed_inputs else None,
                          identical_inheritance=h.end[1:]==x.end[1:])
    return result


if __name__=='__main__':
    print(json.dumps(report(),indent=2))

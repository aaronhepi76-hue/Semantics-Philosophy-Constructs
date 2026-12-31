"""Test route, individual deliveries, two units of load, and use after clearing."""
from pathlib import Path
import sys
import json
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from alternate import helpers, after, run, advance
from ring import on, signal, load, change, State, F as Q


def resume(n,h,start,mods=None,replace=None):
    steps = list(after(n))
    idx = next(i for i,row in enumerate(steps) if row[0]==start)
    s = replace if replace is not None else h[steps[idx-1][0]]
    return dict(advance(s,steps[idx:],mods))


def last(n,s,miss=False):
    A,B,C,R,F,Y,W,Z = helpers(n)
    t = resume(n,{},'W',{'last':('miss',W,Y)} if miss else None,s)
    arrival = t['W']
    if miss:
        arrival = State(arrival.pulses & ~(1<<W),arrival.loads)
    return int(Y in on(t['last'])), signal(arrival,Y)


def probes(n,h,counts):
    A,B,C,R,F,Y,W,Z = helpers(n)
    p = h['pause']
    natural = (int(Y in on(h['N'])),int(Y in on(h['G'])))
    N,G = natural
    bit,margin = last(n,p)
    assert bit == int(N and not G)
    assert last(n,p,True) == (0,0)
    assert on(h['N']) in ((Z,),(Y,Z)) and on(h['G']) in ((W,),(Y,W))
    for name,tag,phase,x,can_flip in [('N',Z,'apart',N,not G),('G',W,'gap',G,N)]:
        mod = (Y,tag,1-2*x)
        edit = change(p,mod)
        post,value = last(n,edit)
        assert (bit!=post) == can_flip
        d = Q(mod[2],n+7)
        assert value-margin == (d if name=='N' else d-mod[2])
        counts[name+'_unit_matters'] += bit!=post
        counts[name+'_unit_inert'] += bit==post

        removed = resume(n,h,name,{name:('low',Y)})
        assert removed['pause'] == (change(p,(Y,tag,-1)) if x else p)
        assert (on(removed['last']) != on(h['last'])) == bool(can_flip and x)
        restore = resume(n,h,name,{name:('high' if x else 'low',Y)})
        assert all(s==h[k] for k,s in restore.items())
        senders = on(h[phase])
        assert bool(senders) == bool(x)
        for i in senders:
            omit = resume(n,h,name,{name:('miss',i,Y)})
            assert omit['pause'] == (p if len(senders)>1 else removed['pause'])
            counts[name+'_transmission_'+('redundant' if len(senders)>1 else 'sole')] += 1

        if x:
            moved = change(p,(Y,tag,-1),(Y,C,1))
            assert sum(moved.loads[Y])==sum(p.loads[Y])
            if name == 'N':
                assert last(n,moved)==(bit,margin)
            else:
                assert N == 1 and last(n,moved)==(1,margin+1)
            counts[name+'_redirected'] += 1
    counts['case_'+str(N)+str(G)] += 1


def check(n):
    A,B,C,R,F,Y,W,Z = helpers(n)
    from ring import films
    counts = Counter()
    cases = {}
    for f in films(n):
        h = run(n,f)
        probes(n,h,counts)
        if f in ((0,1,2,3),(0,1,n-1,n-2),(0,1,3,4),(0,1,3,2)):
            cases[f] = h
    def code(t):
        return tuple(int(Y in on(t[k])) for k in ('N','G','last'))
    assert code(cases[0,1,2,3]) == (1,0,1)
    assert code(cases[0,1,n-1,n-2]) == (0,0,0)
    assert code(cases[0,1,3,4]) == (1,0,1)
    assert code(cases[0,1,3,2]) == (1,1,0)
    # A route interrupted at a site that was never lit.
    t = cases[0,1,2,3]
    missed = resume(n,t,'wave2',{'wave2':('miss',3,4)})
    control = resume(n,t,'wave2',{'wave2':('miss',1,4)})
    restored = resume(n,t,'wave2',{'wave2':('high',4)})
    assert control == restored and all(t[k] == v for k,v in control.items())
    assert signal(t['wave1'],4) == Q(1,6)
    assert set(on(missed['gap'])) == set(range(4,n))
    assert code(missed) == (1,1,0)
    if n==5:
        assert signal(t['wave1'],2) == 0
        tie = resume(n,t,'wave2',{'wave2':('tie',2)})
        assert on(tie['wave2']) != on(t['wave2'])
        counts['tie_response_N_G_last'] = code(tie)
    return dict(n=n,**counts,missing_3_to_4=code(missed),
                witnesses=[[list(f),code(h)] for f,h in cases.items()])


if __name__ == '__main__':
    print(json.dumps([check(n) for n in range(5,13)],indent=2))

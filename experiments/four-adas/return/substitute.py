"""Substitute a single receipt with or without control of later inputs."""
from one_contact import *
from reference import FourReplay, FourLife, FourState, _four_mix

N = 8


def free(sim, original, t=None):
    """Independent stepper. Replace only the chosen input, after selecting the sender."""
    starts = original.start
    s, p, r = starts
    states, arrivals, pulses = [starts], [], []
    for u,x in enumerate(original.marks):
        out = tuple(v >> 1 for v in s)
        received = tuple(out[(i-1-p[i])%N] ^ int(i == 0 and u == t) for i in range(N))
        arrivals.append(received)
        pulses.append(out)
        ns, np_, nr = [], [], []
        for i,m in enumerate(received):
            h = _four_mix(sim.a ^ ((4*s[i]+2*x+m)*0x27d4eb2d))
            v = (h & 3) ^ (r[i]&m)
            if s[i] == 3 and x == m == 1:
                v ^= i%4
            ns.append(v)
            np_.append(p[i] ^ int(((h>>16)&7)==0))
            nr.append(r[i] ^ int(((h>>19)&7)==0))
        s,p,r = tuple(ns),tuple(np_),tuple(nr)
        states.append(FourState(s,p,r))
    pulses.append(tuple(v>>1 for v in s))
    return FourLife(starts,states[-1],s[0]>>1,original.marks,tuple(states),
                    tuple(arrivals),tuple(pulses),2)


def play(sim, life, inputs):
    return sim.life(64,life.start,marks=life.marks,inputs={0:inputs})


def local_history(life):
    return [local(s) for s in life.states]


def test_key(item):
    k, count = item
    sim = CopyRing(k,True)
    pair = originals(sim)
    a,b = pair
    assert a.act != b.act and a.marks == b.marks and local(a.start) == local(b.start)
    diff = differing(a.inputs(),b.inputs())
    assert len(diff) == count
    for host,other in (pair,pair[::-1]):
        assert free(sim,host) == play(sim,host,host.inputs()) == host
        exchanged = play(sim,host,other.inputs())
        assert local_history(exchanged)==local_history(other) and exchanged.act == other.act
    events = []
    for t in diff:
        row = [t]
        for host,other in (pair,pair[::-1]):
            live = free(sim,host,t)
            modified = list(host.inputs())
            modified[t] = other.inputs()[t]
            fixed = play(sim,host,modified)
            assert live.states[:t+2] == fixed.states[:t+2]
            assert live.states[:t+1] == host.states[:t+1]
            assert fixed.inputs() == tuple(modified)
            assert play(sim,host,live.inputs()) == live
            more = differing(live.inputs(),modified)
            if more:
                u = more[0]
                assert u > t
                i = 7-live.states[u].p[0]
                sender_changed = int(host.pulses[u][i] != live.pulses[u][i])
                assert not sender_changed or u >= t+4
                if not sender_changed:
                    assert live.states[u].p[0] != host.states[u].p[0]
            else:
                u, sender_changed = -1,-1
                assert live == fixed
            row.extend([int(live.act!=host.act),int(fixed.act!=host.act),u,sender_changed])
        events.append(row)
    return k,events


def run(distances):
    todo = [(int(k),d) for k,d in distances.items() if d>0]
    with Pool(4) as pool:
        return dict(pool.map(test_key,todo))


if __name__ == '__main__':
    print(json.dumps(run(json.loads((HERE/'distance.json').read_text())),separators=(',',':')))

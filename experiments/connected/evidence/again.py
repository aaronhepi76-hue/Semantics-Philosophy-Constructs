"""Use the newly formed distinction, then encounter the late exception."""
from pathlib import Path
from copy import deepcopy
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collision import prepare, restore
from cases import deposit
from concealed import make, translate
from refine import Refinement, fold, output
from census import difference, external


def automaton():
    # Count completed pairs through six. Keep a separate overflow.
    # 2*i is before the next p, 2*i+1 awaits q, 16 accepts, 17 fails.
    edges = []
    for count in range(8):
        edges.append([2*count+1, 17, 16 if count != 6 else 17])
        edges.append([17, 2*min(count+1,7), 17])
    return [int(i==16) for i in range(18)], edges+[[17]*3,[17]*3]


def transfer():
    next_acts = []
    for row in prepare():
        _, name, d, backward, _ = row
        machine, status = restore(*row)
        packet = machine.ready
        op, out = packet['join'], packet['out']
        ref = lambda s: fold(packet,translate(s,name))
        l, r = ref('pqpqp'), ref('pqpqa')
        a, b = ref('qpq'), ref('qqp')
        assert a != b and a == ref('q')
        edited = deepcopy(op)
        edited[l][a] = op[l][b]
        def channel(t, middle):
            return out[t[t[l][middle]][r]]
        counts = [0]*4
        for piece in map(''.join,product('pqa',repeat=3)):
            m = ref(piece)
            specific = ref({'qpq':'qqp','qqp':'qpq'}.get(piece,piece))
            global_change = {a:b,b:a}.get(m,m)
            normal = channel(op,m)
            switched = channel(op,specific)
            global_out = channel(op,global_change)
            changed = channel(edited,m)
            right_grouping = out[edited[l][edited[m][r]]]
            restored = channel(op,m)
            assert normal == out[op[l][op[m][r]]] == restored
            values = [int(switched!=normal), int(global_out!=normal),
                      int(changed!=normal), int(changed!=right_grouping)]
            counts = [x+y for x,y in zip(counts,values)]
            next_acts.append((name,d,backward,piece,l,m,r,normal,switched,global_out,
                              changed,right_grouping,restored))
        assert counts == [2,25,1,1]
    deposit('11-before.jsonl.gz',next_acts)
    observed = []
    for i,(name,d,backward,piece,l,m,r,normal,*_) in enumerate(next_acts):
        text = translate('pqpqp'+piece+'pqpqa',name)
        replies = [make(version,name,d)(text) for version in ('I','II','late')]
        assert replies[0]==replies[1]==normal
        assert (replies[2]!=normal)==(piece=='qpq')
        observed.append((i, text, replies))
    deposit('11-after.jsonl.gz', observed)


def late():
    alphabet = 'pqa'
    instrument = make('late',alphabet,0)
    learner = Refinement(alphabet)
    learner.settle(instrument)
    learner.later(alphabet,instrument(alphabet))
    prior = learner.settle(instrument)
    assert all(make('I',alphabet,0)(s)==v for s,v in learner.log.items())
    colours, edges = automaton()
    exact = external(colours, edges, alphabet)
    witness = difference(prior, colours, edges, alphabet)
    chosen = 'pq'*6+'a'
    assert witness == chosen
    panel = ["pq"*k+"a" for k in range(9)]+["p","q","pp","qa","pa"]
    forecast = {s:output(prior,s) for s in panel}
    deposit('11-prior.json', dict(table=prior, contact_count=len(learner.log), predictions=forecast))
    learner.later(chosen,instrument(chosen))
    new = learner.settle(instrument)
    further = difference(new, colours, edges, alphabet)
    now = {s:output(new,s) for s in panel}
    assert now[chosen] == 0
    assert all(output(new,w)==v for w,v in learner.log.items())
    if further is None:
        assert exact == len(new['out'])
    else:
        assert instrument(further) != output(new,further)
    print('Later',len(new['out']), 'outside',exact, 'next difference',further,
          'readings',len(learner.log),'longest',max(map(len,learner.log)))
    deposit('11-later.jsonl.gz',learner.events)
    deposit('11-readings.jsonl.gz',list(learner.log.items()))
    deposit('11-check.json',dict(needed=exact, difference=further, changed=now,
                                actual={s:instrument(s) for s in panel}))


if __name__=='__main__':
    transfer()
    late()

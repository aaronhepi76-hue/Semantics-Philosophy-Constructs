"""Check deliveries to the same recipient under the two founding histories."""
from collections import Counter
from multiprocessing import Pool
from first import *
from fresh import CopyRing, local, imposed, bits


def differing(a, b):
    return [i for i,(x,y) in enumerate(zip(a,b,strict=True)) if x != y]


def originals(sim):
    """The crossed lines cannot affect the two parent lines."""
    parents = sim.founders()
    a, _, _, b = sim.cross(parents)
    for g in range(1,65):
        x, y = [sim.life(g,sim.birth(g,z,vary=True),trace=g==64) for z in (a,b)]
        assert x.marks == y.marks
        a,b = x.end,y.end
    return x,y


def count_receipts(k):
    a,b = originals(CopyRing(k,True))
    assert a.act != b.act
    if local(a.start) != local(b.start):
        return k,-1
    d = differing(a.inputs(), b.inputs())
    assert d
    return k,len(d)


def candidates(data):
    c, m = data['repeated'], data['moved']
    keys = (FIRST+np.flatnonzero(merged(c,3)&split(m,3))).tolist()
    with Pool(4) as pool:
        return dict(pool.map(count_receipts,keys))


def load(path):
    with np.load(path, allow_pickle=False) as z:
        rec = make_record(z)
        assert rec == json.loads((HERE/'panel.json').read_text())
        return dict(z)

"""Check which readings renew a displayed value. The five connections
and the intervention on the first transmission belong to the investigator.
"""
from pathlib import Path
from itertools import product
from hashlib import sha256
import json
import sys

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
assert sha256((HERE/'original/sense.py').read_bytes()).hexdigest() == (
    "e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287")
assert sha256((HERE/'Before-renewal.txt').read_bytes()).hexdigest() == (
    "9d8cbe7e1a312e71b491ab22532234971b9c0c60911dd4e244913558d78da606")
sys.path.insert(0, str(HERE/'original'))
from sense import Receptor, PulseFile

PATHS = ('Keep', 'Every', 'Either', 'Both', 'Changes')

def run(path, lights, alter_first=False):
    assert path in PATHS
    assert not alter_first or path in ('Every', 'Changes')
    detector = Receptor(kind='stay' if path in ('Either','Both') else 'hold',period=4)
    recorder = PulseFile(1)
    invert = int(path=='Both')
    previous = None
    periods = []
    for light in lights:
        updates = []
        for _ in range(4):
            read = detector.step(9 * (invert ^ light))
            updates.append(vars(detector).copy())
        assert read is not None
        source = invert ^ read
        first = previous is None
        transmit = (first or (path != 'Keep' and
                               (path != 'Changes' or source != previous)))
        previous = source  # Independent of the subsequent transfer.
        arrived = None
        if transmit:
            arrived = source ^ int(first and alter_first)
            recorder.step(9*arrived)
        periods.append(dict(light=light,detector_steps=updates,source=source,
                       enabled=transmit,delivered=arrived,
                       held=recorder.last_values()[0],age=recorder.ages[0],
                       record=recorder.copyout()))
    return periods

def only_upstream(seq):
    return [(p['detector_steps'],p['source'],p['enabled']) for p in seq]

def check():
    ordinary = {}
    altered = {}
    paths = ('Every','Changes')
    for p,q in product((0,1), repeat=2):
        key = f'{p}{q}'
        normal = ordinary[key] = {path:run(path,(p,q)) for path in PATHS}
        assert [normal[path][-1]['held'] for path in PATHS]==[p,q,p|q,p&q,q]
        assert all(seq[0]['held']==p for seq in normal.values())
        copies = altered[key] = {path:run(path,(p,q),True) for path in paths}
        for path in paths:
            assert only_upstream(copies[path])==only_upstream(normal[path])
            assert copies[path][0]['held']==1-p
            assert copies[path][1]['delivered']==normal[path][1]['delivered']
        assert [copies[x][-1]['held'] for x in paths]==[q,1-p if p==q else q]
    after = {path:run(path,(0,0,1)) for path in paths}
    for i,path in enumerate(paths):
        assert after[path][:2]==ordinary['00'][path]
        assert after[path][-1]['record']==(((3-i,((0,1,2-i),)),),0)
    totals = {}
    for n in range(1,9):
        totals[n] = 0
        for lights in product((0,1),repeat=n):
            a,b = (run(x,lights) for x in paths)
            assert [p['detector_steps'] for p in a]==[p['detector_steps'] for p in b]
            assert [p['held'] for p in a]==[p['held'] for p in b]==list(lights)
            assert [p['delivered'] for p in a]==list(lights)
            assert [p['delivered'] for p in b if p['enabled']]==[
                    v for i,v in enumerate(lights) if not i or v!=lights[i-1]]
            totals[n]+=1
    return dict(ordinary=ordinary,changed_first_delivery=altered,
                ordinary_third_high=after,ordinary_sequences_checked_by_length=totals)

if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))

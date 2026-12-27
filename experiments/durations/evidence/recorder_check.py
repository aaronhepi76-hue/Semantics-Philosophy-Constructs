"""Questions posed by the investigator about an unchanged PulseFile.
The recorder is only called with voltages. No modification or training."""
import sys
import json
from pathlib import Path
from hashlib import sha256
from itertools import product

here = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")
def digest(name):
    return sha256((here / name).read_bytes()).hexdigest()
plan = digest('Before-the-recorder-check.txt')
recorder = digest('sense.py')
assert plan == '333a517f1b2f545ffdb605d36ef3409defccebb4bc9a073cd306cf50087b9d98'
assert recorder == 'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287'
sys.path.insert(0, str(here))
from sense import PulseFile

# Indices run from low to high. Tuple entries in a route list the responding pitches.
direct = ((0,), (1,), (2,), (3,))
wiring = {'direct': direct, 'near': direct+((0,1),(3,2)), 'crossed': direct+((0,2),(3,1))}
starts = {'together': (), 'lowest earlier': (0,), 'highest earlier': (3,)}
endings = {'lower inner ends': (2,), 'higher inner ends': (1,)}

def example(start, arrangement, end):
    route = wiring[arrangement]
    instance = PulseFile(len(route))
    record = []
    for sounding in (starts[start], (0,3), (1,2), endings[end], ()):
        volts = tuple(9 if set(band).intersection(sounding) else 0 for band in route)
        previous = len(instance.rows)
        instance.step(*volts)
        # Read the state after the step. Nothing from this snapshot is returned.
        record.append(dict(input=volts, current=tuple(instance.states),
                           lengths=tuple(instance.ages), since=instance.since,
                           threshold=instance.threshold,
                           added=tuple(instance.rows[previous:])))
    return record

def changes(step):
    return {i:(new,age) for gap,rows in step['added'] for i,new,age in rows}

def check(data):
    for start,end in product(starts,endings):
        a,b=(data[start,key,end] for key in ('near','crossed'))
        assert a[:3] == b[:3]
        assert a[3]['input'] != b[3]['input']
        assert a[3]['added'] != b[3]['added']
        base = data[start,'direct',end]
        assert base[2]['lengths']==(1,1,1,1)
        assert base[2]['current']==(0,1,1,0)
        assert base[2]['since']==0
        assert base[3:] == data['together','direct',end][3:]
        for other in starts:
            assert (base[:3] == data[other,'direct',end][:3]) == (start == other)
        for kind in ('near','crossed'):
            rows = data[start,kind,end]
            assert all(r['input'][:4]==s['input'] for r,s in zip(rows,base))
            expected = (2+int(start=='lowest earlier'), 2+int(start=='highest earlier'))
            assert rows[2]['lengths']==(1,1,1,1)+expected
            first = 0 if (end=='lower inner ends')==(kind=='near') else 1
            last = 1-first
            assert changes(rows[3])[4+first]==(0,expected[first])
            assert 4+last not in changes(rows[3])
            assert rows[3]['lengths'][4+last]==expected[last]+1
            assert changes(rows[4])[4+last]==(0,expected[last]+1)
            assert 4+first not in changes(rows[4])
            assert rows[4]['current']==(0,)*6
    for start,route in product(starts,wiring):
        assert data[start,route,'lower inner ends'][:3]==data[start,route,'higher inner ends'][:3]

def run():
    data = {case:example(*case) for case in product(starts,wiring,endings)}
    check(data)
    result = dict(plan_sha256=plan, source_sha256=recorder, contacts=wiring,
                  histories=[dict(start=s,route=w,end=e,steps=r) for (s,w,e),r in data.items()])
    print(json.dumps(result,sort_keys=True,indent=1))
if __name__=='__main__':
    run()

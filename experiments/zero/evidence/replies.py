"""What did each zero change on piece 3? No alterations inside the worker."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
from zipfile import ZipFile
from tempfile import TemporaryDirectory
from itertools import product
import sys,json

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from reconstruct import ARCHIVE,DIGEST,original_state,possible,full


def summary(act):
    return dict(target_forecast=act['forecast'],proposals=act['grounds'],
                next_request=act['ask'],predicted_reply=act['predict'])


def trial(Ada, public, candidates, schedule, location):
    recorded=[candidates[j][k] for j,k in enumerate(schedule)]
    prefix=json.loads(json.dumps([public,recorded[:2]]))
    a=original_state(Ada,prefix)
    op,events=recorded[2]
    a.start(*op)
    for n in range(location+1):
        v=a.act()
        assert v==events[n][0]
        if n<location:
            a.hear(events[n][1])
    assert v['ask']==location and events[location][1]==0
    result=dict(before=summary(v))
    for name,y in [('zero',0), ('absent',None), ('one',1)]:
        c=deepcopy(a)
        c.hear(y)
        act=c.act()
        if name=='zero':
            assert act==events[location+1][0]
        result[name]=summary(act)
    return result


def compare(root):
    sys.path[:0]=[str(root/'composite'),str(root)]
    import demo
    from candidate import Ada
    item=demo.source()
    s=original_state(Ada,item['record'])
    choices=possible(Ada,s)
    original=tuple(x[0][0] for x in item['record'][1])
    out=[]
    for seq in product(*choices):
        if set(seq)!=set(original):
            continue
        measurements={k:trial(Ada,s.public,choices,seq,q) for k,q in [('R',1),('Q',2)]}
        # Check equality of all internal fields after each completed piece,
        # not just the combined record at the end of piece eight.
        for stop in range(1,9):
            x=original_state(Ada,[item['record'][0],item['record'][1][:stop]])
            record=[list(s.public),[choices[j][t] for j,t in enumerate(seq[:stop])]]
            y=original_state(Ada,json.loads(json.dumps(record)))
            assert full(vars(x))==full(vars(y))
        out.append(dict(questions=seq,recorded=(seq==original),
                        every_ordinary_end_state_matches=True,comparisons=measurements))
    assert len(out)==6
    return out


if __name__=='__main__':
    if not __debug__ or sha256(ARCHIVE.read_bytes()).hexdigest()!=DIGEST:
        raise SystemExit('Use the specified archive and normal Python checks.')
    with TemporaryDirectory() as d, ZipFile(ARCHIVE) as z:
        assert z.testzip() is None
        z.extractall(d)
        out=compare(Path(d)/'Ada-small-replay')
    print(json.dumps(out,sort_keys=True,indent=2))

"""Outside records. This module gives no data or results to a recipient."""
from pathlib import Path
import hashlib, json, gzip, sys
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'records'
sys.path.insert(0,str(ROOT/'receiver'))
from circle import Circle


def compact(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()


def record(name,obj,*,save=False):
    plain=name.endswith('.json')
    assert plain or name.endswith('.jsonl.gz')
    raw=((json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
         if plain else b''.join(compact(row)+b'\n' for row in obj))
    path=DATA/name
    if save:
        with path.open('xb') as file:
            file.write(raw if plain else gzip.compress(raw,mtime=0))
    received=path.read_bytes()
    if not plain:received=gzip.decompress(received)
    assert received==raw, name
    print(name,'items',len(obj),'content',hashlib.sha256(raw).hexdigest()[:16],flush=True)


def read(name):
    return json.loads((DATA/name).read_bytes())


def sight(frame):
    f=[0]*6
    for i,x in frame:
        assert f[i]==0 and x in (1,2,3)
        f[i]=x
    return tuple(tuple(f[i]+f[(i+1)%6] for i in g) for g in ((0,2,4),(5,1,3)))

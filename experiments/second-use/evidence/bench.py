"""Experimenter's arrangements, wholly outside the receiving operations."""
from itertools import permutations,product
from hashlib import sha256
from pathlib import Path
import gzip
import json
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'receiver'))
from circle import Circle

LEVELS=(1,2,3)
SCALES=tuple(product(LEVELS,repeat=3))
BASE=(0,1,2,3,3,3)
EFG={'E':(1,2,3,3,2,1),'F':(1,3,3,3,1,1),'G':(3,2,2,2,2,1)}
OLD={'A+':(1,0,5,0,0,0),'A-':(5,0,5,0,0,0),
     'B+':(3,2,1,2,3,3),'B-':(3,2,3,2,3,3)}
TWO=(2,)*6
NORMAL={'again':'r','new':'s'}
REVERSE={'again':'s','new':'r'}

def opposite(track):
    return tuple((p+3)%6 for p in track)

def pair(i,j,x=2,y=2):
    assert i!=j and x in LEVELS and y in LEVELS
    a=[0]*6
    a[i],a[j]=x,y
    return ((a[0]+a[1],a[2]+a[3],a[4]+a[5]),
            (a[5]+a[0],a[1]+a[2],a[3]+a[4]))

def tape(track,other=None,xs=None,ys=None):
    n=len(track)
    if other is None:other=opposite(track)
    if xs is None:xs=(2,)*n
    if ys is None:ys=(2,)*n
    return tuple(pair(i,j,x,y) for i,j,x,y in zip(track,other,xs,ys,strict=True))

def field(seq, route=BASE, other=TWO):
    return tape(route,xs=seq,ys=other)

def run(data):
    w=Circle()
    rows=[]
    for view in data:
        report=w.step(view)
        assert report is not None and not w.stopped and len(w.effects)==1
        rows.append((report,w.state()))
    return w,tuple(rows)

def marks(report, alphabet=NORMAL):
    _,(branch,)=report
    return tuple((j,alphabet[v]) for j,n,c,v in branch)

def encode(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()

def emit(name, data, write):
    dest=ROOT/'records'/name
    if name.endswith('.jsonl.gz'):
        raw=b''.join(encode(row)+b'\n' for row in data)
    else:
        raw=(json.dumps(data,indent=2,sort_keys=True)+'\n').encode()
    if write:
        with dest.open('xb') as f:
            f.write(gzip.compress(raw,mtime=0) if name.endswith('.gz') else raw)
    check=dest.read_bytes()
    if name.endswith('.gz'): check=gzip.decompress(check)
    assert raw==check, name
    print(name, len(data),'entries',sha256(raw).hexdigest()[:12],flush=True)

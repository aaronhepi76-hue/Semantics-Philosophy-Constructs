"""Examiner's finite world, generation, and record checking. Standard library."""
from pathlib import Path
from hashlib import sha256
from itertools import product
import json, gzip, sys

ROOT = Path(__file__).resolve().parent
ZERO = (0, 0)
SHAPES = {'short': (1,), 'signed': (2, -1, -1)}
SUFFIX = 30
END = 44
SCENES = {'A': ((3, 2), (1, 2)), 'B': ((2, 3), (2, 1)),
          'A reversed': ((1, 2), (3, 2)), 'B reversed': ((2, 1), (2, 3))}
if not __debug__:
    raise SystemExit('Please keep Python assertions enabled.')


def digest(data):
    return sha256(data).hexdigest()


def encode(obj):
    return json.dumps(obj, separators=(',', ':'), sort_keys=True).encode()


def plan(stem):
    p = next((ROOT/'plans').glob(stem+'-*.txt'))
    return digest(p.read_bytes())


def record(name, obj, packed=False):
    """Normal operation compares. Only explicit creation in an empty dir writes."""
    path = ROOT/'records'/(name+('.jsonl.gz' if packed else '.json'))
    if packed:
        data = b''.join(encode(line)+b'\n' for line in obj)
    else:
        data = (json.dumps(obj, sort_keys=True, indent=1)+'\n').encode()
    if sys.argv[1:] == ['--create']:
        with path.open('xb') as f:
            f.write(gzip.compress(data, mtime=0) if packed else data)
    else:
        assert not sys.argv[1:]
        prev = path.read_bytes()
        if packed:
            prev = gzip.decompress(prev)
        assert prev == data, name
    print(name, len(obj), digest(data)[:16], flush=True)


def pairs(seq):
    """Sparse physical events. The duplicate time convention is addition."""
    field = {}
    for t, level in seq:
        assert t>=0 and len(level)==2 and all(type(x)==int and 0<=x for x in level)
        x,y = field.get(t,ZERO)
        field[t]=(x+level[0], y+level[1])
        assert max(field[t])<=4
    return {t:z for t,z in field.items() if z!=ZERO}


def microphones(seq,shape='short',end=END,delays=(5,7,7,5)):
    world=pairs(seq)
    sounds=[[0]*2 for _ in range(end)]
    for t,(x,y) in world.items():
        for source,value in enumerate((x,y)):
            if value==0:
                continue
            for side in (0,1):
                time=t+delays[2*source+side]
                for k,q in enumerate(SHAPES[shape]):
                    assert 0<=time+k<end
                    sounds[time+k][side]+=q*value
    lo,hi = (0,8) if shape=='short' else (-16,16)
    assert all(lo<=q<=hi for tick in sounds for q in tick)
    return tuple(map(tuple,sounds))


def sparse(tape):
    return [[t,*v] for t,v in enumerate(tape) if tuple(v)!=ZERO]


def openings():
    for levels in product(range(4),repeat=6):
        yield tuple((t,levels[i:i+2]) for t,i in zip((18,20,22),(0,2,4)))


def trial(name,probe=(2,2),coincide=False):
    a,b=SCENES[name]
    return ((20,a),(20 if coincide else 22,b),(30,probe))

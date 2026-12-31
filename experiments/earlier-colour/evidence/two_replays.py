"""Check all intermediate drives and all final entries across the two implementations."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import sys
import json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from network import Ring, bits
from physical_reference import _run, _prepare
from census import films


def agree(t,A,X,red,R):
    ix, unit, initial, _ = _prepare(t.n)
    checks = Counter()
    assert unit == t.unit
    other, last = _run(t.n,A,X,red,R)
    p = t.initial
    for (tag,v), (label,forced,allowed), (lit,drives) in zip(
                t.run(A,X,red,R),t.contacts(A,X,red,R),other,strict=True):
        assert tag==label and set(allowed)==drives.keys()
        for name in allowed:
            assert drives[name]==t.amount(p,name), (A,X,red,label,name)
        assert t.enabled(v)==lit
        checks.update(visits=1,allowed_drives=len(allowed),pulses=len(lit))
        p=v
    for i,j in combinations(t.sites,2):
        assert last[ix[i]][ix[j]]==p.loads[t.index[i]][t.index[j]]
    checks.update(histories=1,final_pairs=t.N*(t.N-1)//2)
    return checks


def check():
    rows = []
    for n in (7,8,9,10,11,12,16):
        t = Ring(n)
        count = Counter()
        a = bits(*range(0,n-2,2))
        if n < 12:
            cases = sorted(films(n))
            data = [cases[j*(len(cases)-1)//12] for j in range(13)]
        else:
            full = (1<<n)-1
            data = [(a,a<<1),(full,full),(0,0)]
        if n==8:
            data += [(42,21),(42,84),(170,85)]
        if n==16:
            data += [(A,65535-A) for A in (38250,54570)]
        for A,X in sorted(set(data)):
            for rounds in sorted({0,t.rounds-1,t.rounds,t.rounds+1,t.rounds+2}):
                count.update(agree(t,A,X,A&0x6909,rounds))
        rows.append(dict(n=n,**count))
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps(check(),indent=2,sort_keys=True))

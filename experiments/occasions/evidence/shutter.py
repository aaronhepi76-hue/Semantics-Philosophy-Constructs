"""Examiner's enumeration of possible occasions, never input to a recipient."""
import itertools
import json
from hashlib import sha256
from pathlib import Path
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
here = Path(__file__).resolve().parent
assert sha256((here/'Before-revisiting-the-shutter.txt').read_bytes()).hexdigest()==(
    "a9e32e995e171ea6425a08225edb8391d55b6b0134a929a44c52ef24f96b968e")

def words(n):
    yield from itertools.product((0,1), repeat=n)

def named_cases():
    out={}
    for name, n, sample, window in [
        ('Complete',2,(0,1),(0,1)),
        ('Copy',2,(0,0),(0,1)),
        ('Third',3,(0,1),(1,2)),
        ('One_continuous_read',2,(0,1),(0,1)),
        ('Missed_by_continuous_read',2,(0,),(0,1))]:
        histories=[]
        for lamp, gate in itertools.product(words(n),repeat=2):
            flashes=[int(x and y) for x,y in zip(lamp,gate)]
            levels=[flashes[t] for t in sample]
            if name.endswith('continuous_read'):
                levels=[int(any(levels))]
            shutter=[gate[t] for t in window]
            if any(levels) or sum(shutter)!=1:
                continue
            histories.append(dict(lamp=lamp,shutter=gate,registered=flashes,
                                  light_delivered=levels,shutter_in_time_order=shutter))
        smallest=min(h['lamp'].count(0) for h in histories)
        assert smallest==int(name in ('Complete','One_continuous_read'))
        out[name]=dict(places=n,light_origins=[x+1 for x in sample],
                       shutter_origins=[x+1 for x in window],histories=histories,
                       least_off=smallest)
    return out

def partial(n):
    # A hidden history and independent subsets of admitted reports in each stream.
    masks=list(words(n))
    select=[[i for i,x in enumerate(m) if x] for m in masks]
    totals={}
    lower={}
    attempts=0
    for lamp,gate in itertools.product(words(n),repeat=2):
        off=lamp.count(0)
        flashes=[x*y for x,y in zip(lamp,gate)]
        def count(bits,positions):
            high=sum(bits[i] for i in positions)
            return len(positions)-high,high
        measurements=[count(flashes,m) for m in select]
        shutters=[count(gate,m) for m in select]
        for (d,f),(c,o) in itertools.product(measurements,shutters):
            totals.setdefault((d,f,o,c),set()).add(off)
            lower[(d,o)]=min(off,lower.get((d,o),n))
            attempts+=1
    assert attempts==16**n
    for dmin,omin in itertools.product(range(n+1),repeat=2):
        possible=min(m for (d,o),m in lower.items() if d>=dmin and o>=omin)
        assert possible==max(0,dmin+omin-n)
    for d,f,o,c in itertools.product(range(n+1),repeat=4):
        got=totals.get((d,f,o,c),set())
        permitted=(d+f<=n and o+c<=n and f+c<=n)
        want=set(range(max(0,d+o-n),n-f+1)) if permitted else set()
        assert got==want,(n,d,f,o,c,got,want)
    return dict(history_and_subset_cases=attempts,feasible_count_patterns=len(totals),
                all_count_patterns=(n+1)**4,
                possible_off_by_d_f_o_c={','.join(map(str,k)):sorted(v)
                    for k,v in sorted(totals.items())})

def many(n,s):
    table={}
    cnt=0
    sets=range(2**n)
    for family in itertools.product(sets,repeat=s):
        sizes=tuple(b.bit_count() for b in family)
        common=(1<<n)-1
        for subset in family:
            common &= subset
        table[sizes]=min(table.get(sizes,n),common.bit_count())
        cnt+=1
    assert len(table)==(n+1)**s
    for sizes,actual in table.items():
        assert actual==max(0,sum(sizes)-(s-1)*n)
    return dict(families=cnt,size_tuples=len(table))

if __name__=='__main__':
    example=named_cases()
    tested={n:partial(n) for n in range(1,6)}
    joint={n:{s:many(n,s) for s in range(1,5)} for n in range(1,6)}
    print(json.dumps(dict(examples=example,partial=tested,common=joint),
                     sort_keys=True,indent=2))

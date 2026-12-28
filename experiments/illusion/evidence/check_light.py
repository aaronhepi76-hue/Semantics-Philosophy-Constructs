"""Independent check in exponents, followed by the simultaneous third-channel control."""
from pathlib import Path
import json
from itertools import product
if not __debug__:
    raise SystemExit('Leave assertions enabled.')
records = Path(__file__).resolve().parent / 'records'
d = json.loads((records / 'lighting.json').read_bytes())
lev = (1,2,4)
def exp(v):
    assert v in (1,2,4,8,16)
    return v.bit_length()-1
rows = d['trials']
assert sorted(tuple(t['triple']) for t in rows) == list(product(lev, repeat=3))
totals = {k: dict.fromkeys(('correct','higher','lower','multiple','empty'),0)
          for k in ('independent','equal','endpoint')}
for t in rows:
    a,b,c = map(exp, t['triple'])
    z,h = map(exp, t['readings'])
    assert z == a+b and h == c
    m = z-h
    assert t['compelled_error'] == (0 <= m <= 2 and b != c)
    poss = dict(independent=list(range(max(0,z-2),min(2,z)+1)),
                equal=[m] if 0 <= m <= 2 else [],
                endpoint=[max(0,min(2,m))])
    for k,p in poss.items():
        reg = t['acts'][k]
        assert reg['candidates'] == [lev[i] for i in p]
        assert reg['marks'] == [int(p == [j]) for j in range(3)]
        outcome = ('empty' if not p else 'multiple' if len(p)>1 else
                   'correct' if p[0]==a else 'higher' if p[0]>a else 'lower')
        totals[k][outcome] += 1
assert d['counts'] == totals
assert len(d['family']) == 8 and d['predictions'] == d['family'][2]
for n,g in enumerate(d['family'],1):
    up = (n-1)*n*(2*n-1)//6
    assert g == dict(levels=n, triples=n**3, equal=n*n, unique_pairs=n*(2*n-1),
                     forced_higher=up, forced_lower=up, free_split=n**3-n*n-2*up,
                     minimum_wrong_if_always_definite=n*(n-1)**2)
f = d['follow_up']
assert f['free_pairs'] == [[2,4],[8,1]]
assert sorted(tuple(p['free_answers']) for p in f['policies']) == list(product((1,2),(2,4)))
fails = {}
for p in f['policies']:
    u,v = p['free_answers']
    wrong = []
    for t in rows:
        x,y = t['readings']
        z = exp(x)-exp(y)
        value = {(2,4):u,(8,1):v}.get((x,y),lev[max(0,min(2,z))])
        if value != t['triple'][0]:
            wrong.append(tuple(t['triple']))
    assert len(wrong)==12 and sorted(wrong)==sorted(map(tuple,p['wrong_triples']))
    fails[u,v] = set(wrong)
assert len(set.intersection(*fails.values())) == 10
assert sorted(fails[1,4] ^ fails[2,2]) == sorted(map(tuple,f['opposite_disagreements']))
assert len(f['opposite_disagreements']) == 4
print(len(rows), totals, len(d['family']), len(fails))

extra = json.loads((records / 'extra.json').read_bytes())
for (scene, original, other, restored), row in zip(extra['trials'], rows, strict=True):
    s, local, ref = scene
    assert scene == row['triple']
    assert original == restored
    assert original['input'] == [s*local, ref, local]
    assert original['marks'] == [int(k == s) for k in lev]
    assert other['input'] == [s*local, ref, ref]
    assert other['marks'] == row['acts']['equal']['marks']
assert [r['binary_outcomes'] for r in extra['binary']] == [list(a) for a in product((0,1), repeat=3)]
assert all(o['indices_together'] for o in extra['binary'])
print("Checked all 27 extra readings, restorations and binary alternatives.")

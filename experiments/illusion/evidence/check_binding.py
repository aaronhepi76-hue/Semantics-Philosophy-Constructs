"""Check new expressions against old controls. The original procedure is not imported."""
from collections import Counter
import gzip
from hashlib import sha256
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Assertions required")
base = Path(__file__).resolve().parent
public = Path(sys.argv[1]) if len(sys.argv)>1 else base.parents[1] / "connected/evidence/records"
new = base
def module(name):
    src = new / f'{name}.py'
    print(src.name, sha256(src.read_bytes()).hexdigest())
    spec = spec_from_file_location(name, src)
    obj = module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj
def load(part):
    with gzip.open(public / f'24-{part}.jsonl.gz', 'rt') as f:
        return [json.loads(x) for x in f]
def fixed(entry):
    form, after = entry
    singletons = form['acts']['fixed']
    assert len(singletons) == 16 and all(len(x) == 1 for x in singletons)
    return tuple(x[0] for x in singletons), after['outlets']['fixed']

older = {}
raw = json.loads((public / '24-supply.json').read_text())['raw']
for (calibration, i, j), formed, result in zip(*map(load, ['conditions','formed','after']), strict=True):
    assert formed['known'] in (raw, raw[::-1])
    key = (tuple(''.join(map(str,pair)) for pair in calibration), formed['known'] != raw, i, j)
    assert key not in older
    older[key] = formed, result
assert len(older) == 768

binding = module('binding')
audit_old = module('audit_old')
entries = list(binding.stage())
required = set(product(('keep','fresh','copy'), ('none','before','after','restore'))) | {('copy','private')}
changed = {('keep','before'), ('fresh','before'), ('copy','before'), ('fresh','after'), ('copy','private')}
seen = set()
counts = Counter()
digest = sha256()
for table,rev,i,j,order,received,groups in entries:
    key = (table,rev,i,j,order)
    assert key not in seen
    seen.add(key)
    assert set(groups) == required
    base_table = table if order == 'AB' else tuple(pair[::-1] for pair in table)
    assert order in ('AB','BA')
    old = older[base_table,rev,i,j]
    assert tuple(col for col,value in received) == ((0,1) if order=='AB' else (1,0))
    assert [int(value) for col,value in received] == old[0]['report']
    # Among two pieces compatible with the first reading, the old first-only
    # branch that differs from the old fixed branch has the second bit flipped.
    members = old[0]['members']
    assert len(members['first']) == 2 and len(members['fixed']) == 1
    other, = set(members['first']) - set(members['fixed'])
    k = next(n for n in range(4) if older[base_table,rev,n,n][0]['members']['fixed'] == [other])
    alternate = older[base_table,rev,k,k]
    for route,words in groups.items():
        reference = alternate if route in changed else old
        correct_words, correct_replies = fixed(reference)
        assert words == correct_words, (key,route)
        piece,replies = binding.evaluate(words)
        assert [piece] == reference[0]['members']['fixed']
        assert replies == correct_replies
        counts['all'] += len(words)
        if route == ('keep','none'):
            counts[order] += len(words)
        if route[1] == 'none':
            counts[order+' across designs'] += len(words)
    record = (table,rev,i,j,order,received,list(groups.items()))
    digest.update((json.dumps(record,separators=(',',':'))+'\n').encode())
assert seen == {key + (ab,) for key in older for ab in ('AB','BA')}
assert digest.hexdigest() == json.loads((new / 'records/binding.json').read_text())['staged_sha256']
print('Matched words and corresponding replies',dict(counts))
for label, output in [('binding',binding.experiment()),('audit',audit_old.audit(public))]:
    saved = (new / f'records/{label}.json').read_bytes()
    assert (json.dumps(output,sort_keys=True,indent=2)+'\n').encode() == saved
    print(label, 'regenerated summary matched exactly', sha256(saved).hexdigest())

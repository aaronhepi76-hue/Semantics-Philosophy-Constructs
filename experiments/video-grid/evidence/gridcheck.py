"""Fast, offline checks. Full enumeration is a separate procedure."""
from pathlib import Path
import sys, hashlib, json
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import notebook, NAME, HERE
from account import END
from coord import ref_samples, ref_prefix, ref_ordered, ref_triple, ref_events

source, nb = notebook()
assert source == (HERE/(NAME+'.py')).read_text()
assert nb == json.loads((HERE/(NAME+'.ipynb')).read_text())
assert len(nb["cells"])==1 and not nb["cells"][0]["outputs"]
assert not any("standalone" in s for s in nb["cells"][0]["source"])
fixture = json.loads((HERE/'fixture.json').read_text())
tot = fixture['total']
assert len(fixture['pieces']) == len(set(fixture['pieces'])) == END
for tag in fixture['pieces']:
    assert len(bytes.fromhex(tag)) == 32
hist = {int(k):v for k,v in tot['sizes'].items()}
assert sum(hist.values()) == tot['repeated_classes']
assert sum(k*v for k,v in hist.items()) == tot['prefixes_in_repeated_classes']
assert tot['prefixes_in_repeated_classes']+tot['singleton_classes']==tot['legal_prefixes']
assert tot['repeated_classes']*65536 == tot['class_and_last_image_positions']
assert tot['prefix_positions'] == 65536*tot['middle_images']
assert max(hist)==tot['largest']
from account import FIELDS
first = {}
for i, name in enumerate(FIELDS):
    b, index, y, xs = tot['first'][name]
    m = 4*b+3
    assert xs == sorted(set(xs)) and len(xs)>1
    sigs = {ref_prefix(x,m) for x in xs}
    assert len(sigs)==1 and (0,0,0) not in sigs
    assert ref_events(xs,m,y) & (1 << i)
    first[name] = {'M':f'{m:04x}', 'Y':f'{y:04x}',
                   'starts':{f'{x:04x}':ref_ordered(x,m,y) for x in xs}}
assert first["joint_only"]["starts"] == {"02af": ((2,3),(3,3),(5,5)),
                                        "08af": ((2,5),(3,3),(5,5))}
print(json.dumps(dict(cell_sha256=hashlib.sha256(source.encode()).hexdigest(),
                      middle_images=tot['middle_images'], legal_prefixes=tot['legal_prefixes'],
                      events=tot["events"], first=first),indent=2,sort_keys=True))

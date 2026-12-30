"""Check the standard-library claims, record accounting and one-cell assembly."""
import hashlib
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from build import notebook, NAME
from copies import details
from reference import reference


def load(name):
    return json.loads((here/(name+".json")).read_bytes())


source, nb = notebook()
assert nb == json.loads((here/(NAME+".ipynb")).read_bytes())
assert source == (here/(NAME+".py")).read_text() == ''.join(nb['cells'][0]['source'])
assert len(nb['cells'])==1
for k,group,seed,expected in load('fixture'):
    if k in (512, (1<<32)-1, 1<<32, (1<<64)-1):
        assert reference(k,*group,seed) == expected
for table in (50323,53624):
    example = details(table,True)
    assert (example['reunion'],example['first'],example['acts'])==(6,7,'recurring')
    assert example['reference_period']==example['disturbed_period']==9
numbers = load("copies")
for trial, correct in (("once",(28362,2652,1820,92,2)), ("permanent",(12988,1130,474,88,0))):
    row = numbers[trial]
    r,p = row['reunion'],row['post']
    assert (sum(v for k,v in r.items() if not k.startswith('none_')), sum(p.values()),
            sum(v for k,v in p.items() if k.endswith('_recurring')),
            sum(v for k,v in p.items() if k.startswith('strict_')),
            sum(v for k,v in p.items() if k.startswith('strict_') and k.endswith('_recurring')))==correct
for name,first in [('discovery',0), ('reserved',256)]:
    panel = load(name)
    assert panel["first"]==first and panel["end_exclusive"]==first+256
    assert len(panel['groups'])==40 and panel['highlights']['cases']==10240
    for row in panel['groups']:
        assert sum(row['founding'])==row['highlights'][0]==256
        for m,mode in enumerate(row['patterns']):
            for j,pat in enumerate(mode):
                assert len(pat)==16 and sum(pat)==256
                split = sum(v for b,v in enumerate(pat) if b & 1 != b >> 3)
                assert row['observations'][m][j][:2]==[split,pat[6]+pat[9]]
                assert split==sum(v for b,v in enumerate(row['conditions'][j]) if b & 1<<m)
        if row["group"]==[8,2,0]:
            assert row['copies'][1]['splits'][-1] == (
                [235,2,19,0] if first==0 else [223,5,26,2])
r, independent = load('fresh'), load('paired')
assert hashlib.sha256(json.dumps(r['words'],separators=(',',':')).encode()).hexdigest()==independent['words_sha256']
for mode,src in (('normal','usual'),('rotated','rotated')):
    t = r['matched'][mode]['64']
    assert [t[k] for k in ['neither','repeated_only','trial_only','both']]==independent[src]['matched']
    assert [x['k'] for x in r['qualifying'][mode]]==independent[src]['following_merger']
case = r['qualifying']['rotated'][0]
assert case['k']==309 and case['repeated_merger']==9
assert case['trial']['acts_64']==[0,1] and case['trial']['exchanged_64']==[1,0]
assert case['trial']['local_start_64']==[[3,0,0],[3,0,0]]
assert all(r['predictions'].values())
print("Verified notebook assembly, key paths, controls, frequencies and paired records.")

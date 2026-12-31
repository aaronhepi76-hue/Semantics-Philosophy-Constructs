"""Read sealed results only. No experimental apparatus is imported or run."""
from collections import Counter
import csv
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parents[2]
src=root/'experiments/after-use/evidence'
old=json.loads((src/'first.json').read_bytes())
assert len(old)==8
assert all(len(r['first'])==2 and all(a['deposits']==[1] for a in r['first']) for r in old.values())


def rows(name):
    with (src/name).open(newline='') as f:
        return list(csv.DictReader(f))


cycles=rows('cycles.csv')
def indexed(rule):
    result={}
    for r in cycles:
        if r['rule']!=rule:
            continue
        key=tuple(r[k] for k in ('prefix','changed_pulse','memory','sequence','cycle'))
        assert key not in result
        result[key]=r
    return result


copied=indexed('copy')
kept=indexed('keep')
assert len(copied)==384 and copied.keys()==kept.keys()
routes=Counter()
for k,r in copied.items():
    t=kept[k]
    assert all(r[f]==t[f] for f in ('added','instant','received','sent','admitted4','admitted5'))
    for slot in ('1','2'):
        assert r['deposit'+slot]==t['deposit'+slot]=='1'
        assert t['passed'+slot]=='L'
        assert old[r['prefix']]['first'][int(slot)-1]['deposits']==[1]
    routes[r['passed1']+r['passed2']]+=1
assert routes=={'LL':176,'-L':104,'L-':104}
changes=Counter()
paths={k[:-1] for k in copied}
for path in paths:
    seq=sorted((int(k[-1]),r['passed1']+r['passed2']) for k,r in copied.items() if k[:-1]==path)
    assert seq[0]==(0,'LL')
    for (i,p),(j,q) in zip(seq,seq[1:]):
        assert j==i+1
        changes[p+' to '+q]+=1
assert len(paths)==96
assert changes=={'LL to LL':48,'LL to -L':24,'LL to L-':24,
                 '-L to -L':80,'L- to L-':80,'-L to LL':16,'L- to LL':16}
edits=rows('edits.csv')
keyed={r['step']:(r['passed1'],r['deposit1']) for r in edits if r['series']=='changed dormant input copy'}
assert list(keyed.values())==[('-','1')]*5+[('L','0'),('L','1')]
before={r['step']:r['deposit1'] for r in edits if r['series']=='before'}
assert before['initial']=='1' and before['change arrival']==before['change L']=='0'
print(json.dumps(dict(initial_records=len(old),ordinary_pairs=len(copied),routes=routes,steps=changes,edit=keyed),indent=2))

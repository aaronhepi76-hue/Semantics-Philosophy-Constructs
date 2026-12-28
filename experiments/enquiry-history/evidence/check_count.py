"""Later check of section 4a. Reads only the already recorded possibilities.
This is the interpreter's calculation. There is no new trial of a recipient.
"""
from pathlib import Path
from itertools import product
import json
if not __debug__:raise RuntimeError('Keep assertions enabled')
source=json.loads((Path(__file__).resolve().parent/'together.json').read_text())
words=['00','01','10','11']
for members in ('PM','PY'):
    trials=[t for t in source['tests'] if t['contacts']==members and t['place_can_change']]
    def outcomes(kind,together):
        case,=[t for t in trials if t['signal']==kind and t['same_trial']==together]
        return {''.join(a):b for a,b in case['by_response']}
    one=outcomes('second',True)
    apart=outcomes('second',False)
    assert set(one)==set(words[:3]) and set(apart)==set(words)
    assert all(set(v)<=set(apart[k]) for k,v in one.items())
    assert apart['11']==[members]
    assert {int('1' in s) for s in one}=={int('1' in s) for s in apart}=={0,1}
    assert set(outcomes('joined',True))==set(outcomes('joined',False))=={'0','1'}
    assert all(len(v)==1 for v in one.values())
    # Can each retained value decide whether a single trial was possible?
    # Can each retained value on a single trial also recover the old pair?
    def enough(response):
        for a,b in product(words,repeat=2):
            if response[a]!=response[b]:continue
            if (a in one)!=(b in one):return False
            if a in one and one[a]!=one[b]:return False
        return True
    for length in (1,2,3,4):
        successful=[p for p in product(range(length),repeat=4) if enough(dict(zip(words,p)))]
        assert bool(successful)==(length>=3)
    assert enough({s:s.count('1') for s in words})
    print(members,'requires three distinguishable retained responses for these two uses. A count suffices.')

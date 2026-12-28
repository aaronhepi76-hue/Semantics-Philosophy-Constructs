"""Plan 21. Keep earlier readings in the comparison. Later additions
are registered separately. Test all 94 unresolved cases of 15."""
from record import DATA,record
from boundaries import Raw,make,truth
from collections import Counter
from stretches import interact
from still_possible import Still
import gzip,json


def candidates():
    with gzip.open(DATA/'15-tables.jsonl.gz') as stream:
        for i,line in enumerate(stream):
            x,y,leaf,error,signed,limits,sizes,choices,hits=json.loads(line)
            if sizes[-1]==1:continue
            source=Raw({'q':(2,tuple(x)),'r':(2,tuple(y))},error)
            word=tuple('qr')+tuple(leaf)
            shape=make(source,word)
            assert ''.join('1' if u[-1] else '0' for u in shape.trials)==hits
            assert shape.choices==tuple((tuple(a),tuple(b)) for a,b in choices)
            yield i,shape,source


def run(save=False):
    rows=[]
    totals=Counter()
    for i,r,z in candidates():
        actual=truth(r,z)[0]
        later=Still(r)
        interact(later.activity(),z)
        for length in (4,5):
            if len(later.alternatives)>1:
                interact(later.further(length),z)
        assert later.bad==z.error
        assert all(actual in opts for name,k,j,opts in later.states)
        step=next((name for name,k,j,opts in later.states if len(opts)==1),'open')
        totals[step]+=1
        rows.append((i,actual,z.rules,z.error,step,later.packet()))
    assert len(rows)==94
    record('16-wider.jsonl.gz',rows,save=save)
    record('16-counts.json',dict(totals),save=save)
    return totals

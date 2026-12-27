"""An investigator's comparison of the original shared first pair and
the extension. No procedure is given these tables as observations."""
import itertools,sys
from pathlib import Path
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from role import allowed
from early import compare,sense
from returns import sha,dump
plan=sha('Before-restoring-the-first-pair.txt')
assert plan=='0a5fc7973bcb0fd80f693afa9e0fab36d30192fe6548ab897b9176019285aa0d'
word=(0,0,1)
def candidates(fixed):
    for x,y in itertools.product(allowed(),repeat=2):
        if fixed and set(x[:2])!=set(y[:2]):continue
        yield x,y
def report(order,k):
    return sense(order,word,k),int(order[0]==k),int(k in order[:2])
def examine(fixed,delivered,require=False):
    possibilities=[]
    for orders in candidates(fixed):
        # Name the trial of A locally 0. Even two distinct trials can
        # have the same order. Other reports may repeat a place.
        for ids in itertools.product(range(2),repeat=len(delivered)-1):
            pos=dict(zip(delivered,(0,)+ids))
            if require and pos.get('F')!=pos['C']:continue
            fits={'A':lambda k:sense(k,word,'M')[1]==0,
                  'C':lambda k:sense(k,word,'P')[1]==0,
                  'B':lambda k:sense(k,word,'M')[1]==1,
                  'F':lambda k:k[0]=='P'}
            if not all(fits[z](orders[t]) for z,t in pos.items()):continue
            go=len(compare(orders[pos['C']],word))>=2
            possibilities.append(dict(orders=orders,mapping=pos,continued=go))
    def decide(fn):
        v={fn(r) for r in possibilities}
        return 'inconsistent' if not v else 'open' if len(v)>1 else 'yes' if True in v else 'no'
    q={x+y:decide(lambda r:r['mapping'][x]==r['mapping'][y]) for x,y in itertools.combinations(delivered,2)}
    return dict(fixed=fixed,delivered=delivered,attach=require,possible=possibilities,
                questions=q,continued=decide(lambda r:r['continued']))
def all_reports(fixed):
    sheets=defaultdict(list)
    for orders in candidates(fixed):
        for match in [0,1]:
            slots=((match,'M'),(1-match,'M'),(0,'P'),(1,'P'))
            v=tuple(report(orders[t],k) for t,k in slots)
            if v[0][0][1] or v[2][0][1]:continue
            sheets[v].append((orders,slots,match==0))
    out=[]
    for e,choices in sheets.items():
        values={x[-1] for x in choices}
        if fixed:assert values!={True}
        out.append(dict(received=e,ways=choices,answer=sorted(values)))
    return out
def main():
    rows=[]
    for fixed in (True,False):
        for s,b in [('AC',False),('ACB',False),('ACBF',True),('ACBF',False)]:
            rows.append(examine(fixed,s,b))
    assert [x['questions']['AC'] for x in rows]==['open','no','inconsistent','no','open','open','yes','open']
    assert rows[1]['questions']['CB']==rows[1]['continued']=='yes'
    assert rows[3]['questions']['CF']=='no'
    assert rows[6]['continued']=='no'
    tables=[all_reports(k) for k in (True,False)]
    assert any(x['answer']==[True] for x in tables[1])
    print(dump(dict(plan=plan,rows=rows,shared=tables[0],variable=tables[1])))
if __name__=='__main__':main()

"""Offline example. Only Python's standard library and the frozen worker are needed."""
from pathlib import Path
import sys,gzip,json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'composite'))
from candidate import Ada

def source():
    with gzip.open(ROOT/'results/cross-replay.jsonl.gz','rt') as f:
        return next(x for x in map(json.loads,f) if x['family']=='common' and x['index']==640)

def replay(item,variant):
    # This is the examiner's intervention. No examiner argument enters the worker.
    w=item['device']
    a=Ada(w['public'],'derive')
    out=[]
    for j,p in enumerate(w['pages']):
        a.start(p['focus'],p['bare'])
        steps=[]
        while True:
            n=len(steps)
            a.mute=frozenset()
            if variant=='without-condition' and j>=6:
                a.mute=frozenset((ax,x,y,g,b) for (ax,x,y),relations in a.links.items()
                                 for g,b in relations if ax==1 and g==18)
            if variant=='no-earlier-link' and j<2:
                a.mute=frozenset([(1,0,2,-1,-1)])
            act=a.act()
            steps.append([act])
            k=act['ask']
            if k is None:break
            y=p['wire'][k]
            assert y in (0,1)
            if (j,n)==(2,2):
                assert k==2 and y==0
                if variant=='no-reply':y=None
                if variant=='conform':y=1
            steps[-1].append(y)
            a.hear(y)
        out.append([[p['focus'],p['bare']],steps])
    rec=json.loads(json.dumps([w['public'],out]))
    if variant=='base':assert rec==item['record']
    for j,(o,steps) in enumerate(rec[1]):
        path=[s[0]['ask'] for s in steps[:-1]]
        assert [o,path,steps[-1][0]['forecast']]==item['trace']['paths'][variant][j]
    return rec

def fixed(item,where,omit=None):
    # Clamp the rest of an observed past, including the actions previously chosen.
    pub,series=item['record']
    a=Ada(pub,'derive')
    for page,(op,events) in enumerate(series):
        a.start(*op)
        for n,step in enumerate(events):
            if (page,n)==where:return a
            if len(step)==1:
                a.target=None
                break
            k=step[0]['ask']
            a.tried|=1<<k
            if (page,n)!=omit:a.put(k,step[1])
    raise ValueError(where)

def cut(a,terms):
    a.mute=frozenset(terms)
    act=a.consider()
    a.mute=frozenset()
    return [act['ask'],act['forecast']]

def extra(item):
    known=item['record']
    for n in range(7):
        a=fixed(item,(2,n))
        assert ((18,1) in a.links.get((1,1,5),()))==(n==6)
    tests=[]
    for page in range(6):
        for pos,(e,y) in enumerate(known[1][page][1][:-1]):
            state=fixed(item,(6,0),(page,pos))
            tests.append([page+1,e['ask'],y,state.consider()['ask']])
    assert len(tests)==36
    assert [(j,k) for j,k,y,q in tests if q!=0]==[(3,0),(3,2),(4,0),(4,2)]
    at7=fixed(item,(6,0))
    assert at7.consider()['why']==[('condition',1,5,18,1)]
    all_terms=[(ax,x,y,g,b) for (ax,x,y),rules in at7.links.items() for g,b in rules]
    changed=[term for term in all_terms if cut(at7,[term])[0]!=0]
    assert changed==[(1,1,5,18,1)]
    a=fixed(item,(7,3))
    rules=[(1,1,5,18,1),(1,1,5,57,1)]
    acts=[cut(a,t) for t in ([],[rules[0]],[rules[1]],rules)]
    assert acts==[[3,None],[3,None],[3,None],[3,1]]
    w=item['device']
    def execute(z,n):
        if n==0:return z
        prefix,op=divmod(n-1,3)
        return w['table'][op][execute(z,prefix)]
    col=[[execute(i,k)%2^w['lamp_swap'] for i in range(16)] for k in w['positions']+[0]]
    assert col[0]==col[9] and col[2]==col[4]==col[7]
    assert [i for i in range(16) if col[0][i]!=col[2][i]]==[13,14]
    assert [i for i in range(16) if col[1][i]!=col[5][i]]==[13,14]
    assert all(col[int(k)]==v for k,v in item['trace']['checks'][0]['columns'].items())
    return dict(omit_one=tests,terms_checked=len(all_terms),changed_terms=changed,eighth=acts,columns=col)

def main():
    item=source()
    out=extra(item)
    out['paths']={}
    for name in ('base','no-reply','conform','without-condition','no-earlier-link'):
        r=replay(item,name)
        out['paths'][name]=[[[z[0]['ask'] for z in steps[:-1]],steps[-1][0]['forecast']] for _,steps in r[1]]
    if sys.argv[1:]==['--json']:
        print(json.dumps(out,indent=2))
        return
    print('Case 640. Settings P=0, Q=2, R=1, S=5. Pieces are numbered from 1.')
    print('Piece 1. Q was sought as a substitute for P.')
    print('Piece 3. Q was expected to give 1 and returned 0.')
    print('The relation for R and S appeared after the sixth reply of piece 3.')
    print('Piece 7. R stayed hidden. Changes to earlier evidence and to the worker follow.')
    for name,arr in out['paths'].items():
        q,f=arr[6]
        print(' ',name.ljust(21),*q,'  forecast',f)
    print('Single earlier omissions that changed the first choice on piece 7')
    print(' ',[(j,k) for j,k,y,q in out['omit_one'] if q!=0],'(piece, setting), out of 36.')
    print('Single disabled terms that changed the first request on piece 7')
    print(' ',out['changed_terms'],'out of',out['terms_checked'])
    print('Piece 8, after three replies. P and Q both read 1. R reads 0. S is withheld.')
    print('Forecasts with both rules, either rule alone, and both rules suppressed')
    print(' ',[q[1] for q in out['eighth']], 'where None means open.')
    print('Every comparison to the saved trace passed.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not disable assertions')
    main()

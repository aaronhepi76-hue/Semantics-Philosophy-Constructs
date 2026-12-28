"""Reopen one earlier recipient. Counterfactual edits are external to the worker."""
from pathlib import Path
from hashlib import sha256
import gzip,itertools,json,subprocess,sys
from copy import deepcopy
here=Path(__file__).resolve().parent
old=here/'earlier/replay'
sys.path[:0]=[str(old),str(old.parent)]
from selected import checked
for name in ('candidate', 'alternative'):
    checked('replay/'+name+'.py')
import candidate as original
from candidate import Ada
import alternative
if not __debug__:raise RuntimeError('Keep assertions enabled')
design=sha256((here/'Before-either-reply.txt').read_bytes()).hexdigest()
assert design=='ce46e343bd980eb594c5fb895e11df03775a02823f5edc2752ddfd917aa33a12'
originals=[json.loads(line) for line in gzip.decompress(checked('replay/cross-replay.jsonl.gz')).splitlines()]
def clean(x):
    return json.loads(json.dumps(x))
def diff(a,b):
    return sorted(k for k in set(vars(a))|set(vars(b)) if vars(a).get(k)!=vars(b).get(k))
def table(a):
    rows=[[a.read(0,j,k) for k in range(10)] for j in range(a.r+1)]
    assert all(a.read(1,k,j)==v for j,row in enumerate(rows) for k,v in enumerate(row))
    return rows
def snap(a):
    return dict(rows=table(a),target=a.target,waiting=a.pend,
                tried=[i for i in range(9) if a.tried>>i&1],pages=a.pages)
def pipe(messages):
    packet=''.join(json.dumps(m)+'\n' for m in messages)
    output=subprocess.check_output([sys.executable,'-ISB',str(old/'candidate.py'),'derive'],
               cwd=here,input=packet,text=True)
    return [json.loads(line) for line in output.splitlines()]
public=[170,170,170]+[0]*6+[170]
A,B,R=0,1,2
def fresh():
    a=Ada(public,'derive')
    a.start(R,1)
    return a
def act(a,change='ordinary'):
    old_mute=a.mute
    if change=='without_A':a.mute=frozenset({(1,A,R,-1,-1)})
    if change=='without_B':a.mute=frozenset({(1,B,R,-1,-1)})
    if change=='no_prediction':
        method=a.borrow
        a.borrow=lambda k: method(k) if k==a.target else ([],[])
    try:s=a.act()
    finally:
        a.mute=old_mute
        if change=='no_prediction':del a.borrow
    return s
def until_first():
    states=[];report=[]
    for op in ('ordinary','without_A','without_B','no_prediction'):
        a=fresh()
        s=act(a,op)
        first=snap(a)
        stopped=False
        try:a.consider()
        except ValueError:stopped=True
        assert stopped
        states.append(a)
        report.append(dict(operation=op,work=s,after_request=first,can_make_next_request=False,
                           changes_from_first=diff(states[0],a)))
    return states,report
def play(initial,values):
    a=deepcopy(initial)
    steps=[]
    for v in values:
        if a.pend is None:break
        k=a.pend
        a.hear(v)
        before=snap(a)
        s=a.act()
        steps.append(dict(setting=k,reply=v,before_next=before,work=s))
    return a,steps
def track():
    states,first=until_first()
    left,right=states[:2]
    assert first[0]['work']['ask']==A and first[1]['work']['ask']==B
    assert not diff(left,states[2]) and not diff(left,states[3])
    assert first[3]['work']['predict'] is None and first[0]['work']['predict']==1
    after=[deepcopy(x) for x in (left,right)]
    for a in after:a.hear(None)
    changed=diff(*after)
    probes=[]
    for i,a in enumerate(after):
        cross=deepcopy(a)
        cross.tried=after[1-i].tried
        assert not diff(cross,after[1-i])
        probes.append(dict(before=snap(a),ordinary=a.consider(),exchanged=cross.consider()))
    runs=[]
    for vals in itertools.product([None,0,1],repeat=2):
        sides=[play(s,vals) for s in states]
        x,y=sides[:2]
        assert all(not diff(o[0],x[0]) and o[1]==x[1] for o in sides[2:])
        assert pipe([public,[R,1],*vals])==clean([None,first[0]['work']]+[j['work'] for j in x[1]])
        runs.append(dict(values=vals,first_A=x[1],first_B=y[1],end_difference=diff(x[0],y[0])))
    address=[]
    for av,bv in itertools.product([None,0,1],repeat=2):
        x=play(left,[av,bv]);y=play(right,[bv,av])
        assert not diff(x[0],y[0])
        address.append(dict(A=av,B=bv,forecast=x[1][-1]['work']['forecast'],
                        same_end=True,after=snap(x[0])))
    return dict(public=public,opening=[R,1],first=first,following_no_value=probes,
                remaining_difference=changed,equal_sequence=runs,same_assigned=address)

def older_cases():
    data=[]
    for ci,c in enumerate(originals):
        p,pages=c['record']
        a=Ada(p,'derive')
        for j,(opening,actions) in enumerate(pages):
            a.start(*opening)
            for u,item in enumerate(actions):
                b=deepcopy(a)
                s=a.act()
                assert clean(s)==item[0]
                if len(item)==1:continue
                if any(t[0]=='divide' for t in s['why']):
                    b.agenda=lambda ready,wait:Ada.agenda(b,[],wait)
                    different=b.act()
                    del b.agenda
                    data.append(dict(record=ci,instance=c['index'],piece=j+1,reading=u+1,
                        ordinary=s,without_division=different,changed_state=diff(a,b)))
                a.hear(item[1])
    return data
if __name__=='__main__':
    print(json.dumps(dict(plan=design,test=track(),earlier=older_cases()),indent=1,sort_keys=True))

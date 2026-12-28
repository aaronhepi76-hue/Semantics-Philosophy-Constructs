"""Plan 15. Different preparations behind the same opening."""
from itertools import product
from collections import Counter,deque
from copy import deepcopy
from record import record
from displays import arrive,Instrument,use
from continuations import After,follow
from reaching import engage

TWO=(0,1)


class Device:
    def __init__(self,paint,links):
        self.paint=paint
        self.links=links

    def __call__(self,act):
        self.at=0 if act is None else self.links[self.at][act]
        return self.paint[self.at]


def reading(z,acts,front,back):
    r=After(acts,front,back)
    engage(r,z)
    return r


def test(packet,device,word):
    actual=[device(None)]
    actual.extend(device(w) for w in word)
    trajectory=follow(packet,word)
    assert tuple(v for k,v in trajectory)==tuple(actual)
    return word,trajectory,actual


def recovered(save):
    controls=use(arrive(),'latch')
    xyz=controls.acts
    r=reading(Instrument('latch'),xyz,3,1)
    assert r.form(0)[0]=='incompatible'
    ok,table=r.form()
    assert ok=='formed' and len(table['table'])==8
    record('11-switch-traces.jsonl.gz',r.trials,save=save)
    def new():return Device((0,0,1),((1,0),(1,2),(0,2)))
    short=reading(new(),TWO,2,1)
    assert short.form(0)[0]=='incompatible'
    state,formed=short.form()
    assert state=='formed' and len(formed['table'])==3
    test_conflict=deepcopy(short)
    test_conflict.accept((),1)
    absent=deepcopy(short)
    del absent.effects[()]
    assert test_conflict.form()[0]=='inconsistent' and absent.form()[0]=='missing'
    cut=reading(new(),TWO,0,1)
    assert cut.form()[0]=='unreached'
    # An exchange on a fresh working copy. A 0 at the opening now
    # leaves the same preparation as a 1 would have left.
    changed=deepcopy(formed)
    changed['table'][0][1][0]=formed['table'][0][1][1]
    again=deepcopy(changed)
    again['table'][0][1][0]=formed['table'][0][1][0]
    assert again==formed
    words=((0,1,1,1,1,1),(1,1,1,1,1,1),(1,0,1,0,1,1))
    written=[(w,*(follow(p,w) for p in (formed,changed,again))) for w in words]
    assert written[0][1][-1][1]!=written[0][2][-1][1]
    assert written[1][1]==written[1][2]
    assert all(a==c for w,a,b,c in written)
    record('11-made.json',dict(a=table,b=formed,trials=short.trials,
         absent=absent.form(),collision=test_conflict.form(),incomplete=cut.form(),
         shallow_a=r.form(0),shallow_b=short.form(0),cut=changed,restored=again,
         future=written),save=save)
    later=[test(formed,new(),w) for w in words]
    longer=[test(table,Instrument('latch'),(xyz[5],xyz[3])+w)
            for w in product(xyz,repeat=4)]
    record('11-used.json',later,save=save)
    record('11-switch-used.jsonl.gz',longer,save=save)
    return len(table['table']),len(formed['table'])


def exact(colors,ways,actual):
    # An external product walk tests equality for every sequence length.
    # The true finite states are used only here and by the outside device.
    frontier=deque([(0,0)])
    checked=set()
    while frontier:
        i,j=frontier.popleft()
        if (i,j) in checked:continue
        checked.add((i,j))
        assert colors[i]==actual[j][0]
        frontier.extend(zip(ways[i],actual[j][1],strict=True))
    seen={i for i,j in checked}
    different={(i,j) for i in seen for j in seen if colors[i]!=colors[j]}
    while True:
        extra={(i,j) for i in seen for j in seen if any((a,b) in different
                for a,b in zip(ways[i],ways[j],strict=True))}
        if not extra-different:break
        different.update(extra)
    assert all(((i,k) in different)==(j!=l) for i,j in checked for k,l in checked)
    return tuple(sorted(checked))


def sweep(save):
    made=[]
    by={}
    for n in (1,2,3):
        for colors in product(TWO,repeat=n):
            for ways in product(tuple(product(range(n),repeat=2)),repeat=n):
                r=reading(Device(colors,ways),TWO,n-1,n-1)
                status,packet=r.form()
                assert status=='formed'
                made.append((colors,ways,packet['table']))
    record('11-constructed.jsonl.gz',made,save=save)
    tested=[]
    for colors,ways,table in made:
        m=exact(colors,ways,table)
        n=len(colors)
        w=(1,0,1,0,0,0,1,1)
        used=test({'acts':TWO,'table':table},Device(colors,ways),w)
        by.setdefault(n,Counter())[len(table)]+=1
        tested.append((m,used))
    record('11-all.jsonl.gz',tested,save=save)
    record('11-counts.json',by,save=save)
    return by


def later(save):
    rows=[]
    for k in range(1,10):
        # A mark is exposed after k consecutive 0 acts followed by 1.
        paint=(0,)*(k+1)+(1,)
        way=tuple((min(i+1,k),int(i==k)*(k+1)) for i in range(k+1))+((0,0),)
        a=Device(paint,way)
        b=Device((0,),((0,0),))
        p=reading(a,TWO,0,k-1)
        q=reading(b,TWO,0,k-1)
        assert p.trials==q.trials
        assert p.form()==q.form()
        w=(0,)*k+(1,)
        def direct(z):
            return [z(None)]+[z(act) for act in w]
        assert direct(a)[-1]==1 and direct(b)[-1]==0
        rows.append((k,len(p.trials),p.form(),w,direct(a),direct(b)))
    record('11-delayed.json',rows,save=save)


def spent(save):
    group=range(3)
    rows=[]
    for length in (1,2):
        for policy in product(group,repeat=1 if length==1 else 3):
            branch=[]
            for pos in group:
                move=policy[0]
                first=int(move==pos)
                branch.append((first,) if length==1 else (first,int(policy[1+first]==pos)))
            distinct=len(set(branch))==3
            rows.append((length,policy,branch,distinct))
    assert not any(e for n,p,b,e in rows if n==1)
    assert all(any(b[i]!=b[j] for n,p,b,e in rows if n==1)
               for i in group for j in group if i!=j)
    assert sum(e for n,p,b,e in rows if n==2)==18
    record('11-resources.json',rows,save=save)


def run(save=False):
    answer=recovered(save)
    totals=sweep(save)
    later(save)
    spent(save)
    return answer,totals

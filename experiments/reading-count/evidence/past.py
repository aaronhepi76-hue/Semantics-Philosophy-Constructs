"""Two real questions about the same new piece. The replay at the end is the examiner's."""
from pathlib import Path
from random import Random
from copy import deepcopy as copy
from hashlib import sha256
from itertools import product
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from use import after_B,edit,extend,summary
from comparisons import Ada,other,main,public,raw,cases
plans=[sha256((here/('Before-'+n+'.txt')).read_bytes()).hexdigest() for n in ('the-next-piece','recovering-the-question')]
assert plans==['9f441d138c8a8d2c4d78724ab859ec423075a44c39c7fe3e130b653fc9bf873c',
               'f7ef72222acf45e8294e029aace75303ae436841ddeb581ed5008809d3288df0']

def query(a,t,I,row):
    a.start(t,I)
    log=[]
    while a.target!=None:
        s=a.act()
        if s['ask'] is None: log.append([s])
        else:
            v=row[s['ask']]
            log.append([s,v])
            a.hear(v)
    return log

def next_piece():
    out=[]
    for v in (0,1):
        for way in ['ordinary','suppress','reverse']:
            a=after_B()
            if way=='suppress': a.mute=frozenset([(1,1,3,25,1)])
            if way=='reverse':edit(a)
            s=a.act()
            assert s['ask']==3
            a.mute=frozenset()
            a.hear(v)
            remaining=(25,1) in a.links.get((1,1,3),())
            assert remaining==(v==0)
            if way=='ordinary': first=copy(a)
            assert vars(first)==vars(a)
            tail=extend(a)
            second=query(a,2,1,[1,0,None,0,0,0,0,0,0])
            if way=='ordinary': ref=second
            assert second==ref and second[2][0]['ask']==3 and second[2][0]['predict']==v
            out.append(dict(received=v,operation=way,prediction=s['predict'],agreement_survived=remaining,
                            first_tail=summary(tail),next_piece=summary([e[0] for e in second]),
                            next_grounds_for_C=second[2][0]['premises']))
    return out

def make_input(index):
    # Fixed source of trial tables used for illustration. Indexing starts at 0.
    rng=Random(132)
    for _ in range(index+1):
        n=rng.choice([3,4,5,6,7,8])
        size=rng.choice([5,6,7,8,9])
        cols=[rng.randrange(1,2**n-1) for j in range(size+1)]
        p=[x+((1<<8)-(1<<n) if x&1 else 0) for x in cols]
        p=p[:-1]+[0]*(9-size)+[p[-1]]
        wire=[rng.randrange(2) for _ in range(size)]+[0]*(9-size)
    return p,wire

def check_again(p,targets,a,logs):
    b=Ada(p,'derive')
    reading_table=raw(a)
    reconstruction=[]
    for i,t in enumerate(targets,8):
        # A blank gets no value if requested. No access to any earlier actions.
        row=reading_table[i]
        reconstruction.append(query(b,t,row[9],row))
    assert vars(b)==vars(a) and logs==reconstruction

def reconstruct():
    archive=[]
    for c in cases:
        p,pages=c['record']
        a=Ada(p,'derive')
        targets=[];logs=[]
        for index,(o,steps) in enumerate(pages):
            targets.append(o[0])
            sequence=query(a,*o,c['device']['pages'][index]['wire'])
            assert json.loads(json.dumps(sequence))==steps
            logs.append(sequence)
        check_again(p,targets,a,logs)
        archive.append([c['index'],len(logs),sum(map(len,logs))])
    omissions=[]
    for flags in product((0,1),repeat=6):
        p=public(main);a=Ada(p,'derive')
        values=[(1 if j==0 else 0) if f else None for j,f in zip([0,1,3,4,5,6],flags)]
        row=values[:2]+[None]+values[2:]+[None,None]
        logs=[query(a,2,1,row)]
        check_again(p,[2],a,logs)
        omissions.append([list(flags),[s[0]['ask'] for s in logs[0]]])
    return dict(archive=archive,with_blanks=omissions)

def alternatives(index):
    p,w=make_input(index)
    log={};states={}
    for t in (6,7):
        a=Ada(p,'derive')
        seq=query(a,t,1,w)
        assert other.inspect(json.loads(json.dumps([p,[[[t,1],seq]]])),'derive')==len(seq)
        log[t]=seq;states[t]=copy(a)
        check_again(p,[t],a,[seq])
    assert vars(states[6])==vars(states[7])
    rows=raw(a)
    same=[]
    for k in range(9):
        b=Ada(p,'derive')
        trial=query(b,k,1,rows[-1])
        same.append(dict(withhold=k,same_facts=raw(b)==rows,same_state=vars(b)==vars(a),
                         attempted=[e[0]['ask'] for e in trial[:-1]]))
    assert [e['withhold'] for e in same if e['same_state']]==[6,7]
    solutions=[]
    for t in [6,7]:
        reports=[(s[0]['ask'],s[0]['predict'],s[1]) for s in log[t][:-1]]
        solutions.append(dict(withhold=t,reports=reports))
    return dict(source=index,public=p,complete_wire_for_examiner=w,trials=log,
                same_state=True,final_rows=rows,attempted_mask=a.tried,alternatives=same,
                forecasts=solutions)

def meanings():
    def answers(b,c,i):
        return [int(c or not i),int(c or not b)]
    assert all(answers(int(s[1]),int(s[3]),int(s[4]))==[int(s[2])]*2 for s in main)
    out=[]
    for a,b,c,i in product((0,1),repeat=4):
        vals=answers(b,c,i)
        paths=[]
        for r in vals:
            unit=Ada(public(main),'derive')
            sequence=query(unit,2,i,[a,b,r,c,0,0,0,0,0])
            paths.append(sequence)
        assert paths[0]==paths[1]
        out.append(dict(a=a,b=b,c=c,initial=i,possible_R=vals,steps=summary([e[0] for e in paths[0]])))
    return out

def study():
    records=[alternatives(i) for i in [508,2240]]
    return dict(plans=plans,next=next_piece(),same=records,reconstruction=reconstruct(),two_rules=meanings())
if __name__=='__main__':print(json.dumps(study(),indent=1,sort_keys=True))

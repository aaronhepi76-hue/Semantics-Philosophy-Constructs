"""Same worker. The larger replay and the new four-pattern table are marked separately."""
from collections import Counter
from copy import deepcopy
from itertools import combinations,product
from hashlib import sha256
from pathlib import Path
import gzip,sys,json,subprocess
here=Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from prior_inputs import check_inputs
check_inputs()
sys.path.insert(0,str(here/'earlier/replay'))
from candidate import Ada
import alternative as other
plans={name:sha256((here/('Before-the-'+name+'.txt')).read_bytes()).hexdigest()
       for name in ['two-comparisons','four-patterns']}
assert plans['two-comparisons']=='bcb1c82e2a41cf98c3ea4d5b88a4246923776e431ec0d2924ce721c74915197f'
assert plans['four-patterns']=='2fa6893677bba993062ec7fc794174456d4b387c436023d521def527ea653a96'
with gzip.open(here/'earlier/replay/cross-replay.jsonl.gz', 'rb') as records:
    cases = [json.loads(line) for line in records]

def raw(a):
    return [[a.read(0,i,j) for j in range(10)] for i in range(a.r+1)]
def no_disagreement(a):
    b=deepcopy(a)
    # In agenda the first argument is used only to compare row proposals for dividing.
    b.agenda=lambda ready,wait: Ada.agenda(b,[],wait)
    return b.consider()

def audit():
    all_rows=[]
    for c in cases:
        ct=Counter()
        a=Ada(c['record'][0],'derive')
        for j,(opening,steps) in enumerate(c['record'][1]):
            a.start(*opening)
            for e in steps:
                control=no_disagreement(a)
                old=a.act()
                assert json.loads(json.dumps(old))==e[0]
                ct['considerations']+=1
                ct['altered_request']+=int(control['ask']!=old['ask'])
                ct['altered_menu']+=int(control['menu']!=old['menu'])
                ct['altered_reasons']+=int(control['why']!=old['why'])
                ct['uses_division']+=int(any(k[0]=='divide' for k in old['why']))
                if len(e)==1: continue
                ct['replies']+=1
                a.hear(e[1])
                now=a.consider()
                for ax,label in enumerate(['pieces','settings']):
                    before={t for t in old['grounds'] if t[0]==ax}
                    after={t for t in now['grounds'] if t[0]==ax}
                    ct[label+'_already_offered']+=bool(before)
                    ct[label+'_any_proposal_lost']+=bool(before-after)
                    ct[label+'_both_values']+=len({t[-1] for t in before})==2
                    if ax==1:
                        assert before<=after
                        assert all(t[-1]==now['forecast'] or now['forecast'] is None for t in before)
        all_rows.append([c['family'],c['index'],dict(ct)])
    return all_rows

def public(rows):
    rows=list(rows)+[rows[0]]*(8-len(rows))
    x=[sum(int(s[i])<<j for j,s in enumerate(rows)) for i in range(5)]
    return x[:-1]+[0]*5+[x[-1]]

def open_table(rows):
    a=Ada(public(rows),'derive')
    a.start(2,1)
    return a

main=['11111','01001','01111','00100']

def run_short(val,third):
    a=open_table(main)
    log=[]
    messages=[a.public,[2,1]]
    for reply in (val,0,third,0,0,0):
        step=a.act()
        if step['ask'] is None:
            log.append([step])
            break
        log.append([step,reply])
        messages.append(reply)
        a.hear(reply)
    else:
        step=a.act()
        assert step['ask'] is None
        log.append([step])
    assert [e[0]['ask'] for e in log[:3]]==[0,1,3]
    packet=''.join(json.dumps(x)+'\n' for x in messages).encode()
    real=subprocess.check_output([sys.executable,'-ISB',str(here/'earlier/replay/candidate.py'),'derive'],input=packet,cwd=here)
    assert [json.loads(s) for s in real.splitlines()]==[None]+json.loads(json.dumps([e[0] for e in log]))
    if val is not None:
        assert other.inspect(json.loads(json.dumps([a.public,[[[2,1],log]]])),'derive')==len(log)
    return dict(first=val,third=third,course=log,final_table=raw(a))

def suppress():
    a=open_table(main)
    assert a.act()['ask']==0
    a.hear(1)
    first=a.consider()
    assert first['forecast']==1 and len(first['grounds'])==5
    b=deepcopy(a)
    b.mute=frozenset((0,i,a.r,-1,-1) for _,i,_,_,_ in first['grounds'])
    prior=b.consider()
    assert prior['forecast'] is None and prior['ask']==first['ask']==1
    assert a.act()['ask']==b.act()['ask']==1
    b.mute=frozenset()
    assert vars(b)==vars(a)
    a.hear(0)
    second=a.consider()
    after=deepcopy(a)
    after.mute=frozenset([(1,1,3,25,1)])
    muted=after.consider()
    assert second['ask']==muted['ask']==3 and second['grounds']==muted['grounds']==[]
    assert second['predict']==0 and muted['predict'] is None
    assert raw(after)==raw(a)
    # The relation is between B and C, with condition equality between A and Initial.
    assert (25,1) in a.links[1,1,3]
    # A control which interrupts another possible use but leaves this forecast alone.
    control=deepcopy(a)
    control.mute=frozenset([(1,2,3,17,0)])
    assert control.consider()['predict']==second['predict']
    return dict(first=first,without_pieces=prior,second=second,without_B_C=muted,
                without_one_reason_for_C=control.consider(),rows=raw(after))

def conflict():
    patterns=['10101','00001','00101']
    a=open_table(patterns)
    ctrl=no_disagreement(a)
    s=a.consider()
    assert ctrl['ask'] is None and s['ask']==0 and ctrl['grounds']==s['grounds']
    b=deepcopy(a)
    sent=b.act()
    sent['forecast']=1
    a.act()
    assert vars(a)==vars(b)
    return dict(patterns=patterns,ordinary=s,cut=ctrl,printed_instead=sent,
                state_unchanged_on_print_change=vars(a)==vars(b))

def matching(s):
    return {v for ax,d,g,h,v in s['grounds'] if ax==0 and g==-1}
def display(rows,stats):
    a=open_table(rows)
    stats['tried']+=1
    if a.act()['ask']!=0:return False
    stats['asked_A']+=1
    for val in (1,0):
        b=deepcopy(a)
        b.hear(val)
        s=b.act()
        if s['ask']!=1:return False
        if val==1:
            if s['forecast']!=1 or matching(s)!={1}:return False
        elif matching(s)!={0,1}:return False
        b.hear(0)
        next_step=b.consider()
        if next_step['grounds']:return False
        if val==1 and (next_step['ask']!=3 or next_step['predict']!=0): return False
    return True

def small():
    words=[''.join(b) for b in product('01',repeat=5)]
    out=[]
    for n in range(1,4):
        ct=Counter()
        found=[x for x in combinations(words,n) if display(x,ct)]
        out.append([n,ct,found])
        assert not found
    assert display(main,Counter())
    return out

def solve():
    runs=[run_short(value,third) for value in (1,0,None) for third in (0,1)]
    for d in runs:
        x=[e[0] for e in d['course']]
        val=d['first']
        assert x[0]['forecast'] is None and x[1]['forecast']==(1 if val==1 else None)
        assert x[2]['grounds']==[] and x[2]['predict']==(1-val if val!=None else None)
        assert x[3]['forecast']==d['third']
        assert d['final_table'][-1][0]==val and d['final_table'][-1][2] is None
    return dict(plans=plans,archives=audit(),patterns=main,initial=public(main),
                trials=runs,interventions=suppress(),disagree=conflict(),small=small())
if __name__=='__main__':
    print(json.dumps(solve(),indent=1,sort_keys=True))

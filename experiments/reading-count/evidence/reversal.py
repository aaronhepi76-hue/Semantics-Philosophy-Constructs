"""Read-only replay of supplied records and interventions on local copies."""
from pathlib import Path
import hashlib, gzip, json, sys
from copy import deepcopy as clone
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from prior_inputs import check_inputs
check_inputs()
sys.path.insert(0, str(here/"earlier/replay"))
from candidate import Ada, PLAIN
import alternative as list_method

design = hashlib.sha256((here/"Before-the-reversal.txt").read_bytes()).hexdigest()
assert design == '2ef4f42be0dcf8a766c7332aa0236a4238ff74b2ceaed3c7a1cccffe172261c4'
with gzip.open(here/'earlier/replay/cross-replay.jsonl.gz', 'rb') as records:
    cases = [json.loads(line) for line in records]

def facts(a):
    rows = [[a.read(0,i,k) for k in range(10)] for i in range(a.r+1)]
    assert all(v==a.read(1,k,i) for i,row in enumerate(rows) for k,v in enumerate(row))
    return rows

def same(x,y):
    return json.loads(json.dumps(x)) == y

def recorded():
    turns,changes,disputes = [],[],[]
    examples = {}
    for c in cases:
        n = c['index']
        inputs,pages = c['record']
        assert inputs==c['device']['public']
        a=Ada(inputs,'derive')
        checked = list_method.inspect(c['record'],'derive')
        turns.append([n,checked])
        for j,(opening,steps) in enumerate(pages,1):
            a.start(*opening)
            old=None
            for u,e in enumerate(steps):
                state=clone(a)
                reply=a.act()
                assert same(reply,e[0])
                if old and {old['forecast'],reply['forecast']}=={0,1}:
                    changes.append([n,j,u,old['ask'],steps[u-1][1],old['forecast'],reply['forecast']])
                old=reply
                if any(t[0]==0 and t[2]==-1 and s[0]==1 and s[2]==-1 and t[4]!=s[4]
                    for t in reply['grounds'] for s in reply['grounds']):
                    disputes.append([n,j,u,reply['grounds']])
                if (n,j,u) in ((408,6,2),(824,3,0)): examples[n]=(state,c['device']['pages'][j-1],steps[u:])
                if len(e)==2:
                    assert c['device']['pages'][j-1]['wire'][reply['ask']]==e[1]
                    a.hear(e[1])
                else: assert reply['ask'] is None
    return examples,dict(turns=turns,direct=changes,plain_disputes=disputes)

def complete(a,w):
    trail=[]
    while a.target is not None:
        s=a.act()
        if s['ask'] is None: trail.append([s])
        else:
            v=w[s['ask']]
            trail.append([s,v])
            a.hear(v)
    return trail

examples,review=recorded()
a,device,steps=examples[408]
start=a.consider()
assert start['ask']==7 and start['forecast']==1 and start['predict']==1
key=(1,4,7)
assert a.links[key]==(PLAIN,) and ('donor',1,7,-1,-1) in start['why']
rows=[(0,i,a.r) for i in [2,3,4,6]]
assert all(a.links[row]==(PLAIN,) for row in rows)
assert len({tuple(facts(a)[i]) for _,i,_ in rows})==1
mutes=frozenset((*row,*PLAIN) for row in rows)
quiet=frozenset([(*key,*PLAIN)])
current = dict(rows_before=facts(a),setting_pair_before=a.links[key],ordinary=steps,withheld=device['truth'])
x=clone(a)
assert same(complete(x,device['wire']),steps)

# Change what was sent out or interrupt just the borrowing at issue time.
before=[]
for way in ('normal','change_emitted_forecast','suppress_four_uses'):
    b=clone(a)
    if way=='suppress_four_uses': b.mute=mutes
    sent=b.act()
    if way=='change_emitted_forecast': sent['forecast']=0
    b.mute=frozenset()
    if way=='normal': just_before=clone(b)
    changed=[k for k,v in sent.items() if start[k]!=v]
    match=(vars(b)==vars(just_before))
    later=None
    if sent['ask']==7:
        b.hear(0)
        later=complete(b,device['wire'])
    before.append(dict(intervention=way,sent=sent,fields_changed=changed,
                       same_internal_state_before_reply=match,continuation_matches=same(later,steps[1:]),
                       same_final_state=vars(b)==vars(x)))
current['earlier']=before
replies=[]
for v in (None,1,0):
    b=clone(just_before)
    b.hear(v)
    replies.append(dict(reply=v,still_matching=[b.links.get(k,()) for k in rows],
                        setting_pair=b.links.get(key),after=b.consider(),current=facts(b)[-1]))
current['reply']=replies
after=clone(b)
assert facts(after)[:-1]==facts(a)[:-1]
m=[]
for hold in (False,True):
    for use in (False,True):
        c=clone(after)
        if hold:
            for k in rows: c.links[k]=a.links[k]
        if not use: c.mute=quiet
        assert facts(c)==facts(after)
        state=c.consider()
        m.append(dict(force_old_matches=hold,allow_setting=use,after=state))
current['cuts']=m

# Missing older cells introduced prior to the next decision on the same prefix.
q=clone(a)
for _,i,_ in rows:
    for ax,I,J in ((0,i,7),(1,7,i)):
        for array in (q.known,q.light): array[ax][I]&=~(1<<J)
q.build()
extended=dict(before=facts(q),place=q.links.get(key),ordinary_request=q.consider())
if q.consider()['ask']==7:
    q.act()
    q.hear(0)
    extended['after']=q.consider()
    extended['next_rows']=facts(q)
else:
    q.put(7,0)
    extended['after_external_insertion']=q.consider()

b,other,trail=examples[824]
report=dict(rows_before=facts(b),ordinary=trail,withheld=other['truth'])
assert same(complete(b,other['wire']),trail)
print(json.dumps(dict(plan=design,inventory=review,case408=current,extension=extended,case824=report),
                 indent=1,sort_keys=True))

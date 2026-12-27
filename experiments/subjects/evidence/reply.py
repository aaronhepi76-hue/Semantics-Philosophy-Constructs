"""External examiner. No test below modifies the source of the comparison worker."""
from pathlib import Path
from copy import deepcopy
from itertools import product,combinations
from collections import Counter
from hashlib import sha256
import sys, json

HERE=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Use assertions.')
for name,expected in {
        'Before-the-reply.txt':'b0b5e3753501b9fd6fe246dfbe275ab1d3599d2e8836f69ee773821020fc7fd9',
        'earlier/case640.json':'39a2c4e7f41373530592096c8bd279156b1e8867ecd5e5b70eaf86021a739cec',
        'earlier/candidate.py':'d9640936935808a3a46b8b67e322a4ae765634404804110b5275709918c1d5a9'
        }.items():
    assert sha256((HERE/name).read_bytes()).hexdigest()==expected
sys.path.insert(0,str(HERE/'earlier'))
from candidate import Ada,names,BARE,NAMES

example=json.loads((HERE/'earlier/case640.json').read_text())
device=example['device']
public=device['public']
pages=device['pages']

def plain(x):
    return json.loads(json.dumps(x))

def complete(a):
    # Include the entire data of the worker. Preserve order of mappings.
    def encode(v):
        if isinstance(v,dict):return ['mapping',[[encode(k),encode(w)] for k,w in v.items()]]
        if isinstance(v,(list,tuple)):return [type(v).__name__,[encode(k) for k in v]]
        if isinstance(v,frozenset):return ['set',sorted(encode(k) for k in v)]
        return v
    return encode(vars(a))

def grid(a):
    row=[a.read(0,a.r,k) for k in range(BARE+1)]
    assert row==[a.read(1,k,a.r) for k in range(BARE+1)]
    return row

def compact(action):
    return {k:action[k] for k in ('ask','predict','forecast','grounds')}

def receive(base,x):
    y=deepcopy(base)
    k=y.pend
    earlier=grid(y)
    assert earlier[k] is None
    before=names(y.links)
    y.hear(x)
    early=complete(y)
    after=grid(y)
    expected=earlier.copy()
    expected[k]=x
    assert y.pend is None and after==expected
    assert y.target==base.target and y.tried==base.tried
    links=names(y.links)
    # Already existing use of the entered data. No further return has been sent.
    use=y.consider()
    assert early==complete(y)
    details=dict(answer=x,current_row=after,new_relations=sorted(links-before),
                 lost_relations=sorted(before-links),next=compact(use))
    return y,details

def pending_records():
    a=Ada(public,'derive')
    assert public==example['record'][0]
    starts=[]
    before=[]
    for j,(p,(opening,events)) in enumerate(zip(pages,example['record'][1],strict=True)):
        starts.append(deepcopy(a))
        assert opening==[p['focus'],p['bare']]
        a.start(*opening)
        for i,original in enumerate(events):
            act=a.act()
            assert plain(act)==original[0]
            k=act['ask']
            if k is None:
                assert len(original)==1 and i==len(events)-1
                break
            val=p['wire'][k]
            assert val==original[1] and a.pend==k
            before.append((j,i,deepcopy(a),act))
            a.hear(val)
    assert len(before)==48
    return starts,before

def history_forks(starts):
    results=[]
    for j,(source,dev) in enumerate(zip(starts,pages,strict=True)):
        data=[dev['truth'] if v is None else v for v in dev['wire']]
        for focus in range(NAMES):
            z=deepcopy(source)
            z.start(focus,dev['bare'])
            prefix=[]
            while True:
                act=z.act()
                k=z.pend
                if k is None:break
                assert k!=focus
                results.append(dict(piece=j+1,focus=focus,priors=prefix[:],
                         before=grid(z),pending=k,expected=act['predict'],
                         ordinary=data[k],main=act['forecast'],worker=deepcopy(z)))
                prefix.append([k,data[k]])
                z.hear(data[k])
    pairs=[]
    for a,b in combinations(results,2):
        if a['piece']!=b['piece'] or a['priors']!=b['priors'] or a['pending']==b['pending']:
            continue
        assert a['before']==b['before']
        assert a['worker'].known==b['worker'].known and a['worker'].light==b['worker'].light
        assert a['worker'].links==b['worker'].links
        if a['ordinary']!=b['ordinary']:continue
        pairs.append([a,b])
    def out(r):
        record={k:v for k,v in r.items() if k!='worker'}
        _,det=receive(r['worker'],r['ordinary'])
        record['after']=det['current_row']
        record['next']=det['next']
        return record
    wanted=[(a,b) for a,b in pairs if a['piece']==3 and a['priors']==[[0,1]]
          and {a['pending'],b['pending']}=={1,2} and 7 in (a['focus'],b['focus'])]
    chosen=wanted[0] if wanted else (pairs[0] if pairs else None)
    return dict(total_openings=9*len(pages),equal_reply_pairs=len(pairs),
           matches_on_third_piece=len(wanted),example=[out(z) for z in chosen] if chosen else None)

def special(base,act):
    assert base.pend==1 and base.target==7 and act['predict']==1 and grid(base)[0]==1
    before=dict(pending=base.pend,question=base.target,current_row=grid(base),
                requested=compact(act),relations_before=len(names(base.links)))
    results={}
    branches={}
    for key,origin in [('own',1),('from_Q',2),('from_P',0),('absent',None)]:
        x=None if origin is None else pages[2]['wire'][origin]
        new,details=receive(base,x)
        branches[key]=new
        results[key]=dict(from_setting=origin,**details)
    assert complete(branches['own'])==complete(branches['from_Q'])
    assert complete(branches['absent'])!=complete(branches['from_P'])
    assert [results[k]['next']['forecast'] for k in results]==[None,None,1,1]
    moves=[]
    for new_k in range(NAMES):
        if new_k==base.target or grid(base)[new_k] is not None:continue
        for align in (False,True):
            other=deepcopy(base)
            other.pend=new_k
            if align:
                other.tried=(base.tried & ~(1<<base.pend))|(1<<new_k)
            for value in (0,1):
                y,detail=receive(other,value)
                assert grid(y)[new_k]==value
                if new_k!=base.pend:assert grid(y)[base.pend] is None
                moves.append(dict(pending=new_k,align_attempts=align,value=value,
                        after=grid(y),use=detail['next']))
    stopped=deepcopy(base)
    stopped.pend=None
    before_err=complete(stopped)
    try:
        stopped.hear(0)
    except ValueError as exc:
        assert str(exc)=='no contact' and complete(stopped)==before_err
    else:
        raise AssertionError('accepted an unsolicited zero')
    return dict(before=before,branches=results,readdressing=moves,
                complete_state_equal_for_R_Q=True,unsolicited_rejected=True)

def all_replies(records):
    total=Counter()
    panels=[]
    for j,i,a,act in records:
        signals=set(x for x in pages[j]['wire'] if x is not None)
        copies={x:receive(a,x) for x in (0,1,None)}
        assert len({str(complete(z)) for z,t in copies.values()})==3
        total['requests']+=1
        total['both_values_at_visible_sources']+=int(len(signals)==2)
        # No substitute comes from the hidden setting.
        vals=pages[j]['wire']
        own=vals[a.pend]
        original=copies[own]
        for src,x in enumerate(vals):
            if x is None:continue
            b,d=receive(a,x)
            same=complete(b)==complete(original[0])
            assert same==(x==own)
            total['delivered']+=1
            if src==a.pend:
                assert plain(b.consider())==example['record'][1][j][1][i+1][0]
            else:
                total['other_source_same_bit' if same else 'other_source_other_bit']+=1
        def outcome(x):return copies[x][1]['next']
        total['main_answer_changes_on_flipping']+=int(outcome(0)['forecast']!=outcome(1)['forecast'])
        total['grounds_change_on_flipping']+=int(outcome(0)['grounds']!=outcome(1)['grounds'])
        panels.append(dict(piece=j+1,request=i+1,pending=a.pend,expected=act['predict'],
                   original=own,earlier_row=grid(a),
                   after=[dict(value=x,row=grid(z),main=d['next']['forecast'],
                          grounds=d['next']['grounds'],ask=d['next']['ask'])
                          for x,(z,d) in copies.items()]))
    return dict(counts=dict(total),request_rows=panels)

if __name__=='__main__':
    starts,before=pending_records()
    a,act=next((x,act) for j,i,x,act in before if (j,i)==(2,1))
    print(json.dumps(dict(piece_three=special(a,act),ordinary_alternatives=history_forks(starts),
                    all_replies=all_replies(before)),sort_keys=True,indent=2))

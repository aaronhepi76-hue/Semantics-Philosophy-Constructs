"""What could an examiner establish from the stream of replies in case 640?"""
from pathlib import Path
from itertools import permutations,product
from collections import Counter,defaultdict
from hashlib import sha256
from copy import deepcopy
import json,sys
HERE=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Keep assertions on.')
assert sha256((HERE/'Before-the-later-evidence.txt').read_bytes()).hexdigest()==(
    '09fa2ff17a2f9a08e43ed2d826ae7f8a7a0eb8565cfd39b71dad070c8f7ef407')
sys.path.insert(0,str(HERE))
from reply import Ada,public,pages,grid,complete,example,names
D=(3,1)    # numbers of pieces start at 1, settings at 0
world=[[p['truth'] if x is None else x for x in p['wire']] for p in pages]
columns=list(zip(*world))
assert len(set(public))==1

def inspect_call(a):
    # A separate copy records which direct calls to read consult the cell.
    # Calls from inside compound comparisons also go through the recorder.
    b=deepcopy(a)
    ordinary=b.read
    hits=[]
    def inspect(axis,line,loc):
        v=ordinary(axis,line,loc)
        if (axis,line,loc) in [(0,10,1),(1,1,10)]:hits.append([axis,line,loc,v])
        return v
    b.read=inspect
    result=b.act()
    del b.read
    actual=a.act()
    assert actual==result and complete(a)==complete(b)
    return actual,hits

def run(rule):
    a=Ada(public,'derive')
    interactions=[]
    snapshots=[]
    calls=[]
    origins=[]
    seen=False
    asks=0
    for j,p in enumerate(pages,1):
        a.start(p['focus'],p['bare'])
        requested=[]
        while True:
            act,hits=inspect_call(a)
            k=act['ask']
            if k is not None:assert k!=p['focus']
            calls.append(dict(piece=j,after=len(interactions),ask=k,
                         forecast=act['forecast'],grounds=act['grounds'],direct=hits))
            if k is None:break
            requested.append(k)
            x=p['wire'][k]
            address=(j,k)
            if address==D:
                assert not seen and x==0
                seen=True
                asks+=1
                if rule=='copied':
                    x=p['wire'][0]
                elif rule=='reversed':
                    x=1-x
                elif rule=='changed_truth':
                    # This one device value, not the input protocol, is changed.
                    x=1
                elif rule!='ordinary':
                    raise AssertionError(rule)
                origins.append([len(interactions)+1,rule,x])
            previous=names(a.links)
            a.hear(x)
            if seen:
                assert a.read(0,10,1)==a.read(1,1,10)==int(rule!='ordinary')
            snapshots.append(complete(a))
            interactions.append(dict(piece=j,setting=k,value=x,
                    at_R=a.read(0,10,1) if seen else None,row=grid(a),
                    added_relations=len(names(a.links)-previous),
                    lost_relations=len(previous-names(a.links))))
        if rule=='ordinary':
            assert example['trace']['paths']['base'][j-1][1]==requested
    assert asks==1 and len(interactions)==48
    return interactions,snapshots,calls,origins

def shape_evidence(events):
    suspect=next(i for i,e in enumerate(events) if (e['piece'],e['setting'])==D)
    target=1<<suspect
    n=len(events)
    wrong=[[sum(1<<i for i,r in enumerate(events)
                if r['setting']==k and col[r['piece']-1]!=r['value']) for col in columns]
           for k in range(9)]
    patterns=Counter()
    examples={}
    for assignment in permutations(range(9)):
        mask=0
        for k,which in enumerate(assignment):
            mask|=wrong[k][which]
        v=columns[assignment[1]][2]
        earliest=mask & -mask
        rest=mask^earliest
        f=earliest.bit_length() or n+1
        g=(rest&-rest).bit_length() or n+1
        pair=(v,f,g)
        patterns[pair]+=1
        examples.setdefault(pair,assignment)
    assert sum(patterns.values())==362880
    panels=[]
    for stop in range(suspect+1,n+1):
        counts=[0,0]
        possible_lapses=Counter()
        illustrations={}
        for (v,f,g),number in patterns.items():
            # All messages except the specified one must match.
            if f>stop or (f==suspect+1 and g>stop):
                counts[v]+=number
                illustrations.setdefault(str(v),examples[v,f,g])
            if g>stop:
                # At most one error in this entire prefix.
                possible_lapses[f if f<=stop else 0]+=number
        assert counts[0]>0 and possible_lapses[suspect+1]>0
        usable=[r for i,r in enumerate(events[:stop]) if i!=suspect]
        # If columns can be reused, the choices at different settings
        # are independent. Full matching was already possible above.
        reused=sorted({c[2] for c in columns if all(
                c[r['piece']-1]==r['value'] for r in usable if r['setting']==1)})
        third=[r for r in usable if r['piece']==3]
        n_high=sum(world[2])
        within=sorted({v for v in (0,1) if
            sum(r['value'] for r in third)+v<=n_high and
            sum(1-r['value'] for r in third)+1-v<=9-n_high})
        panels.append(dict(after=stop,through=[events[stop-1][k] for k in ('piece','setting')],
                 counts_by_possible_R=counts,example_maps=illustrations,
                 per_piece_totals_only=within,reuse_allowed=reused,
                 at_most_one_bad_arrival=[dict(arrival=j,ways=count) for j,count in sorted(possible_lapses.items())]))
    return panels

def four_cells():
    # Just R and 5 on pieces 1 and 3. Do not use knowledge of the complete device.
    # Ordered values are R on 1, 5 on 1, 5 on 3, R on 3.
    possibilities={}
    for missing in range(-1,3):
        examples=[x for x in product((0,1),repeat=4)
                  if sum([x[0]*x[3],x[1]*x[2]])<=1
                  and all(x[i] for i in range(3) if i!=missing)]
        possible=sorted({x[3] for x in examples})
        assert possible==([0] if missing<0 else [0,1])
        possibilities[missing]=examples
    return possibilities
def main():
    ordinary=run('ordinary')
    e,states,calls,o=run('copied')
    comparisons={}
    for k in ('changed_truth','reversed'):
        z,s,w,alternative=run(k)
        assert e==z and states==s and calls==w
        comparisons[k]=dict(all_worker_states_match=True,same_inputs_and_uses=True,source=alternative)
    suspect=next(i+1 for i,x in enumerate(e) if (x['piece'],x['setting'])==D)
    assert all(q['at_R']==1 for q in e[suspect-1:])
    panels=shape_evidence(e)
    def first(prop):
        return next((row['after'] for row in panels if prop(row)),None)
    summary=dict(disputed_arrival=suspect,
         first_forced=first(lambda x:not x['counts_by_possible_R'][1]),
         first_if_reusable=first(lambda x:1 not in x['reuse_allowed']),
         first_if_only_totals=first(lambda x:1 not in x['per_piece_totals_only']),
         first_inconsistency=first(lambda x:all(s['arrival']!=0 for s in x['at_most_one_bad_arrival'])),
         first_if_location_unknown=first(lambda x:[q['arrival'] for q in x['at_most_one_bad_arrival']]==[suspect]),
         columns_high_in_1_and_3=[i for i,c in enumerate(columns) if c[0] and c[2]])
    return dict(summarised=summary,first_context=world,origins=o,comparisons=comparisons,
           replies=e,calls=calls,panels=panels,restricted=four_cells(),
           ordinary_reply_sequence=[[x[k] for k in ('piece','setting','value')] for x in ordinary[0]])
if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))

"""Competing accounts of the same 48 receipts. No new information enters Ada."""
from pathlib import Path
from hashlib import sha256
from itertools import permutations,combinations,product
from collections import Counter
import sys,json
HERE=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Use assertions.')
assert sha256((HERE/'Before-the-switch.txt').read_bytes()).hexdigest()==(
 '2d1d8b0a0b06c26efc39ada80013f3a7e72880b15e309a2a97943798814aa0c9')
sys.path.insert(0,str(HERE))
from later import Ada,public,pages,world,columns,run,D,complete,inspect_call
from sense import Receptor

def exchange(a,pair):
    if not pair:return tuple(a)
    u,v=pair
    b=list(a)
    b[u],b[v]=b[v],b[u]
    return tuple(b)

def side(levels,which):
    # One proposed exposure of an outside observer's mark.
    d=Receptor(kind='hold',period=len(which))
    for k in which:
        result=d.step(9*levels[k])
    assert result==int(any(levels[k] for k in which))
    return result

def direct(events,states,calls):
    out={}
    for rule,pair in [('copied',( )),('exchanged',(1,6))]:
        y=Ada(public,'derive')
        steps=0
        reached=0
        overlay=exchange(world[2],pair)
        for j,p in enumerate(pages,1):
            y.start(p['focus'],p['bare'])
            while True:
                act,hits=inspect_call(y)
                k=act['ask']
                record=dict(piece=j,after=steps,ask=k,forecast=act['forecast'],
                            grounds=act['grounds'],direct=hits)
                assert calls[reached]==record
                reached+=1
                if k is None:break
                assert k!=p['focus']
                local=overlay if j==3 else world[j-1]
                message=local[0] if rule=='copied' and (j,k)==D else local[k]
                correct=events[steps]
                assert (j,k,message)==(correct['piece'],correct['setting'],correct['value'])
                y.hear(message)
                assert states[steps]==complete(y)
                steps+=1
        assert steps==48 and reached==56
        out[rule]=dict(usual=world[2],sockets=overlay,messages_at_0_to_5=[
                         z['value'] for z in events if z['piece']==3],
                       all_worker_states_equal=True,matching_calls=reached,
                       before_exchange_6=side(world[2],[6]),
                       at_socket_6=side(overlay,[6]),
                       at_socket_R=side(overlay,[1]),
                       on_the_delivery_to_R=side([events[13]['value']],[0]))
    return out

def enumeration(events):
    # All maps from distinct physical sources to the nine outside names.
    # Pair exchanges are temporary, on piece 3 only.
    probes=tuple(part for n in range(1,4) for part in combinations((6,7,8),n))
    ordered=tuple(combinations(range(9),2))
    assert [z['setting'] for z in events if z['piece']==3]==list(range(6))
    observed=tuple(z['value'] for z in events[12:18])
    desired_A=list(observed)
    desired_A[1]=0
    cases={}
    for mask in product((0,1),repeat=9):
        if sum(mask)!=4:continue
        fits=[]
        if mask[:6]==tuple(desired_A):fits.append(('A',(),mask))
        for pair in ordered:
            y=exchange(mask,pair)
            if y[:6]==observed:fits.append(('B',pair,y))
        cases[mask]=fits
    # Test the fixed part. A violation at time t allows only prefixes <t.
    duration=[[min([t-1 for t,z in enumerate(events,1)
                    if z['piece']!=3 and z['setting']==k and
                    c[z['piece']-1]!=z['value']]+[len(events)]) for c in columns]
                    for k in range(9)]
    summary=Counter()
    witness={}
    for perm in permutations(range(9)):
        through=min(duration[k][s] for k,s in enumerate(perm))
        if through<18:continue
        old=tuple(columns[s][2] for s in perm)
        for kind,pair,actual in cases[old]:
            state=(kind,through,pair,old,actual)
            summary[state]+=1
            witness.setdefault(state,perm)
    results=[]
    for stop in range(18,49):
        both={}
        for label in ('A','B'):
            rows=[v for v in summary if v[0]==label and v[1]>=stop]
            assert rows
            def signature(fn):
                return sorted(set(fn(r) for r in rows))
            variants={}
            for r in rows:
                _,_,pair,normal,actual=r
                zeroes=''.join(map(str,actual[6:]))
                variants.setdefault(zeroes,dict(columns=witness[r],exchange=pair,
                                             normal=normal,actual=actual))
            both[label]=dict(ways=sum(summary[v] for v in rows),
                   switches=signature(lambda r:r[2]),
                   usual_R=signature(lambda r:r[3][1]),socket_R=signature(lambda r:r[4][1]),
                   extra_patterns=sorted(variants),examples=variants,
                   side_marks={''.join(map(str,p)):signature(lambda r:side(r[4],p))
                            for p in probes})
        disjoint=[k for k,v in both['A']['side_marks'].items()
              if set(v).isdisjoint(both['B']['side_marks'][k])]
        assert '678' in disjoint and both['A']['socket_R']==[0] and both['B']['socket_R']==[1]
        assert both['B']['extra_patterns']==['000']
        if stop>=24:assert '6' in disjoint
        results.append(dict(after=stop,accounts=both,distinguishing_side_reports=disjoint))
    return results

if __name__=='__main__':
    e,s,c,_=run('copied')
    print(json.dumps(dict(two_actual_connections=direct(e,s,c),
             unnamed_columns=enumeration(e)),indent=2,sort_keys=True))

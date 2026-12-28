"""Later comparison by the reviewer. No edits to the supplied worker or pickup.
Only the examiner keeps physical instants or the unobserved contact values.
"""
from pathlib import Path
from itertools import product
from hashlib import sha256
from copy import deepcopy
import sys,json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'original/source'))
from candidate import Ada,PLAIN
from wire import Contacts

if not __debug__:raise SystemExit('Use ordinary assertions.')
plan=sha256((ROOT/'Before-the-comparison.txt').read_bytes()).hexdigest()
assert plan=='a12db3fbff854ad4955443e9f001e4f2bc263a58e61ec2539b9fc096a93e8582'
X,Y,Z=0,1,2
XY=(1,X,Y)


def inputs(opposed,change,invert):
    def frame(x,y,z,t):
        return [x,y,z,t]+[0]*5+[1]
    opening=[frame(x,x,x,t) for x,t in product((0,1),repeat=2)]*2
    def live(x,z,t):
        x=x^invert
        return frame(x,x^opposed,z^invert,t)
    work=[live(0,1,0),live(1,0,1),live(1^change,0,1),live(0,1,0)]
    assert all((r[X]!=r[Y])==bool(opposed) for r in work)
    board=Contacts(10)
    sampled=[board.frame([(value,0) for value in frame]) for frame in opening+work]
    readings=[[r[-1][1] for r in t] for t in sampled]
    assert readings==opening+work
    columns=[sum(v<<i for i,v in enumerate(col)) for col in zip(*readings[:8])]
    return columns,work,sampled[8:]


def interventions(receiver):
    outputs=[]
    for permission,precedent in product((False,True),repeat=2):
        b=deepcopy(receiver)
        if permission:b.links[XY]=(PLAIN,)
        else:b.links.pop(XY,None)
        if not precedent:b.mute=frozenset({(0,9,b.r,-1,-1)})
        answer=b.consider()
        assert answer['ask'] is None
        outputs.append(dict(allow_copy=permission,retain_middle_vote=precedent,
                            answer=answer['forecast'],grounds=answer['grounds']))
    return outputs


def replay(opposed,change,invert,take_x,take_y):
    packet,physical,samples=inputs(opposed,change,invert)
    observer=Ada(packet,'both')
    log=[]
    fields=[(0,0),(1+take_x,1+take_y),(3,3)]
    positions=[Y,Z,Y]
    actual_inputs=[]
    hidden_state=[]
    traces=[]
    for j,(cover,(fx,fy)) in enumerate(zip(positions,fields)):
        # The pilot is constant, sampled in the opening frame of this job.
        pilot=samples[[0,1,3][j]][9][-1][1]
        observer.start(cover,pilot)
        actual_inputs.append([cover,pilot])
        replies=[]
        while True:
            d=observer.consider()
            if d['ask'] is None and j==2:
                copies=interventions(observer)
            assert d==observer.act()
            k=d['ask']
            if k is None:
                replies.append(d)
                break
            assert k in (X,Y,Z) and k!=cover
            frame=fx if k==X else fy
            selected=samples[frame][k]
            v=selected[-1][1]
            observer.hear(v)
            actual_inputs.append(v)
            traces.append([k,selected])
            replies.append(dict(**d,reply=v))
        hidden_state.append(deepcopy(vars(observer)))
        log.append(dict(cover=cover,steps=replies,permission=XY in observer.links,
                        answer=replies[-1]['forecast']))
    expected=[[X,Z],[X,Y],[X,Z]]
    assert [[d['ask'] for d in j['steps'][:-1]] for j in log]==expected
    a,b=[d['reply'] for d in log[1]['steps'][:-1]]
    assert log[-1]['permission']==(a==b)
    if take_x==take_y:
        assert log[-1]['permission']==(not opposed)
    if (take_x,take_y)==(0,1):
        different=bool(change^opposed)
        assert (a!=b)==different
        assert log[-1]['answer']==(1-invert if different else None)
        assert [v['answer'] for v in copies]==[1-invert,1-invert,None,None]
    return dict(source_relation='opposite' if opposed else 'equal',x_changed=bool(change),
                invert=invert,sample=[take_x,take_y],opening=packet,
                real_xyz=[row[:3] for row in physical],selected_samples=traces,
                input_messages=actual_inputs,hear=[a,b],job_log=log,
                permission_at_end=XY in observer.links,last_answer=log[-1]['answer'],
                outside_Y=physical[-1][1],on_copies=copies),hidden_state


def main():
    records=[]
    checked={}
    for inv in (0,1):
        for tx,ty in ((0,1),(0,0),(1,1),(1,0)):
            for opp,chg in product((0,1),repeat=2):
                r,s=replay(opp,chg,inv,tx,ty)
                records.append(r)
                checked[inv,tx,ty,opp,chg]=(r,s)
    pairs=[]
    for inv,k in product((0,1),repeat=2):
        left,past=checked[inv,0,1,0,k]
        right,alt=checked[inv,0,1,1,1-k]
        for field in ['opening','selected_samples','input_messages','hear','job_log','on_copies']:
            assert left[field]==right[field],field
        assert past==alt and left['outside_Y']!=right['outside_Y']
        pairs.append(dict(invert=inv,second_record=left['hear'],identical_states_after_jobs=3,
                          outside_last_Y=[left['outside_Y'],right['outside_Y']],
                          final=left['last_answer']))
    print(json.dumps(dict(plan=plan,cases=records,matched_pairs=pairs),indent=1,sort_keys=True))


if __name__=='__main__':
    main()

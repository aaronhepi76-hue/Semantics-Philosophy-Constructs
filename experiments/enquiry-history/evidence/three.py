"""A change to the grouping of one question inside the previous reconsideration.
An offer is never changed by the altered procedure. No later reading enters it."""
from pathlib import Path
import sys,json,itertools
from copy import deepcopy
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home))
import calculation as old
from machine import path
from machine.cascade import survivors
from machine.passing import Pass
from collections import Counter
if not __debug__:raise RuntimeError('Keep assertions enabled')
plan=old.clerk.sha(home/'Before-the-three-orders.txt')
assert plan=='714b3ab1f06ba98eb6d0c91d379f0d07dc3e22b4820c5dc391772321b32a867e'
second=old.clerk.sha(home/'Before-following-the-request.txt')
assert second=='81f89a05a696357df292873801a060b0b5f6c0eec61b1edae748a9fc1fd45986'
source=path.arranged
directions=path.direction
def prepared():
    a=path.Passer()
    for d in old.cases[1][:-1]:assert old.visit(a,d)[0]['full_match']
    return a
def labels(d):
    p=d['dialog'][0][0]
    return { (tuple(label['terms']),tuple(label['properties'])):k for k,label in zip('PXMY',p['orders'],strict=True)}
def permute(xs,order):
    return tuple(xs[i] for i in order)
def short(panel,names):
    return ''.join(names[k] for k,_ in panel)
def pairs(panel,rank,all_sizes):
    if len(panel)==3:
        ordered=permute(panel,rank)
    elif all_sizes and len(panel)>3:
        ordered=tuple(reversed(panel)) if rank==(2,1,0) else panel
    else:return None
    return list(itertools.combinations(ordered,2))
def compact(events,names):
    return [(i,stamp[0],short(panel,names),access,v[0])
                 for i,(stamp,operation,(panel,access),v) in enumerate(events)]
def quick(v,events,names):
    a=v['at']
    return dict(at=a,argument=v['argument'],earlier=list(v['from_events']),
          arguments=[short(events[i][2][0],names) if v['argument']==0
                     else list(events[i][2][1]) for i in v['from_events']],
          now=v['now'],old_site=events[a][0][0],result=v['result'])
def study(prompt,row,rank=(0,1,2),variant='first',other=None,select=None,alternative=None):
    a=deepcopy(prompt)
    d=old.cases[row][-1]
    names=labels(d)
    if alternative is not None:d,names=alternative
    packet=d['dialog'][0][0]
    live,obs=survivors(None,packet)
    handles=tuple(packet['handles'])
    snapshots=[]
    def altered(tape,args):
        class Visit:
            def apply(self,origin,op,panel,access):
                assert op is path.ask and origin[0]=='resume'
                group=pairs(panel,rank,variant.startswith('general'))
                if (variant=='whole' or access or not group):
                    return tape.apply(origin,op,panel,access)
                raw=op(panel,access)
                baseline=tape.intervention is None
                calls=[]
                if other is None:
                    verdict=('agreement',(),())
                    for part in group:
                        result=tape.apply(origin,op,part,access)
                        if baseline:calls.append((short(part,names),result[0]))
                        if result[0]=='inseparable':
                            verdict=result
                            if variant in ('first','general_first'):break
                    if baseline:
                        # The only possible original outcomes at empty access.
                        assert verdict==raw
                        snapshots.append(dict(whole=short(panel,names),ordinary=raw[0],
                            used=verdict[0],seen=calls,argument='connected'))
                    return verdict
                # For the face only, both pairs are tried in a fixed order.
                # One output goes to the earlier question. Independently,
                # control which operation(s) the old Pass gets to record.
                if len(panel)!=3 or origin[-1][1]!=(2,):
                    return tape.apply(origin,op,panel,access)
                assert row==17 and short(panel,names)=='PYM' and tuple(access)==()
                comparisons=(('PY',(panel[0],panel[1])),('PM',(panel[0],panel[2])))
                via={}
                for which,part in comparisons:
                    if other in (which,'both'):
                        via[which]=tape.apply(origin,op,part,access)
                        if baseline:calls.append((which,via[which][0]))
                    else:via[which]=op(part,access)
                if baseline:
                    assert via['PY']==via['PM']==raw
                    snapshots.append(dict(whole=short(panel,names),ordinary=raw[0],
                          used=via[select][0],seen=calls,argument=select))
                return via[select]
        return source(Visit(),args)
    assert path.arranged is source
    try:
        path.arranged=altered
        op=a.work(live,handles)
        result=next(op)
        # Stop using the experimental procedure before the first answer.
        path.arranged=source
        follow=continue_actual(op,result,d)
        op.close()
    finally:path.arranged=source
    reported=dict(result,objections=obs)
    ordinary=d['dialog'][0][1]
    for k in ('adopted','judgements'):
        assert old.clean(reported[k])==ordinary[k]
    if variant=='whole' and not other:assert old.clean(reported)==ordinary
    examined=[]
    for j,rev in enumerate(result.get('reconsidered',[])):
        official=ordinary['reconsidered'][j]
        assert old.clean(rev['base'])==official['base']
        moves=[quick(t,rev['events'],names) for t in rev['variants'] if t['now'][1]=='written']
        examined.append(dict(base=rev['base'],events=compact(rev['events'],names),
                      attempts=len(rev['variants']),supported=moves))
    return dict(source_row=row,original_order='PXMY',order=rank,treatment=variant,
                separate=other,taken_from=select,completed=follow,first=old.visible(result),earlier_judgements_match=True,
                current_contact_received=False,tests=snapshots,exchanges=examined)
def continue_actual(op,first,d):
    # The apparatus supplies the actual order only to the external caller.
    # The clerk receives the value of the requested mark, or a telephone
    # reply with the fields remaining under the offer's own rule.
    x=first
    entries=[]
    hand=()
    called=False
    marks=d['dialog'][0][0]['orders'][d['actual']]['properties']
    law={tuple(key):tuple(value) for key,value in d['law']}
    while True:
        entry=dict(act=old.visible(x))
        entries.append(entry)
        if x['kind']=='stop':break
        if x['kind']=='look':
            where=tuple(x['fields'])
            if not called:hand=where
            else:assert set(where)<=set(law[hand])
            answer=[(i,marks[i]) for i in where]
        elif x['act'][0]=='dial':
            assert not called
            called=True
            answer=(x['act'][1]==d['filing'],law[hand])
        else:
            assert x['act'][0]=='buy'
            break
        entry['in']=answer
        x=op.send(answer)
    return entries
def main():
    tests=[]
    base=prepared()
    def do(*args,**kwargs):
        u=study(base,*args,**kwargs)
        if '--log' in sys.argv:
            print(u['source_row'],u['order'],u['treatment'],u['taken_from'],u['separate'],u['first'],
                         file=sys.stderr,flush=True)
        tests.append(u)
    for take in ('PY','PM'):
        for keep in ('PY','PM','both','none'):
            do(17,variant='cross',other=keep,select=take)
    for i in old.cases:do(i,variant='whole')
    for order in itertools.permutations(range(3)):do(17,order)
    for other in ('all','general_first','general_all'):
        do(17,variant=other)
    do(17,(2,1,0),variant='general_first')
    for i in (1,9,25):
        do(i)
        do(i,variant='general_first')
    print(json.dumps(dict(plans=[plan,second],tests=tests),sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()

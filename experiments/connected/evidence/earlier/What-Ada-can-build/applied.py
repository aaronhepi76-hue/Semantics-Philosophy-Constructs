"""Plan 16. An operative return and two places to interrupt it."""
from itertools import product
from copy import deepcopy
from record import record
from acts import Expressions,encode
from expressions import X,Y,call
from edits import Latest
from uses import ordinary
from return_use import Return,Change,vary


class Repeater:
    """The original practice keeps its own record for reenactment. The
    observer can't read this record. It receives deliveries from each use."""
    def __init__(self,model):
        self.first=model(0)
        while True:
            sent=self.first.send()
            if sent is None:break
            name,arguments=sent
            self.first.arrive(encode(call(X if name=='X' else Y,arguments),1))
        self.archive=tuple(self.first.events)
        self.reset()

    def reset(self):
        self.current=[list(ports) for _,ports,_ in self.archive]

    def apply(self,act,open_path=True):
        if not open_path:return
        assert self.current[act.at][act.role]==act.former
        assert 0<=act.source<act.at
        self.current[act.at][act.role]=act.source

    def perform(self,clamps,detail=False):
        values=[]
        deliveries=[]
        for row,ports in zip(self.archive,self.current,strict=True):
            name,_,seed=row
            args=tuple(values[i] for i in ports)
            v=seed if name=='given' else call(X if name=='X' else Y,args)
            value=clamps.get(len(values),v)
            values.append(value)
            if detail:deliveries.append((name,args,value))
        return tuple(deliveries if detail else values)


def prepare(mechanism,save):
    device=Repeater(mechanism)
    original=device.perform({},True)
    assert original==ordinary(device.archive)
    agent=Return(original,device.first.log.carry())
    assert agent.prepare()=='missing'
    probes=agent.inspect()
    i,v=next(probes)
    exposures=[]
    while True:
        entry=device.perform({i:v},True)
        exposures.append((i,v,entry))
        try:i,v=probes.send(entry)
        except StopIteration:break
    assert agent.prepare()=='ready'
    assert tuple(z[1] for z in agent.rows)==tuple(z[1] for z in device.archive)
    planned,alternatives=agent.compare()
    edits=tuple(vary(original))
    control='12-'+mechanism.__name__
    record(control+'-record.json',dict(original=original,exposures=exposures,
          links=agent.rows,first=agent.operations,fields=agent.fields,second=agent.further,
          offers=agent.formed(),changes=edits,usual=planned),save=save)
    record(control+'-prepared.jsonl.gz',alternatives,save=save)
    return control,device,agent,planned,alternatives,edits


def deliver(device,op,edits,connected):
    if op is not None:device.apply(op,connected)
    values=tuple(device.perform(dict(params)) for params in edits)
    active=tuple(tuple(s) for s in device.current)
    device.reset()
    return active,values


def apply(control,device,agent,planned,alternatives,edits,save):
    previous=deepcopy((device.archive,agent.operations,agent.fields,agent.further))
    ordinary_roles,baseline=deliver(device,None,edits,True)
    assert baseline==planned
    packets=[]
    second=[]
    counts=[]
    for i,(op,forecast,delta) in enumerate(alternatives):
        unchanged,left=deliver(device,op,edits,False)
        enabled,right=deliver(device,op,edits,True)
        restored,again=deliver(device,None,edits,True)
        assert unchanged==restored==ordinary_roles
        assert left==again==planned
        assert right==forecast and left[0]==right[0]
        changes=[(k,j) for k,(v,w) in enumerate(zip(enabled,ordinary_roles))
                 for j,(a,b) in enumerate(zip(v,w)) if a!=b]
        assert changes==([] if op.former==op.source else [(op.at,op.role)])
        assert all(all(t>=op.at for t in row) for row in delta)
        assert delta==tuple(tuple(j for j,(x,y) in enumerate(zip(a,b)) if x!=y)
                            for a,b in zip(left,right))
        smallest=min((len(e) for e,d in zip(edits,delta) if d),default=None)
        counts.append((op,smallest,sum(map(bool,delta))))
        packets.append((op,enabled,left,right,again))
        if i>=len(agent.operations):
            change=agent.further[i-len(agent.operations)]
            keep=agent.transmit(change,False)
            reprint=deepcopy(agent.operations[change.at])
            assert keep==reprint
            reread=deliver(device,reprint,edits,True)
            assert reread==deliver(device,keep,edits,True)
            assert reread[1]==alternatives[change.at][1]
            hits=tuple(j for j,(a,b) in enumerate(zip(reread[1],right)) if a!=b)
            second.append((change,keep,op,hits))
    assert previous==(device.archive,agent.operations,agent.fields,agent.further)
    assert device.archive==tuple(device.first.events)
    assert any(d for t,x,y,d in second)
    record(control+'-used.jsonl.gz',packets,save=save)
    record(control+'-further.json',dict(first=len(agent.operations),returns=counts,
           second=second),save=save)
    return counts[:len(agent.operations)],second


def run(save=False):
    before=[prepare(m,save) for m in (Expressions,Latest)]
    assert before[0][2].original==before[1][2].original
    assert before[0][2].operations!=before[1][2].operations
    observed=[apply(*packet,save) for packet in before]
    row=next(z for z in observed[0][0] if z[0]==Change(4,0,0,2))
    assert row[1]==2
    return [(len(a),len(s),sum(bool(hit) for _,_,_,hit in s),
           [z for z in a if z[1]!=1]) for a,s in observed]

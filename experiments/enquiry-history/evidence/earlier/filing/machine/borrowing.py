"""Use a reason for a clash to locate a possible extra argument.

Trial changes use the same office. They cannot call the press or
insert a previously unseen return. There is no instruction to change a
particular site or to invoke a particular technique in an address.
"""
from .itinerary import Store,same_call,Clerk
from .hypotheses import Critic,prepare_copy
from .exchange import leg
from .use import Placed
from .opening import Stock,find_clashes,openings,cross,read
from .conduct import A,Methods

def replay(p,record,job):
    body=prepare_copy(p,record,desk=Placed)
    return body.propose(record,*job)

def change(plan,where,alternative):
    return plan[:where]+(alternative,)+plan[where+1:]

def applications(profile,site,links,pages,prior,here):
    """Individually suspend use of an old identification at a call.
    Only an active difference at a matching proof input is retained.
    """
    visits=[]
    for job,x,y in links:
        current=here if job==-1 else prior[job]
        def trial(omit):
            events=[]
            def run(raw,frame):
                events.append((raw,frame))
                return (None,) if len(events)==omit else leg(profile[site],raw)
            office=change(profile,site,run)
            turn,status,log=replay(office,pages,current)
            return events,(turn,status)
        points,before=trial(0)
        for index,(name,frame) in enumerate(points,1):
            if name not in (x,y):continue
            _,after=trial(index)
            visits.append((job,index,name,frame,before!=after))
    return visits

def compose(binding,rule,history,env=Methods):
    local=env(history,rule[-1])
    def plug(raw,frame):
        return read(binding,raw,frame,local)
    return change(rule,binding[0],plug)

def develop(proof,pages,saved,current,stock,subapp=applications):
    scheme=proof['scheme']
    prior=dict(enumerate(saved))
    duties=[j for j,v in proof['visits'] if v=='written']+[-1]
    prior[-1]=current
    for site,links in find_clashes(proof):
        events=subapp(scheme,site,links,pages,saved,current)
        extra,source=openings(events)
        available={0:A,**extra}
        material=stock.move(available)
        offers=[]
        for new,item in cross(site,scheme[site],material):
            policy=compose(new,scheme,pages)
            trial=prepare_copy(policy,pages,desk=Placed)
            attempts=[]
            for j in duties:
                move,how,_=trial.propose(pages,*prior[j])
                attempts.append((j,move,how))
            ok=all(x[-1]=='written' for x in attempts)
            offers.append(dict(binding=new,cut=item,trials=attempts,kept=ok))
        yield dict(former=scheme,site=site,steps=links,applications=events,
               sources=source,scope=available,borrowed=list(material.items()),tries=offers)

class Working(Store):
    def replay(self,scheme):
        return prepare_copy(scheme,self.pages,desk=Placed)

class Borrow(Critic):
    """Use one opening of the scope. Subsequent trials examine its uses."""
    def __init__(self):
        super().__init__()
        self.stock=Stock()
        self.library=Working(())
        self.library.schemes={k:Placed(k) for k in self.start}
        self.adopted=()
        self.steps=0

    def think(self,investigation):
        return [idea for witness in investigation for idea in develop(
            witness,self.library.pages,self.earlier[:-1],self.earlier[-1],self.stock)]

    def install(self,options):
        self.adopted=tuple(sorted(set(options)))
        s=self.library
        s.schemes={i:s.replay(compose(binding,rule,s.pages))
                   for i,(rule,binding) in enumerate(self.adopted)}

    def after(self,live,handles):
        call=same_call(live)
        if call is None:return Clerk.proceedings(self,live,handles)
        results=[]
        for i,apply in sorted(self.library.schemes.items()):
            route,state,why=apply.propose(self.library.pages,live,handles,call)
            results.append((i,route,state,why))
        votes={tuple(move) if state!='blocked' else () for _,move,state,why in results}
        route=next(iter(votes)) if len(votes)==1 else ()
        return list(route),dict(adopted=self.adopted,judgements=results)

    def proceedings(self,live,handles):
        self.steps+=1
        if self.adopted:
            return self.after(live,handles)
        for p in self.library.schemes.values():
            p.cargo=self.stock
            p.number=self.steps
        result,note=super().proceedings(live,handles)
        for p in self.library.schemes.values():p.cargo=None
        if not note.get('disputes'):return result,note
        thought=self.think(note['disputes'])
        note['thought']=thought
        options=[(d['former'],item['binding']) for d in thought for item in d['tries'] if item['kept']]
        if options:
            self.install(options)
            result,fresh=self.after(live,handles)
            note.update(fresh)
        return result,note

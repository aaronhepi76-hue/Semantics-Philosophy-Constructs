"""One of the old uses of a condition. Where a first motion is lost,
the question writer can be applied to the purchases named in that loss.
"""
from .itinerary import same_call,Clerk,FULL,Journal,prepare
from .use import passage
from .questions import questions
from .instructions import project
from .standing import Stand
from .borrowing import Borrow

def instruction(debts,available):
    ask=[]
    for left,right in debts:
        cases=[(op,project(writer[1],available)) for writer,op in (left,right)]
        fields,status=questions(cases)
        permit=[]
        for position in fields:
            if questions([(op,(signs[position],)) for op,signs in cases])[1]!='inseparable':
                permit.append((available[position],))
        ask.append(dict(work=(left,right),fields=tuple(available[j] for j in fields),
                        instructions=permit,state=status))
    return ask

def from_books(reasons,pages):
    return tuple(tuple((writer,pages[ref-1][3][writer])
                    for writer,ref in zip(needed,figures,strict=True))
                 for n,issue,needed,figures in reasons)

def choose(orders,allowed):
    return [move for move in allowed if all(x['state']=='agreement' or
                                           move in x['instructions'] for x in orders)]

def follow(p,observations,request,mode,propose=None):
    live,handles,call=request
    route,status,grounds=p.propose(observations,*request)
    held=dict(grounds['selection']['trial'])[()]
    if mode=='unused' or not held or not route or (mode=='among' and len(route)==1):
        return route,status,grounds
    due=from_books(held,observations)
    original=instruction(due,handles)
    if propose is None:applied=original
    else:applied=propose(due,handles)
    filtered=choose(applied,route)
    note=dict(selection=grounds['selection'],permitted=route,
              requested=original,used=applied)
    if len(filtered)!=1:return filtered,'undecided',note
    move=filtered[0]
    # The only extended schemes in these trials retain ordinary travel books.
    assert p.scheme[-1]==FULL
    visits,journal=passage(observations,(call,handles,move),FULL)
    card=prepare(live,call,move,journal)
    return filtered,card['state'],dict(note,attempt=card,visits=visits)

class Named(Stand):
    mode='asked'
    def trial(self,live,handles):
        call=same_call(live)
        assert call is not None
        s=self.library
        opinions=[(i,*follow(p,s.pages,(live,handles,call),self.mode))
                  for i,p in sorted(s.schemes.items())]
        votes={tuple(r) if state!='blocked' else () for i,r,state,v in opinions}
        common=next(iter(votes)) if len(votes)==1 else ()
        return list(common),dict(adopted=self.adopted,judgements=opinions)

    def after(self,live,handles):
        if same_call(live) is None:return Clerk.proceedings(self,live,handles)
        motion,note=self.trial(live,handles)
        keep=[j for j,order,status,evidence in note['judgements'] if status!='blocked']
        if keep and len(keep)<len(self.adopted):
            self.install([self.adopted[j] for j in keep])
            motion,again=self.trial(live,handles)
            return motion,dict(again,formerly=note,standing=keep)
        return motion,note

class Among(Named):
    mode='among'

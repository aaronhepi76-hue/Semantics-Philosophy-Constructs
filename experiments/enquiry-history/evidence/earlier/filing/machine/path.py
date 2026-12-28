"""Attend to the work actually done inside an open expression.
The question writer is the original one. Operations of the same type
accept claims with their writers, here also before projecting their marks.
"""
from collections import defaultdict
from .itinerary import FULL,prepare,same_call
from .hypotheses import prepare_copy
from .use import Placed,passage
from .conduct import Methods
from .borrowing import compose
from .questions import questions
from .instructions import project,imagine,Journal
from .prior_question import Named,from_books
from .passing import circulate

def ask(panel,access):
    rows=[(act,project(author[1],access)) for author,act in panel]
    fields,state=questions(rows)
    able=[]
    for j in fields:
        if questions([(a,(m[j],)) for a,m in rows])[1]!='inseparable':
            able.append((access[j],))
    return state,tuple(access[j] for j in fields),tuple(able)

def arranged(tape,args):
    """As in instructions.instruction, before the operator reads off
    the standing of the draft. The return values here are consumed only
    by the open expression. See also the check of a complete dispatch.
    """
    live,act,path,entries=args
    if not entries:return dict(state='untried')
    cells={}
    for a,u,r,readers in entries:
        if (a,u)!=(act,path):raise ValueError('misplaced return')
        for i,(book,marks) in live:
            where=r,readers,project(marks,readers)
            cells.setdefault(where,{})[i]=((book,marks),imagine(book,act,r))
    blocked=False
    for addr,claims in cells.items():
        why,inspect,single=tape.apply(('resume',act,path,addr),ask,
                                       tuple(claims.values()),path)
        if why=='inseparable':blocked=True
    return dict(state='blocked' if blocked else 'written')

def direction(rule,case,pages,run):
    original,binding=rule
    class Conduct(Methods):
        def __call__(self,name,*args):
            if name=='continue':return arranged(run,args)
            return super().__call__(name,*args)
    p=compose(binding,original,pages,Conduct)
    office=prepare_copy(p,pages,desk=Placed)
    assert p[-1]==FULL
    live,handles,call=case
    opening=tuple((w,call) for w in live.values())
    if run.apply(('call',),ask,opening,handles)[0]!='agreement':
        raise ValueError('outside common call')
    learned=office.possession(pages,call,handles)
    movements=[()]+[(j,) for j in handles if j in learned]
    opinions=[(m,office.against((call,handles,m),set(live.values()))) for m in movements]
    allowed=[u for u,lost in opinions if not lost]
    if () in allowed:
        admissible=[()]
    else:
        admissible=list(allowed)
        if allowed:
            for number,panel in enumerate(from_books(dict(opinions)[()],pages)):
                state,reads,single=run.apply(('request',number),ask,panel,handles)
                if state!='agreement':
                    admissible=[m for m in admissible if m in single]
    # The physical availability of the proposed motion and preparation of
    # the resulting order cannot be changed to certify the alteration.
    if len(admissible)!=1:return tuple(admissible),'undecided'
    op,=admissible
    visits,journal=passage(pages,(call,handles,op),FULL)
    action=prepare(live,call,op,journal)
    return tuple(admissible),action['state']

def settle(reviews):
    warranted=[]
    for review in reviews:
        local={tuple(item['now'][0]) for item in review['variants'] if item['now'][1]=='written'}
        if not local:return []
        warranted.append(local)
    if not warranted:return []
    common=set.intersection(*warranted)
    return list(next(iter(common))) if len(common)==1 else []

class Passer(Named):
    allowed=None
    def after(self,live,handles):
        motion,note=super().after(live,handles)
        call=same_call(live)
        if len(motion)==1 or call is None:return motion,note
        investigations=[]
        case=live,handles,call
        for i,move,state,facts in note['judgements']:
            policy=self.adopted[i]
            def examine(tape):
                return direction(policy,case,self.library.pages,tape)
            evidence=circulate(examine,self.allowed)
            assert evidence['base']==(tuple(move),state)
            investigations.append(evidence)
        return settle(investigations),dict(note,reconsidered=investigations)

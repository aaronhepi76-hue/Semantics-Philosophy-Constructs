"""Try making one description wholly variable.
The methods and pages that justify or defeat a use are the usual ones.
"""
from .itinerary import Voyage
from .replaceable import Placed
from .exchange import leg
from .together import table

def prepare_copy(scheme,pages,edit=None,desk=Placed):
    if edit is not None:
        i,fn=edit
        scheme=scheme[:i]+(fn,)+scheme[i+1:]
    shop=desk(scheme)
    for visit in pages:shop.add(*visit)
    return shop

def query(scheme,pages,prior,requested,marked,desk=Placed):
    # The indices of prior uses in a question are positions at the common-call
    # desk. -1 means the present case. No external use is put into this list.
    base=prepare_copy(scheme,pages,desk=desk)
    previous=[(j,base.propose(pages,*job)[1]) for j,job in enumerate(prior)]
    keep={j:prior[j] for j,state in previous if state=='written'}
    keep[-1]=requested
    if base.propose(pages,*requested)[1]!='blocked':raise ValueError('no current blockage')
    history=[]
    for site in sorted(marked):
        def range_over(cases):
            seen=set()
            def record(raw,*scope):
                seen.add(raw)
                return leg(scheme[site],raw)
            trial=prepare_copy(scheme,pages,(site,record),desk)
            for j in cases:trial.propose(pages,*cases[j])
            args=tuple(sorted(seen))
            def do(env):
                used=set()
                def inspect(raw,*scope):
                    used.add(raw)
                    return (env[raw],)
                revised=prepare_copy(scheme,pages,(site,inspect),desk)
                ok=[j for j in cases if revised.propose(pages,*cases[j])[1]=='written']
                # The real set of calls to this site is invariant for a
                # change to this site alone. Check both inclusions.
                assert used==seen
                return ok
            return table(args,tuple(sorted(cases)),do)
        now=range_over({-1:requested})
        all_work=None
        if not now['objections']:
            all_work=range_over(keep)
        history.append(dict(site=site,local=now,joint=all_work))
    return dict(scheme=scheme,visits=previous,inquiries=history)

class Critic(Voyage):
    def proceedings(self,live,handles):
        route,note=super().proceedings(live,handles)
        cause=note.get('examination',{})
        if not cause.get('changes') or cause['named']:return route,note
        old=self.earlier[:-1]
        latest=self.earlier[-1]
        offices=self.library
        investigations=[]
        for p,used in cause['used']:
            review=query(p,offices.pages,old,latest,used)
            investigations.append(review)
        return route,dict(note,disputes=investigations)

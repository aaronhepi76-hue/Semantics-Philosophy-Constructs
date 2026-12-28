"""Plan 23. Registration, internal delivery, a further act and return."""
from collections import Counter
from record import record
from silent_cases import candidates
from still_possible import Still
from boundaries import truth
from within import Within


def conflict(machine):
    if not machine.clash:return None
    a,b=machine.clash[0]
    return a,b,machine.supporting((a,b))


def write(save):
    held=[]
    evidence=[]
    routes=[]
    for i,r,z in candidates():
        old=Still(r)
        applications=[Within(old.tokens,c,old.book) for c in old.alternatives]
        pieces=[]
        new={}
        for branch in applications:
            assert not list(branch.offer(False))
            proposals=tuple(branch.offer())
            for t,d,w,j,p,s,why in proposals:
                assert t==w[:j]+s+w[j+len(p):]
                assert t not in old.book
                new[t]=None
            pieces.append((branch.counts,conflict(branch),len(proposals)))
            if proposals:
                routes.append((i,branch.counts,branch.events,proposals))
        observed=truth(r,z)[0]
        assert any(t.counts==observed and not t.clash for t in applications)
        evidence.append((i,pieces,tuple(new)))
        held.append((i,old,applications,new,z,observed))
    record('18-binding.jsonl.gz',routes,save=save)
    record('18-before.jsonl.gz',evidence,save=save)
    return held


def receive(queued,source,connected=True):
    if not connected:return {}
    return {w:source(w) for w in queued}


def run(save=False):
    before=write(save)
    later=[]
    totals=Counter()
    selected=[]
    for i,old,applications,new,z,correct in before:
        active=[a for a in applications if not a.clash]
        assert receive(new,z,False)=={}
        effects=receive(new,z)
        out=[]
        answers=[]
        for a in active:
            strikes=[item for item in a.offer() if effects[item[0]]!=item[1]]
            if not strikes:answers.append(a.counts)
            if strikes:
                w,d,full,at,prev,donor,why=strikes[0]
                route=(w,d,effects[w],full,at,prev,donor,a.supporting(why))
            else:route=None
            out.append((a.counts,len(strikes),route))
        assert correct in answers
        totals['old' if len(active)==1 else 'new' if len(answers)==1 else 'unsettled']+=1
        later.append((i,correct,tuple(effects.items()),out,answers))
        if i in (52,244,1507,3043):
            selected.append((i,[(a.counts,conflict(a)) for a in applications],out,answers))
    record('18-actual.jsonl.gz',later,save=save)
    record('18-four.json',selected,save=save)
    record('18-counts.json',dict(totals),save=save)
    return totals,[(s[0],len(s[3])) for s in selected]

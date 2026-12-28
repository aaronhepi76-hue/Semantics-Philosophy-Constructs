"""Regard a part of one working description as a possible part of another.

A variable description is a product of projections. The result is used only
to test equality. Sorting and dropping repetitions gives an exact normal
form for this purpose. There are no names for the sites or components here.
"""
from collections import defaultdict

def leg(expression,raw):
    return tuple(raw[i] for i in expression)

def parts(expression):
    return set([(x,) for x in expression]+[expression])

def recorded(scheme,used):
    tree=defaultdict(set)
    for i in used:
        for node in parts(scheme[i]):tree[node].add(i)
    return tree

def changes(scheme,used):
    pool=recorded(scheme,used)
    group=defaultdict(list)
    for i in sorted(used):
        root=scheme[i]
        for old in sorted(parts(root)):
            for other,donors in sorted(pool.items()):
                after=tuple(sorted((set(root)-set(old))|set(other)))
                if after==root:continue
                revised=scheme[:i]+(after,)+scheme[i+1:]
                group[revised].append((i,old,other,tuple(sorted(donors))))
    return dict(sorted(group.items()))

def consider(scheme,used,now,then,apply,alter=changes):
    """'apply' returns a partial act, a standing, and the actual grounds.
    Requiring preservation concerns the work, not which action was taken.
    """
    guard={i for i,x in enumerate(then) if apply(scheme,x)[1]=='written'}
    tried=[]
    retained=set()
    for alt,ways in alter(scheme,used).items():
        choices,state,facts=apply(alt,now)
        objections=[i for i in sorted(guard) if apply(alt,then[i])[1]!='written']
        keep=state=='written' and not objections
        if keep:retained.add(alt)
        tried.append(dict(program=alt,ways=ways,act=choices,state=state,
                          reasons=facts,loss=objections,kept=keep))
    return retained,dict(start=scheme,protected=sorted(guard),attempts=tried)

def demand(programs,used,now,then,apply,alter=changes):
    earlier=[(scheme,*apply(scheme,now)) for scheme in sorted(programs)]
    ready={scheme for scheme,choices,state,facts in earlier if state!='blocked'}
    reports=[]
    if not ready:
        for scheme in sorted(programs):
            answer,log=consider(scheme,used[scheme],now,then,apply,alter)
            ready.update(answer)
            reports.append(log)
    asked=[(p,apply(p,now)[0]) for p in sorted(ready)]
    agree={tuple(choices) for p,choices in asked}
    route=next(iter(agree)) if len(agree)==1 else ()
    return ready,list(route),dict(first=earlier,changes=reports,named=asked)

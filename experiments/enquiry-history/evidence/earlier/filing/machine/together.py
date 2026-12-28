"""An operator, its actual arguments and several uses of its result.
There is no vocabulary for presses or movements in this calculation.
"""
from itertools import combinations
from collections import defaultdict

def allocate(size,prior=()):
    if len(prior)==size:yield prior
    else:
        for answer in range(2+max(prior,default=-1)):
            yield from allocate(size,prior+(answer,))

def minimal(groups):
    # Inclusion is the logical relation, never a ranking.
    collection=set(map(frozenset,groups))
    items=[g for g in collection if not any(h<g for h in collection)]
    return sorted(items,key=lambda s:tuple(sorted(s)))

def clashes(refusals):
    sets=minimal(refusals)
    if not sets or not sets[0]:return []
    whole=[frozenset()]
    for group in sets:
        whole=minimal(r|{i} for r in whole for i in group)
    return [tuple(sorted(s)) for s in whole]

def implications(rows,jobs,width):
    results={}
    for j in jobs:
        working=[mark for mark,bad in rows if j not in bad]
        if not working:continue
        contra=[]
        for i,k in combinations(range(width),2):
            values={mark[i]==mark[k] for mark in working}
            if len(values)==1:
                contra.append((i,k,values.pop()))
        results[j]=contra
    return results

def reasons(requires,cores):
    # For each incompatible family look for a contradictory equality proof.
    # Results are permitted to be empty.
    for core in cores:
        graph=defaultdict(list)
        barred=[]
        steps=[]
        for ref in core:
            for left,right,value in requires.get(ref,()):
                steps.append((ref,left,right,value))
                if value:
                    graph[left].append((ref,right))
                    graph[right].append((ref,left))
                else:barred.append((ref,left,right))
        chains=[]
        for job,a,b in barred:
            # One proof of contact suffices. A proof here need not be
            # unique. The alternatives are given by steps.
            first={a:()}
            todo=[a]
            while todo:
                v=todo.pop()
                for name,w in graph[v]:
                    if w not in first:
                        first[w]=first[v]+((name,v,w),)
                        todo.append(w)
            if b in first:
                chains.append(dict(apart=(job,a,b),join=first[b]))
        yield dict(jobs=core,implied=steps,chains=chains)

def object_to(rows,requests,width):
    lost=clashes(bad for p,bad in rows)
    obligation=implications(rows,requests,width)
    return list(reasons(obligation,lost))

def table(names,obligations,experiment):
    """Associate each pattern of agreement with the uses it would lose.
    experiment must notice an unauthorised change of input domain.
    """
    output=[]
    for shape in allocate(len(names)):
        assignment=dict(zip(names,shape,strict=True))
        answer=experiment(assignment)
        bad=tuple(i for i in obligations if i not in answer)
        output.append((shape,bad))
    rows=object_to(output,obligations,len(names))
    return dict(inputs=names,duties=obligations,considered=output,objections=rows)

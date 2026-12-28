"""Expression records and the opening of an argument.

No knowledge of the names, number of roles, types or operations of an
office. Expressions are made by exercise. No access to model weights,
fixtures, candidate lists or a grant of new types for a particular use.
"""
from collections import defaultdict
from itertools import product
from .exchange import parts,leg

def freeze(x):
    if isinstance(x,dict):
        return tuple(sorted((freeze(k),freeze(v)) for k,v in x.items()))
    if isinstance(x,(list,tuple)):return tuple(freeze(v) for v in x)
    if isinstance(x,(frozenset,set)):return tuple(sorted(freeze(v) for v in x))
    return x

def leaves(expr):
    if expr[0]=='input':return {expr}
    return set().union(*(leaves(a) for a in expr[2]))

def replace(expr,values):
    if expr[0]=='input':return values[expr]
    return expr[:2]+(tuple(replace(a,values) for a in expr[2]),)

class Stock:
    def __init__(self):
        self.held={}

    def start(self,env,source):
        return Calculation(self,env,source)

    def retain(self,expression,source):
        self.held.setdefault(expression,[]).append(source)

    def move(self,choices):
        # choices maps available input places to their kinds of material.
        # No new name is introduced for an office-specific distinction.
        alternatives=defaultdict(list)
        for expr,sources in sorted(self.held.items()):
            bare=sorted(leaves(expr))
            supplies=[[('input',t,k) for k,t in choices.items() if t==slot[1]]
                      for slot in bare]
            for values in product(*supplies):
                rename=dict(zip(bare,values,strict=True))
                made=replace(expr,rename)
                alternatives[made].append((expr,tuple(sorted(rename.items())),tuple(sources)))
        return dict(alternatives)

class Calculation:
    """The return value of an operation feeds the next actual step."""
    def __init__(self,stock,env,origin):
        self.stock=stock
        self.env=env
        self.origin=origin

    def begin(self,kind,name,object):
        return (('input',kind,name),object)

    def do(self,operator,kind,*arguments):
        result=self.env(operator,*[raw for expr,raw in arguments])
        node=((operator,kind,tuple(x for x,value in arguments)))
        self.stock.retain(node,self.origin)
        return node,result

def use(expr,pieces,env):
    if expr[0]=='input':
        _,kind,name=expr
        actual,value=pieces[name]
        if actual!=kind:raise TypeError('unavailable kind')
        return value
    return env(expr[0],*(use(a,pieces,env) for a in expr[2]))

def cross(slot,former,extra):
    # Same replacement sites as in the earlier exchange experiment.
    for node in sorted(parts(former)):
        remainder=tuple(sorted(set(former)-set(node)))
        for made in sorted(extra):
            yield (slot,remainder,made),node

def read(binding,raw,frame,env):
    site,remaining,expr=binding
    return leg(remaining,raw),freeze(use(expr,frame,env))

def find_clashes(review):
    for attempt in review['inquiries']:
        experiment=attempt['joint']
        if experiment is None:continue
        names=experiment['inputs']
        for trouble in experiment['objections']:
            for chain in trouble['chains']:
                claims=[]
                for m,a,b in (chain['apart'],*chain['join']):
                    claims.append((m,names[a],names[b]))
                yield attempt['site'],tuple(claims)

def openings(visits):
    # visits = results of actual trials of a different value
    # for one application. Names at the old input can repeat.
    viewpoints=defaultdict(lambda:defaultdict(lambda:defaultdict(set)))
    kind={}
    for job,which,raw,frame,importance in visits:
        if not importance:continue
        for pos,(category,argument) in frame.items():
            if pos in kind and kind[pos]!=category:raise ValueError('unstable wiring')
            kind[pos]=category
            viewpoints[raw][job][pos].add(freeze(argument))
    variations=set()
    basis=[]
    for raw,bundle in sorted(viewpoints.items()):
        for key in sorted(set.intersection(*(set(x) for x in bundle.values()))):
            profiles=[(i,tuple(sorted(frame[key]))) for i,frame in sorted(bundle.items())]
            if len({v for _,v in profiles})>1:
                basis.append((raw,key,profiles))
                variations.add(key)
    return {k:kind[k] for k in sorted(variations)},basis

"""The experimenter's controls. Neither test operation has access to
the hidden layout, original trials or answers to unrequested questions."""
from pathlib import Path
from dataclasses import asdict
import sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unfinished import Continue,use_after,indications,exercise
from role import FromOrder
from old_trials import common,apart,sha,dump
from first import fields
plan=sha('Before-an-unfinished-expression.txt')
assert plan=='b7d3ed09515f3d90391b735326275f054a562a4e318a93bf62df5d33698e6b16'
histories=[(('PYM','MPY'),common),(('MPY','PYM'),apart),
           (('YPM','MPY'),common),(('MPY','YPM'),apart)]
def key(place,layout,orders,word):
    t=layout[place][0]
    m=layout.index((t,'M'))
    return exercise(orders[t],(word[place],word[m],1))
def paired(focus):
    other=3 if focus==2 else 2
    first=[1,0,1,1];first[other]=0
    second=first.copy();second[focus]=0
    return tuple(first),tuple(second)
def act(h,focus,sheets,live,access,passive=(),reverse=False,keep=True,custom=None):
    orders,layout=h
    extra=fields[access] if custom is None else custom
    c=Continue(tuple(k for t,k in layout),focus,extra,sheets,live,reverse)
    def observe(j):
        k,key=c.fields[j]
        t,pos=layout[k]
        return indications(orders[t],pos)[key]
    for k in tuple(range(4))+tuple(passive):c.accept(k,observe(k))
    log=[]
    for _ in range(len(extra)+1):
        b=c.consider()
        entry=dict(prepared=b)
        if keep:entry.update(possibilities=[asdict(x) for x in c.current])
        log.append(entry)
        if b['request'] is None:break
        v=observe(b['request'])
        entry['reply']=v;c.accept(b['request'],v)
    assert b['request'] is None
    bindings=c.export()
    # Exercise the actual expression only after the last commitment.
    returned=key(focus,layout,orders,sheets[live])
    if b['forecast'] is not None:assert b['forecast']==returned
    for i,j in enumerate(bindings):
        if j is not None:assert layout[i][0]==layout[j][0]
    return dict(orders=orders,slots=layout,sheets=sheets,access=access,fields=c.fields,
        unsolicited=passive,reverse=reverse,steps=log,export=bindings,result=returned)
def matched():
    tests=[]
    for h in histories:
        for p in (2,3):
            for grants in ['second','participated','C only','everyone']:
                for live in (0,1):
                    t=act(h,p,paired(p),live,grants)
                    reversed_sheets=act(h,p,paired(p)[::-1],1-live,grants)
                    assert t['export']==reversed_sheets['export'] and t['result']==reversed_sheets['result']
                    assert [r['prepared']['request'] for r in t['steps']]==[r['prepared']['request'] for r in reversed_sheets['steps']]
                    tests.append(t)
    return tests
def transfer():
    h=histories[0]
    s=paired(3)
    main=act(h,3,s,0,'C only')
    missing=act(h,3,s,0,'second')
    opportunity=act(h,3,s,1,'C only')
    passive=act(h,3,s,1,'C only',passive=(4,))
    ordinary=main['export']
    assert ordinary==passive['export'] and ordinary[2]==0
    assert opportunity['export']==missing['export']==(None,)*4
    withheld=list(ordinary);withheld[2]=None
    examples={}
    for name,bindings in [('actual',ordinary),('without read',withheld),('restore',ordinary),
               ('exchange',(3,2,1,0)),('without occasion',missing['export']),
               ('unneeded',opportunity['export']),('given passively',passive['export'])]:
        table=[]
        for vals in itertools.product((0,1),repeat=4):
            before=use_after(2,bindings,vals)
            actual=key(2,h[1],h[0],vals)
            determined=len({exercise('PMY',(vals[2],vals[j],1)) for j in (0,1)})==1
            table.append(dict(values=vals,earlier=before,actual=actual,independent=determined))
        examples[name]=table
    assert examples['actual']==examples['restore']==examples['given passively']
    return dict(prior=main,without_evidence=missing,no_need=opportunity,receive=passive,
          further=examples)
def all_changes():
    tests=[]
    for hidx,h in enumerate(histories):
        for p,v,grant in itertools.product((2,3),itertools.product((0,1),repeat=4),
                                                  ('second','participated','C only','everyone')):
            t=act(h,p,(v,),0,grant,keep=False)
            route=[(j['prepared']['request'],j.get('reply')) for j in t['steps'][:-1]]
            ans=t['steps'][-1]['prepared']['forecast']
            if not v[p] or v[0]==v[1]:assert ans==t['result'] and not route
            elif grant in ('second','participated'):assert ans is None and not route
            if grant=='everyone':
                reverse=act(h,p,(v,),0,grant,keep=False,reverse=True)
                assert reverse['steps'][-1]['prepared']['forecast']==ans
            tests.append((hidx,p,v,grant,route,ans,t['result'],t['export']))
    return tests
def orderings():
    examples=[]
    for perm in itertools.permutations(range(4)):
        s=tuple(common[i] for i in perm)
        v=tuple(paired(3)[0][i] for i in perm)
        t=act((histories[0][0],s),perm.index(3),(v,),0,'C only',
                    custom=((perm.index(2),'lead'),))
        assert t['export'][perm.index(2)]==perm.index(0)
        assert t['steps'][0]['prepared']['request']==4
        examples.append((perm,t['export'],t['result']))
    return examples
def grounds():
    answers=[]
    for local in ('MMPP','MMPPPM'):
        pos=len(local)
        for cases in [(),((1,1),),((pos,1),),((1,1),(pos,1)),((1,1),(pos,1),(2,0))]:
            a=FromOrder(local,2,((2,'lead'),))
            a.examine(0)
            for k,v in cases:a.accept(k,v)
            answers.append(dict(kinds=local,marks=cases,conclusion=a.consider()))
    return answers
def main():
    print(dump(dict(plan=plan,matched=matched(),apply=transfer(),cases=all_changes(),
                    permute=orderings(),grounds=grounds())))
if __name__=='__main__':main()

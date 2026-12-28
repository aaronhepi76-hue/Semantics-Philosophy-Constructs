"""Earlier exercise, availability of a form and a present use in Fable-Filing.
There is no freedom to keep feeding old replies after a new movement."""
from pathlib import Path
import gzip,json,sys,hashlib
from copy import deepcopy
from collections import Counter
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home))
import clerk
from machine.path import Passer
from machine.cascade import survivors
from machine import use,conduct,opening
if not __debug__:raise RuntimeError('Keep assertions enabled')
plan=clerk.sha(home/'Before-the-old-calculation.txt')
assert plan=='17010f4f71a1a23c7b164d71ce69aa3576e7f7905cb933dc6722b92aec3c6ee1'
clean=lambda data:json.loads(json.dumps(data))
def read_originals():
    packet=clerk.source['paired.jsonl.gz']
    rows=gzip.decompress((clerk.old/'paired.jsonl.gz').read_bytes()).splitlines(keepends=True)
    assert [hashlib.sha256(r).hexdigest() for r in rows]==packet['original_row_hashes']
    cases={n:json.loads(r)['days'] for n,r in zip(packet['rows_starting_at_one'],rows,strict=True)}
    assert all(d[:-1]==cases[1][:-1] for d in cases.values())
    return cases
cases=read_originals()
def visible(out):
    return [out['kind'],clean(out.get('fields',out.get('act',out.get('phase'))))]
def visit(a,record):
    read=[]
    outputs=[]
    worker=None
    try:
        for ask,expected in record['dialog']:
            kind=ask['op']
            read.append(ask)
            if kind=='paper':
                assert worker is None and all(p['neighbours'] is None for p in ask['orders'])
                live,obs=survivors(None,ask)
                worker=a.work(live,tuple(ask['handles']))
                got=dict(next(worker),objections=obs)
            elif kind=='paper_reply':
                got=worker.send(ask['batch'])
            else:
                assert kind=='answer'
                got=worker.send((ask['filed'],tuple(ask['frames'])))
            outputs.append(clean(got))
            if visible(got)!=visible(expected):break
    finally:
        if worker is not None:worker.close()
    return dict(full_match=outputs==[b for _,b in record['dialog']],
        same_exchange=[visible(o) for o in outputs]==[visible(e) for _,e in record['dialog']],
        inputs=read,external=[visible(o) for o in outputs]),outputs
def stock(s):
    return [(x[0],list(js)) for x,js in sorted(s.held.items())]
if __name__=='__main__' and '--inspect' in sys.argv:
    for i,series in cases.items():
        a=Passer()
        for j,d in enumerate(series,1):
            note,outs=visit(a,d)
            if i==1:
                print(j,note['full_match'],len(a.adopted),stock(a.stock)[-1:] if a.stock.held else [])
                if j==15:print(stock(a.stock),outs[0].keys())
            assert note['full_match']
        print(i,note['external'])

class Inspect(opening.Stock):
    """Intercept posting or later access. The clerk is given no additional data."""
    def __init__(self,mode):
        super().__init__()
        self.mode=mode
        self.offered=[]
        self.exercises=[]
    def retain(self,expression,source):
        decision=expression[0]=='decision'
        if decision:self.exercises.append(source)
        if self.mode=='v3_only' and source!=3:return
        if decision:
            if self.mode=='no_previous' and source<15:return
            if self.mode=='no_present' and source==15:return
            if self.mode in ('neither','bypass_no_storage'):return
            if self.mode.startswith('use_only_') and source!=int(self.mode.split('_')[-1]):return
            if self.mode=='disconnected_v3' and source!=3:return
        if self.mode=='replace_dates':source=0
        super().retain(expression,source)
    def move(self,choices):
        # Test one access while retaining the entire collection.
        store=self.held
        try:
            if self.mode=='no_access':self.held={k:v for k,v in store.items() if k[0]!='decision'}
            if self.mode=='decision_alone':self.held={k:v for k,v in store.items() if k[0]=='decision'}
            self.offered.append(stock(self))
            return super().move(choices)
        finally:self.held=store

def play(mode):
    a=Passer()
    if mode!='ordinary':a.stock=Inspect(mode)
    old_make=use.make
    history=[]
    made=[]
    def alternate(cargo,contact,live,pages,description,num):
        source,program,answer=old_make(cargo,contact,live,pages,description,num)
        disconnected=(mode in ('disconnected_v3','bypass_no_storage','bypass_all'))
        if disconnected:
            # Set aside the value of the recorded exercise altogether.
            # Obtain the same conclusion straight from the program.
            used=program['state']
        else:used=answer
        assert used==answer
        made.append(dict(visit=num,decision=answer,used_from_expression=not disconnected,
                         comparisons_possible='draft' in program))
        return source,program,used
    use.make=alternate
    first_difference=None
    try:
        for j,d in enumerate(cases[1][:-1],1):
            if j==15:
                before_clear=stock(a.stock)
                if mode=='clear_prior':a.stock.held.clear()
                before=stock(a.stock)
            summary,out=visit(a,d)
            if j<15:assert summary['full_match']
            history.append(dict(visit=j,match=summary['full_match'],exchange=summary['external']))
            if j==15:
                first=out[0]
                retained=first.get('adopted',[])
                note=dict(visit=j,initial=first['examination']['first'][0][2],
                          first=visible(first),will_try=[len(z['tries']) for z in first.get('thought',[])],
                          adopted=retained,stock_before_clearing=before_clear,
                          stock_before=before,stock_after=stock(a.stock))
                assert clean(a.adopted)==retained
            if not summary['same_exchange']:
                first_difference=j
                break
        final={}
        if first_difference is None:
            for i,series in cases.items():
                test=deepcopy(a)
                summary,res=visit(test,series[-1])
                final[str(i)]=dict(whole_exchange=summary['external'],match=summary['full_match'],
                                    first=visible(res[0]))
                if not summary['same_exchange']:first_difference=20
        return dict(mode=mode,original_computations=made,prior=history,turn=note,
                    first_outward_change=first_difference,last_papers=final,offered=getattr(a.stock,'offered',None))
    finally:use.make=old_make
def main():
    modes=['ordinary','no_previous','no_present','neither','clear_prior','replace_dates',
           'decision_alone','no_access','bypass_all','bypass_no_storage','v3_only','disconnected_v3',
           *('use_only_'+str(i) for i in (3,4,14,15))]
    answers=[]
    for m in modes:
        result=play(m)
        answers.append(result)
        if '--log' in sys.argv:
            print(m,result['first_outward_change'],len(result['turn']['adopted']),
                   result['turn']['first'],[x['first'] for x in result['last_papers'].values()],
                   file=sys.stderr,flush=True)
    print(json.dumps(dict(plan=plan,series=answers),sort_keys=True,separators=(',',':')))
if __name__=='__main__' and '--inspect' not in sys.argv:main()
